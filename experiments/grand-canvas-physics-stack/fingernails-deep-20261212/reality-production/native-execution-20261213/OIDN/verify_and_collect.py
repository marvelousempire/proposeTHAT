"""Independent file readback of the actual OIDN outputs and their raw sources."""
import hashlib
import json
import pathlib
import shutil
import statistics

import numpy as np
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent
PACKAGE = BASE / 'official-ci-068e16958ed4'
sha = lambda path: hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
extraction = json.loads((BASE / 'extraction-receipt.json').read_text())
expected_runtime = {row['path']: row['sha256'] for row in extraction['files']}
wrapper_sha = sha(BASE / 'denoise_native_frame.py')


def pfm(path):
    # Reopen the native format independently of the producing wrapper.
    with pathlib.Path(path).open('rb') as stream:
        magic = stream.readline().decode('ascii').strip()
        dimensions = tuple(map(int, stream.readline().split()))
        scale = float(stream.readline().strip())
        data = np.fromfile(stream, dtype='<f4')
    assert magic == 'PF' and scale == -1
    width, height = dimensions
    assert data.size == width * height * 3
    return data.reshape(height, width, 3)[::-1].copy()


for folder, expected_count in [('window-hero', 3), ('window-motion', 41)]:
    directory = BASE / folder
    paths = sorted((directory / 'records').glob('window-*.json'))
    assert len(paths) == expected_count
    frames = []
    common_native_path = None
    native = None
    for path in paths:
        record = json.loads(path.read_text())
        assert record['wrapperSha256'] == wrapper_sha
        native_path = pathlib.Path(record['nativeSource']['receiptPath'])
        assert sha(native_path) == record['nativeSource']['receiptSha256']
        if common_native_path is None:
            common_native_path = native_path
            native = json.loads(native_path.read_text())
        assert native_path == common_native_path
        source_entry = next(item for item in native['renders'] if item['frame'] == record['frame'])
        assert record['nativeSource']['physicsProgramSha256'] == native['program']['sha256'] == 'ed3d75a5f341fe59a0b6d7230abc4b274691f2f126185845e6570db5f30c06ca'
        source = pathlib.Path(record['input']['path'])
        copy = pathlib.Path(record['input']['preservedPath'])
        png = pathlib.Path(record['output']['pngPath'])
        assert sha(source) == sha(copy) == source_entry['sha256'] == record['input']['sha256']
        assert sha(png) == record['output']['pngSha256']
        assert sha(record['conversion']['inputPfm']) == record['conversion']['inputPfmSha256']
        assert sha(record['output']['floatPfmPath']) == record['output']['floatPfmSha256']
        raw_image = Image.open(source)
        filtered_image = Image.open(png)
        assert raw_image.mode == filtered_image.mode == 'RGBA'
        assert raw_image.size == filtered_image.size == (record['input']['width'], record['input']['height'])
        raw = np.array(raw_image)
        display = np.array(filtered_image)
        assert hashlib.sha256(raw.tobytes()).hexdigest() == record['input']['decodedRgbaSha256']
        assert hashlib.sha256(display.tobytes()).hexdigest() == record['output']['decodedRgbaSha256']
        assert np.array_equal(raw[:, :, 3], display[:, :, 3])
        input_float = pfm(record['conversion']['inputPfm'])
        output_float = pfm(record['output']['floatPfmPath'])
        assert input_float.shape == output_float.shape == raw[:, :, :3].shape
        assert np.isfinite(input_float).all() and np.isfinite(output_float).all()
        assert np.array_equal(np.rint(input_float * 255).astype(np.uint8), raw[:, :, :3])
        assert np.array_equal(np.rint(np.clip(output_float, 0, 1) * 255).astype(np.uint8), display[:, :, :3])
        assert not np.array_equal(raw[:, :, :3], display[:, :, :3])
        assert record['conversion']['colourOnly'] and record['conversion']['auxiliaryGuides'] == []
        assert record['operation']['returnCode'] == 0 and record['operation']['ldr'] and record['operation']['srgb']
        assert record['operation']['quality'] == 'high' and record['operation']['device'] == 'CPU'
        for runtime in record['tool']['loadedRuntimeFiles']:
            path_on_disk = pathlib.Path(runtime['path'])
            relative = str(path_on_disk.relative_to(PACKAGE))
            assert sha(path_on_disk) == runtime['sha256'] == expected_runtime[relative]
        frames.append({'frame': record['frame'], 'rawNativePng': str(source),
                       'rawPreservedPng': str(copy), 'rawSha256': record['input']['sha256'],
                       'outputPng': str(png), 'outputSha256': record['output']['pngSha256'],
                       'floatOutputPfm': record['output']['floatPfmPath'],
                       'floatOutputSha256': record['output']['floatPfmSha256'],
                       'recordPath': str(path), 'recordSha256': sha(path),
                       'nativeProcessWallSeconds': record['operation']['wallSeconds'],
                       'nativeProcessPeakResidentKiB': record['operation']['childMaxResidentKiB'],
                       'pixelAndProvenanceReadback': 'PASS'})
    assert [row['frame'] for row in frames] == [row['frame'] for row in native['renders']]
    shutil.copyfile(BASE / 'denoise_native_frame.py', directory / 'denoise_native_frame.source.py')
    timings = [frame['nativeProcessWallSeconds'] for frame in frames]
    receipt = {
        'schema': 'dream-machine.original-oidn-sequence/v1', 'set': folder,
        'tool': {'name': 'Intel Open Image Denoise', 'version': '2.5.2',
                 'status': 'Original upstream CI candidate; not stable release 2.5.1',
                 'repository': 'RenderKit/oidn', 'revision': '068e16958ed41a39f82ecd266a6353aa251352c4',
                 'workflowRun': 47389147414, 'artifactId': 15868878464,
                 'archiveSha256': extraction['archiveSha256'],
                 'executableSha256': expected_runtime['bin/oidnDenoise'],
                 'extractionReceipt': str(BASE / 'extraction-receipt.json'),
                 'extractionReceiptSha256': sha(BASE / 'extraction-receipt.json'),
                 'sourceReceivingReceipt': str(BASE / 'source-receiving.json'),
                 'sourceReceivingReceiptSha256': sha(BASE / 'source-receiving.json')},
        'operation': {'filter': 'RT', 'device': 'CPU', 'quality': 'high', 'ldr': True,
                      'srgb': True, 'threads': 4, 'requestedMaxMemoryMiB': 1024,
                      'colourOnly': True, 'auxiliaryGuides': [],
                      'stage': 'LDR/sRGB after native AgX display transform',
                      'wrapperSource': str(directory / 'denoise_native_frame.source.py'),
                      'wrapperSha256': wrapper_sha},
        'rawNativeReceipt': str(common_native_path), 'rawNativeReceiptSha256': sha(common_native_path),
        'frozenPhysicsProgramSha256': native['program']['sha256'],
        'rawNativeSamples': native['engine']['samples'], 'frameCount': len(frames),
        'dimensions': [record['input']['width'], record['input']['height']],
        'frames': frames,
        'timing': {'scope': 'Original CLI process intervals, including CLI file IO and process startup; excludes wrapper format conversion and verification',
                   'sumSeconds': sum(timings), 'minSeconds': min(timings),
                   'medianSeconds': statistics.median(timings), 'maxSeconds': max(timings),
                   'maxResidentKiB': max(frame['nativeProcessPeakResidentKiB'] for frame in frames)},
        'independentReadback': {'status': 'PASS', 'nativeRawHashesUnchanged': True,
                                'allRawInputsPreserved': True, 'dimensionsUnchanged': True,
                                'inputRgbPfmRoundtripExact': True, 'alphaExact': True,
                                'displayPngMatchesOriginalEngineFloatOutputQuantization': True,
                                'observedRuntimeFilesMatchReceivedArchive': True},
        'qualification': {'physicalFidelity': False, 'visualAcceptance': False,
                          'intendedDeviceAcceptance': False, 'temporalDenoising': False,
                          'limits': ['Colour-only denoising can remove detail or introduce bias.',
                                     'LDR/sRGB postprocessing does not establish a scene-linear guided HDR result.',
                                     'Motion images are filtered independently; no temporal denoiser is claimed.',
                                     'CI build, local CPU operation; not a stable-release or intended-device qualification.']},
    }
    (directory / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    readback = {'schema': 'dream-machine.original-oidn-independent-readback/v1',
                'status': 'PASS', 'sequenceReceiptSha256': sha(directory / 'receipt.json'),
                'verifierSha256': sha(__file__), 'frameCount': len(frames),
                'checks': receipt['independentReadback'],
                'sourceFrameNumbers': [frame['frame'] for frame in frames],
                'scope': 'Actual source/output pixels, float files, dimensions, runtime and receipt hashes independently reopened; no clean-reference image-quality metric is inferred.'}
    (directory / 'independent-readback.json').write_text(json.dumps(readback, indent=2) + '\n')
    print(json.dumps({'set': folder, 'receipt': str(directory / 'receipt.json'),
                      'receiptSha256': sha(directory / 'receipt.json'), 'readback': str(directory / 'independent-readback.json'),
                      'frameCount': len(frames), 'timing': receipt['timing']}), flush=True)
