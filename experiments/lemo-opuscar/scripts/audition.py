#!/usr/bin/env python3
"""One experiment: qualify Compute That's existing five-second cube method offline.

This is an experiment adapter, not a Lemo renderer or a new video service.
No upstream executable or style text is loaded. Default operation is read-only.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time

OWNER = Path('/Users/averygoodman/Developer/computethat')
OWNER_REVISION = 'a9a4807fcd4e5ea5f9175b082a7c63a3602b8532'
OWNER_HASH = '70323b72a3a01d32fa92b610610be464c2cf2e645d02fd40aaeb5a16c73ebcbf'
UPSTREAM_PIN = '439b98af08b04400f8fd8a8dd19cd773c0c96532'
PRIVATE = Path.home() / '.local/share/hermes-proposethat-watch/lemo-audition-20261129'
FFMPEG = Path.home() / '.local/bin/ffmpeg'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def target(raw):
    p = Path(raw)
    if not p.is_absolute() or p.name in {'', '.', '..'} or p.exists() or p.is_symlink():
        raise ValueError('Use a new absolute result directory; overwrite is refused.')
    if not PRIVATE.is_dir() or PRIVATE.is_symlink() or p.parent.resolve() != PRIVATE.resolve():
        raise ValueError('Result must be a direct child of the declared private experiment root.')
    return p


def owner():
    source = OWNER / 'engine/visual.py'
    if source.is_symlink() or not source.is_file() or digest(source) != OWNER_HASH:
        raise ValueError('Compute That source hash changed; requalify with its owner.')
    head = subprocess.check_output(['git', '-C', str(OWNER), 'rev-parse', 'HEAD'], text=True).strip()
    if head != OWNER_REVISION:
        raise ValueError('Compute That revision changed; no implicit receiving.')
    if not FFMPEG.is_file():
        raise ValueError('Existing local FFmpeg is unavailable; no installer is run.')
    return source


def profile(output):
    quote = lambda s: json.dumps(str(s))
    return '\n'.join([
        '(version 1)', '(allow default)', '(deny network*)',
        '(deny file-read* (subpath ' + quote(Path.home()) + '))',
        '(allow file-read* ' + ' '.join('(subpath ' + quote(p) + ')' for p in
            [output, OWNER / 'engine', Path(__file__).resolve().parent]) +
            ' (literal ' + quote(FFMPEG) + '))',
        '(deny file-write*)',
        '(allow file-write* (subpath ' + quote(output) + ') (literal "/dev/null"))',
    ])


def decode(path):
    raw = subprocess.check_output([str(FFMPEG), '-v', 'error', '-i', str(path),
        '-an', '-f', 'framemd5', '-'], timeout=30, text=True)
    dimensions = [s for s in raw.splitlines() if s.startswith('#dimensions')]
    rows = [s.split(',') for s in raw.splitlines() if s and not s.startswith('#')]
    if len(rows) != 120 or not any('640x360' in s.replace(' ', '') for s in dimensions):
        raise ValueError('Decoded frame count or dimensions differ from the owner recipe.')
    if [int(r[2].strip()) for r in rows] != list(range(120)):
        raise ValueError('Decoded presentation timestamps are not ordered at24fps.')
    if '#tb 0: 1/24' not in raw:
        raise ValueError('Decoded time base differs from24fps.')
    return raw, {r[-1].strip() for r in rows}


def worker(output, sentinel):
    # Parent verifies the pinned owner before starting this constrained worker.
    try:
        sentinel.read_bytes()
        raise ValueError('Sandbox incorrectly admitted an out-of-scope read.')
    except PermissionError:
        pass
    try:
        s = socket.socket()
        s.settimeout(1)
        s.connect(('127.0.0.1', 18003))
        raise ValueError('Sandbox incorrectly admitted network access.')
    except PermissionError:
        pass
    finally:
        if 's' in locals():
            s.close()
    if digest(OWNER / 'engine/visual.py') != OWNER_HASH:
        raise ValueError('Owner changed before constrained execution.')
    spec = importlib.util.spec_from_file_location('accepted_compute_visual', OWNER / 'engine/visual.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    start = time.perf_counter()
    module.render('cube', 'Original geometry method audition', str(output / 'candidate.mp4'),
                  write=True, ffmpeg=str(FFMPEG))
    candidate_seconds = time.perf_counter() - start
    frame = module.cube_frame(0)
    start = time.perf_counter()
    with (output / 'baseline.mp4').open('xb') as file:
        p = subprocess.Popen([str(FFMPEG), '-v', 'error', '-f', 'image2pipe', '-vcodec', 'ppm',
            '-framerate', '24', '-i', 'pipe:0', '-an', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
            '-movflags', 'frag_keyframe+empty_moov', '-f', 'mp4', 'pipe:1'],
            stdin=subprocess.PIPE, stdout=file, stderr=subprocess.PIPE)
        try:
            for _ in range(120):
                p.stdin.write(frame)
            p.stdin.close()
            p.wait(timeout=30)
            if p.returncode:
                raise ValueError('Baseline encoder failed.')
        finally:
            if p.poll() is None:
                p.kill()
                p.wait()
    baseline_seconds = time.perf_counter() - start
    a, animated = decode(output / 'candidate.mp4')
    b, still = decode(output / 'baseline.mp4')
    assert len(animated) > len(still), 'Animated frames do not differ more than the static encoded control.'
    (output / 'candidate.framemd5').write_text(a)
    (output / 'baseline.framemd5').write_text(b)
    for index, stamp in enumerate(['0', '2.5', '4.9']):
        subprocess.run([str(FFMPEG), '-v', 'error', '-ss', stamp, '-i', str(output / 'candidate.mp4'),
            '-frames:v', '1', '-threads', '1', str(output / ('frame-' + str(index) + '.png'))],
            check=True, timeout=30)
    files = sorted(p for p in output.iterdir() if p.is_file() and p.name != 'render.sb')
    receipt = {
        'schema': 'proposethat.lemo-method-audition/v1', 'child': 'lemo-opuscar-r04',
        'observed_at': datetime.now(timezone.utc).isoformat(),
        'upstream_pin': UPSTREAM_PIN, 'upstream_executed': False,
        'render_owner': 'Compute That', 'owner_revision': OWNER_REVISION,
        'owner_source_sha256': OWNER_HASH, 'recipe': 'cube',
        'frames': 120, 'fps': 24, 'seconds': 5, 'width': 640, 'height': 360,
        'sandbox': {'private_read_denied': True, 'network_denied': True},
        'comparison': {'candidate_unique_decoded_frames': len(animated), 'baseline_unique_decoded_frames': len(still),
            'candidate_render_wall_seconds': candidate_seconds, 'baseline_render_wall_seconds': baseline_seconds,
            'baseline_raw_frame_sha256': hashlib.sha256(frame).hexdigest(),
            'baseline_input_identical_frames': 120},
        'artifacts': [{'name': p.name, 'bytes': p.stat().st_size, 'sha256': digest(p)} for p in files],
        'limits': ['Method audition using existing original owner geometry; no upstream style parity or art approval',
            'No99-style installation, voice/music/model load, new service or video-engine adoption',
            'Lossy H264 may give identical baseline inputs several decoded frame hashes; compare observed counts, not an assumed single hash',
            'Wall times measured once on this host; no general performance claim'],
    }
    (output / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')


def verify(output):
    r = json.loads((output / 'receipt.json').read_text())
    if r.get('owner_source_sha256') != OWNER_HASH or r.get('child') != 'lemo-opuscar-r04':
        raise ValueError('Receipt owner or child mismatch.')
    if r.get('sandbox') != {'private_read_denied': True, 'network_denied': True}:
        raise ValueError('Missing actual sandbox denial evidence.')
    if len(r.get('artifacts', [])) != 7:
        raise ValueError('Expected two clips, two decoded-frame manifests and three frames.')
    for item in r['artifacts']:
        name = item['name']
        if Path(name).name != name:
            raise ValueError('Artifact path escape.')
        p = output / name
        if p.is_symlink() or not p.is_file() or digest(p) != item['sha256'] or p.stat().st_size != item['bytes']:
            raise ValueError('Changed or missing artifact: ' + name)
    return r


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--worker', type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    try:
        if args.worker:
            worker(args.output, args.worker)
            return 0
        if args.verify:
            print(json.dumps(verify(args.output), indent=2))
            return 0
        p = target(args.output)
        owner()
        if not args.write:
            print(json.dumps({'write_performed': False, 'output': str(p), 'owner_revision': OWNER_REVISION}))
            return 0
        p.mkdir(mode=0o700)
        sentinel = p.parent / ('.' + p.name + '-outside-sentinel')
        # Exclusive marker creation cannot overwrite user work; preserve on failure.
        with sentinel.open('x') as file:
            file.write('Synthetic sandbox denial marker.\n')
        rules = p / 'render.sb'
        rules.write_text(profile(p))
        try:
            subprocess.run(['/usr/bin/sandbox-exec', '-f', str(rules), sys.executable, '-I',
                str(Path(__file__).resolve()), str(p), '--worker', str(sentinel)], check=True, timeout=180)
        finally:
            sentinel.unlink()
        print(json.dumps(verify(p), indent=2))
        return 0
    except (ValueError, OSError, subprocess.SubprocessError, AssertionError) as error:
        print(json.dumps({'ok': False, 'error': str(error)}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
