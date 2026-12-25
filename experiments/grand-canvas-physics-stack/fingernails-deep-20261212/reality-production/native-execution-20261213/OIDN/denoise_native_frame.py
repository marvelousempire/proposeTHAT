"""Operate the unchanged official OIDN CPU CLI on one received native PNG.

PNG-to-PFM conversion roundtrips the original eight-bit pixels exactly. No
normal or albedo guidance is invented. Original alpha is retained separately.
The engine's float PFM is preserved; a PNG is an eight-bit display encoding.
"""
import argparse
import hashlib
import json
import os
import pathlib
import resource
import shutil
import struct
import subprocess
import time
from datetime import datetime, timezone

import numpy as np
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent
PACKAGE = BASE / 'official-ci-068e16958ed4'
EXECUTABLE = PACKAGE / 'bin/oidnDenoise'


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def write_pfm(path, rgb):
    height, width, channels = rgb.shape
    assert channels == 3
    with path.open('wb') as stream:
        stream.write(f'PF\n{width} {height}\n-1.0\n'.encode('ascii'))
        stream.write(np.flipud(rgb).astype('<f4', copy=False).tobytes())


def read_pfm(path):
    with path.open('rb') as stream:
        assert stream.readline().strip() == b'PF'
        width, height = map(int, stream.readline().split())
        scale = float(stream.readline())
        assert scale < 0 and abs(scale) == 1
        raw = stream.read()
    assert len(raw) == width * height * 3 * 4
    return np.flipud(np.frombuffer(raw, dtype='<f4').reshape(height, width, 3)).copy()


parser = argparse.ArgumentParser()
parser.add_argument('--input-folder', required=True, type=pathlib.Path)
parser.add_argument('--output-folder', required=True, type=pathlib.Path)
parser.add_argument('--frame', required=True, type=int)
args = parser.parse_args()
source_receipt = args.input_folder / 'receipt.json'
native = json.loads(source_receipt.read_text())
entry = next(item for item in native['renders'] if item['frame'] == args.frame)
source = args.input_folder / entry['file']
assert sha(source) == entry['sha256'], 'Raw native frame differs from its original render receipt'
assert sha(EXECUTABLE) == '5046918ab57c824afd09a08d76f54bbef938fd851ff9fec57462de2ea8880955'
header = source.read_bytes()[:33]
assert header[:8] == b'\x89PNG\r\n\x1a\n'
width, height, depth, colour_type = struct.unpack_from('>IIBB', header, 16)
assert depth == 8 and colour_type == 6, 'This received route is qualified for the actual RGBA8 inputs'
image = Image.open(source)
assert image.mode == 'RGBA' and image.size == (width, height)
rgba = np.asarray(image, dtype=np.uint8).copy()
assert rgba.shape == (height, width, 4)
rgb = rgba[:, :, :3]
out = args.output_folder.resolve()
for folder in ('raw', 'input', 'float', 'records', 'logs'):
    (out / folder).mkdir(parents=True, exist_ok=True)
stem = f'window-{args.frame:03d}'
raw_copy = out / 'raw' / (stem + '.png')
input_pfm = out / 'input' / (stem + '.pfm')
output_pfm = out / 'float' / (stem + '-oidn.pfm')
output_png = out / (stem + '-oidn.png')
record_path = out / 'records' / (stem + '.json')
log_path = out / 'logs' / (stem + '.log')
assert not any(path.exists() for path in (raw_copy, input_pfm, output_pfm, output_png, record_path, log_path)), 'Refuse to overwrite an earlier image operation'
shutil.copyfile(source, raw_copy)
write_pfm(input_pfm, rgb.astype(np.float32) / np.float32(255))
roundtrip = np.rint(read_pfm(input_pfm) * 255).clip(0, 255).astype(np.uint8)
assert np.array_equal(roundtrip, rgb), 'Input format conversion changed source pixels'

command = [str(EXECUTABLE), '--device', 'cpu', '--filter', 'RT',
           '--ldr', str(input_pfm), '--srgb', '--quality', 'high',
           '--threads', '4', '--maxmem', '1024', '--output', str(output_pfm),
           '--verbose', '2']
env = dict(os.environ)
env['LD_LIBRARY_PATH'] = str(PACKAGE / 'lib')
env['OIDN_NUM_THREADS'] = '4'
loaded_files = set()
started_at = datetime.now(timezone.utc).isoformat()
started = time.perf_counter()
with log_path.open('wb') as log:
    process = subprocess.Popen(command, env=env, stdout=log, stderr=subprocess.STDOUT)
    while process.poll() is None:
        maps = pathlib.Path(f'/proc/{process.pid}/maps')
        try:
            for line in maps.read_text().splitlines():
                fields = line.split()
                if len(fields) >= 6 and fields[-1].startswith('/') and ('OpenImageDenoise' in fields[-1] or '/libtbb.' in fields[-1] or fields[-1] == str(EXECUTABLE)):
                    loaded_files.add(fields[-1])
        except FileNotFoundError:
            pass
        if time.perf_counter() - started > 180:
            process.kill()
            process.wait()
            raise TimeoutError('Bounded original denoiser operation exceeded 180 seconds')
        time.sleep(.05)
    return_code = process.wait()
elapsed = time.perf_counter() - started
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
assert return_code == 0, f'Original OIDN process failed; inspect {log_path}'
assert output_pfm.is_file()
filtered = read_pfm(output_pfm)
assert filtered.shape == rgb.shape and np.isfinite(filtered).all()
outside = int(np.count_nonzero((filtered < 0) | (filtered > 1)))
display_rgb = np.rint(np.clip(filtered, 0, 1) * 255).astype(np.uint8)
display_rgba = np.dstack((display_rgb, rgba[:, :, 3]))
Image.fromarray(display_rgba, mode='RGBA').save(output_png)
reopened = np.asarray(Image.open(output_png), dtype=np.uint8)
assert np.array_equal(reopened, display_rgba)
assert np.array_equal(reopened[:, :, 3], rgba[:, :, 3])
assert sha(source) == entry['sha256'] == sha(raw_copy), 'Original pixels or copied source changed'
delta = display_rgb.astype(np.int16) - rgb.astype(np.int16)
runtime = [{'path': path, 'bytes': pathlib.Path(path).stat().st_size, 'sha256': sha(path)}
           for path in sorted(loaded_files)]
assert any('libOpenImageDenoise_core' in item['path'] for item in runtime), 'Native runtime mapping was not observed'
record = {
    'schema': 'dream-machine.original-oidn-frame/v1',
    'frame': args.frame,
    'tool': {'name': 'Intel Open Image Denoise', 'version': '2.5.2',
             'buildStatus': 'Original upstream CI candidate, not release 2.5.1',
             'repository': 'RenderKit/oidn', 'revision': '068e16958ed41a39f82ecd266a6353aa251352c4',
             'workflowRun': 47389147414, 'artifactId': 15868878464,
             'executableSha256': sha(EXECUTABLE), 'loadedRuntimeFiles': runtime},
    'nativeSource': {'receiptPath': str(source_receipt), 'receiptSha256': sha(source_receipt),
                     'physicsProgramSha256': native['program']['sha256'],
                     'nativeSamples': native['engine']['samples'], 'nativeDenoising': native['engine']['denoising']},
    'input': {'path': str(source), 'preservedPath': str(raw_copy), 'sha256': entry['sha256'],
              'bytes': source.stat().st_size, 'decodedRgbaSha256': hashlib.sha256(rgba.tobytes()).hexdigest(),
              'width': width, 'height': height, 'mode': 'RGBA8'},
    'conversion': {'stage': 'display-referred LDR sRGB after native AgX display transform',
                   'inputPfm': str(input_pfm), 'inputPfmSha256': sha(input_pfm),
                   'inputFormat': 'Little-endian RGB float32 PFM; original RGB byte values divided by 255',
                   'inputPixelRoundtripExact': True, 'alphaPreservedExactly': True,
                   'auxiliaryGuides': [], 'colourOnly': True,
                   'outputPngEncoding': 'Original OIDN float output rounded to RGBA8 for display; raw native float PFM retained',
                   'floatOutputChannelsOutsideLdrRange': outside},
    'operation': {'command': command, 'filter': 'RT', 'device': 'CPU', 'quality': 'high',
                  'ldr': True, 'srgb': True, 'threads': 4, 'maxMemoryRequestMiB': 1024,
                  'startedAt': started_at, 'finishedAt': datetime.now(timezone.utc).isoformat(),
                  'returnCode': return_code, 'wallSeconds': elapsed,
                  'childUserSeconds': usage.ru_utime, 'childSystemSeconds': usage.ru_stime,
                  'childMaxResidentKiB': usage.ru_maxrss,
                  'logPath': str(log_path), 'logSha256': sha(log_path)},
    'output': {'pngPath': str(output_png), 'pngSha256': sha(output_png), 'pngBytes': output_png.stat().st_size,
               'floatPfmPath': str(output_pfm), 'floatPfmSha256': sha(output_pfm),
               'decodedRgbaSha256': hashlib.sha256(reopened.tobytes()).hexdigest(),
               'width': width, 'height': height},
    'comparisonToRaw': {'kind': 'Pixel differences, not error against a clean reference',
                        'changedRgbPixels': int(np.count_nonzero(np.any(delta != 0, axis=2))),
                        'meanAbsoluteRgbByteDifference': float(np.abs(delta).mean()),
                        'rootMeanSquareRgbByteDifference': float(np.sqrt(np.square(delta.astype(np.float64)).mean()))},
    'wrapperSha256': sha(__file__),
    'limits': ['Colour-only denoising can remove detail or introduce bias; no albedo or normal guides were recorded or invented.',
               'Display-referred LDR route does not replace scene-linear HDR denoising with genuine guide passes.',
               'This CPU CI candidate is operated locally; no stable-release, Mac/DGX or physical-fidelity qualification is inferred.',
               'Raw Cycles frames and the frozen physics remain authoritative source evidence.'],
    'physicsChanged': False, 'visualAcceptance': False,
}
record_path.write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps({'frame': args.frame, 'output': str(output_png), 'pngSha256': record['output']['pngSha256'],
                  'wallSeconds': elapsed, 'maxResidentKiB': usage.ru_maxrss, 'record': str(record_path)}), flush=True)
