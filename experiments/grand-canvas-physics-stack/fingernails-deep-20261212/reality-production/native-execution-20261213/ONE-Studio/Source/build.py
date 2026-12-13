#!/usr/bin/env python3
"""Join actual native output to the recovered ONE Studio; never run an engine."""
from pathlib import Path
import argparse, base64, hashlib, json, re, shutil

SOURCE_SHA = 'e74b89622a9fcad24794b23753d859a39ed42f5f059596fcf96ec6892d70e917'
HERE = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()

def read_json(path):
    return json.loads(Path(path).read_text())

def file_record(role, path):
    p = Path(path)
    data = p.read_bytes()
    return {'role': role, 'name': p.name, 'bytes': len(data), 'sha256': sha(data),
            'base64': base64.b64encode(data).decode('ascii')}

def make_bundle(engine_root):
    e = engine_root.resolve()
    run = e / 'native-still-1280'
    sources = [
        ('asset', e / 'assets/Avery-Goodman-Engineering-Asset.glb'),
        ('operator', run / 'direct-shot.py'),
        ('project', run / 'Avery-Goodman-Engineering-Shot.blend'),
        ('image', run / 'frame-001.png'),
        ('engine-receipt', run / 'receipt.json'),
        ('execution', e / 'native-still-1280-execution.json'),
        ('runtime', e / 'blender-runtime.json'),
        ('provenance', e / 'production-01/source-receiving.json'),
        ('log', e / 'native-still-1280-process.log'),
        ('project-readback', run / 'independent-readback.json'),
    ]
    files = [file_record(role, path) for role, path in sources]
    by_role = {f['role']: f for f in files}
    receipt = read_json(run / 'receipt.json')
    execution = read_json(e / 'native-still-1280-execution.json')
    runtime = read_json(e / 'blender-runtime.json')
    bindings = [receipt['sourceAssetSha256'] == by_role['asset']['sha256'],
                receipt['receiverSha256'] == by_role['operator']['sha256'],
                receipt['sceneSha256'] == by_role['project']['sha256'],
                receipt['frames'][0]['sha256'] == by_role['image']['sha256'],
                receipt['device'] == 'CPU' and execution['returnCode'] == 0,
                runtime['blender'] == receipt['blender']]
    if not all(bindings):
        raise ValueError('The actual native receipt does not bind these engine files.')
    run_id = sha(':'.join(by_role[r]['sha256'] for r in ['engine-receipt', 'execution', 'project']).encode())
    return {'schema': 'one-studio.native-engine-evidence/v1',
            'kind': 'blender-cycles-cpu-still', 'runId': run_id,
            'scope': 'Actual Linux CPU run evidence. No target Mac/DGX, physical accuracy or visual acceptance claim.',
            'files': files}

def make_gravity_bundle(room_root, runtime_path):
    root = room_root.resolve()
    run = root / 'gravity-reference-received'
    files = [file_record(role, path) for role, path in [
        ('source-project', root / 'app/owner/room-studio/Personal-Reality-Room.blend'),
        ('operator', root / 'app/owner/room-studio/qualify-gravity.py'),
        ('project', run / 'Gravity-Reference.blend'),
        ('trajectory', run / 'trajectory.json'),
        ('reference', run / 'predeclared-reference.json'),
        ('engine-receipt', run / 'receipt.json'),
        ('execution', root / 'gravity-reference-execution.json'),
        ('runtime', runtime_path),
        ('log', root / 'gravity-reference-received.log'),
    ]]
    by_role = {f['role']: f for f in files}
    receipt = read_json(run / 'receipt.json')
    if receipt['source_sha256'] != by_role['source-project']['sha256'] or receipt['script_sha256'] != by_role['operator']['sha256']:
        raise ValueError('Gravity input and operator do not match their producer receipt.')
    run_id = sha(':'.join(by_role[r]['sha256'] for r in ['engine-receipt', 'execution', 'project']).encode())
    return {'schema': 'one-studio.native-engine-evidence/v1',
            'kind': 'blender-bullet-gravity', 'runId': run_id,
            'scope': 'Original native Blender/Bullet one-metre vacuum drop. Bounded reference, no whole-room or target-device qualification.',
            'files': files}

def make_window_bundle(spec_path):
    spec = read_json(spec_path)
    if spec.get('schema') != 'one-studio.window-bundle-source/v1':
        raise ValueError('Exact native-window source paths are required.')
    run, control, compared = (Path(spec[k]).resolve() for k in ['run', 'control', 'compared'])
    receipt = read_json(run / 'receipt.json')
    if len(receipt.get('renders', [])) != 3:
        raise ValueError('Final native window run must contain all three actual renders.')
    sources = [
        ('source-project', Path(spec['source_project'])),
        ('operator', run / 'commission-window.source.py'),
        ('project', run / 'Window-Commissioning.blend'),
        ('measurements', run / 'measurements.json'),
        ('cloth-frames', run / 'native-cloth-frames.json'),
        ('sanity', run / 'numerical-sanity.json'),
        ('engine-receipt', run / 'receipt.json'),
        ('execution', Path(spec['execution'])),
        ('runtime', Path(spec['runtime'])),
        ('comparison', Path(spec['comparison'])),
        ('control-receipt', control / 'receipt.json'),
        ('control-cloth-frames', control / 'native-cloth-frames.json'),
        ('comparison-driven-receipt', compared / 'receipt.json'),
    ]
    for i, render in enumerate(receipt['renders']):
        sources.append(('render-' + str(i), run / render['file']))
    if spec.get('log'):
        sources.append(('log', Path(spec['log'])))
    if spec.get('oidn_root'):
        oidn = Path(spec['oidn_root']).resolve()
        sources.extend([
            ('oidn-operator', oidn / 'window-hero/denoise_native_frame.source.py'),
            ('oidn-source', oidn / 'source-receiving.json'),
            ('oidn-extraction', oidn / 'extraction-receipt.json'),
        ])
        for i, render in enumerate(receipt['renders']):
            record_path = oidn / 'window-hero/records' / ('window-' + str(render['frame']).zfill(3) + '.json')
            record = read_json(record_path)
            sources.extend([
                ('oidn-record-' + str(i), record_path),
                ('oidn-image-' + str(i), oidn / 'window-hero' / Path(record['output']['pngPath']).name),
            ])
    files = [file_record(role, path) for role, path in sources]
    by_role = {f['role']: f for f in files}
    if receipt['source']['sha256'] != by_role['source-project']['sha256'] or receipt['program']['sha256'] != by_role['operator']['sha256']:
        raise ValueError('Window source or operator differs from the actual producer receipt.')
    for role in ['project', 'measurements', 'cloth-frames', 'sanity', 'operator']:
        f = by_role[role]
        if receipt['outputs'].get(f['name']) != f['sha256']:
            raise ValueError('Window output does not match receipt: ' + f['name'])
    run_id = sha(':'.join(by_role[r]['sha256'] for r in ['engine-receipt', 'execution', 'project']).encode())
    return {'schema': 'one-studio.native-engine-evidence/v1',
            'kind': 'blender-native-window', 'runId': run_id,
            'scope': 'Completed native cloth and Cycles experiment driven by one prescribed field, with exact zero-force control. No CFD, live browser physics or target acceptance.',
            'files': files}

def scripts(html):
    return [sha(m.group(0).encode()) for m in re.finditer(r'<script\b[^>]*>[\s\S]*?</script>', html, re.I)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--original', type=Path, required=True)
    source = ap.add_mutually_exclusive_group(required=True)
    source.add_argument('--engine-root', type=Path)
    source.add_argument('--bundle', type=Path)
    gravity = ap.add_mutually_exclusive_group()
    gravity.add_argument('--gravity-root', type=Path)
    gravity.add_argument('--gravity-bundle', type=Path)
    window = ap.add_mutually_exclusive_group()
    window.add_argument('--window-spec', type=Path)
    window.add_argument('--window-bundle', type=Path)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    original_bytes = args.original.read_bytes()
    if sha(original_bytes) != SOURCE_SHA:
        raise SystemExit('Original ONE Studio fingerprint changed; refusing to rewrite it.')
    original = original_bytes.decode('utf-8')
    bundle = make_bundle(args.engine_root) if args.engine_root else read_json(args.bundle)
    gravity_bundle = None
    if args.gravity_root:
        if not args.engine_root:
            raise SystemExit('--gravity-root requires --engine-root for the exact runtime probe.')
        gravity_bundle = make_gravity_bundle(args.gravity_root, args.engine_root / 'blender-runtime.json')
    elif args.gravity_bundle:
        gravity_bundle = read_json(args.gravity_bundle)
    window_bundle = make_window_bundle(args.window_spec) if args.window_spec else read_json(args.window_bundle) if args.window_bundle else None
    packed = json.dumps(bundle, separators=(',', ':'), ensure_ascii=True)
    if '<' in packed:
        packed = packed.replace('<', '\\u003c')
    marker = '<div id="journal"></div>'
    if original.count(marker) != 1:
        raise SystemExit('Original Evidence ledger receiving position changed.')
    html = original.replace(marker, (HERE / 'receiver.html').read_text() + marker, 1)
    html = html.replace('</head>', '<style id="native-engine-style">' + (HERE / 'receiver.css').read_text() + '</style></head>', 1)
    extra = '<script type="application/json" id="native-included-bundle">' + packed + '</script>'
    if gravity_bundle:
        gravity_packed = json.dumps(gravity_bundle, separators=(',', ':'), ensure_ascii=True).replace('<', '\\u003c')
        extra += '<script type="application/json" id="native-gravity-bundle">' + gravity_packed + '</script>'
    if window_bundle:
        window_packed = json.dumps(window_bundle, separators=(',', ':'), ensure_ascii=True).replace('<', '\\u003c')
        extra += '<script type="application/json" id="native-window-bundle">' + window_packed + '</script>'
    extra += '<script id="native-engine-code">' + (HERE / 'receiver.js').read_text() + '</script>'
    left, end = html.rsplit('</body>', 1)
    html = left + extra + '</body>' + end
    before_scripts = scripts(original)
    after_scripts = scripts(html)
    if after_scripts[:len(before_scripts)] != before_scripts:
        raise SystemExit('Original embedded owner scripts changed; refusing delivery.')
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    (out / 'Original').mkdir(exist_ok=True)
    (out / 'Source').mkdir(exist_ok=True)
    (out / 'Original/ONE_Studio_Hyperrealism_Lab.html').write_bytes(original_bytes)
    (out / 'ONE_Studio_Hyperrealism_Lab.html').write_text(html)
    (out / 'native-evidence.json').write_text(packed)
    if gravity_bundle:
        (out / 'gravity-evidence.json').write_text(gravity_packed)
    if window_bundle:
        (out / 'window-evidence.json').write_text(window_packed)
    for name in ['receiver.js', 'receiver.css', 'receiver.html', 'build.py', 'test_receiver.mjs', 'test_browser.py']:
        if (HERE / name).exists():
            shutil.copyfile(HERE / name, out / 'Source' / name)
    receipt = {
        'schema': 'one-studio.native-receiving-build/v1',
        'original_sha256': SOURCE_SHA,
        'entry_sha256': sha((out / 'ONE_Studio_Hyperrealism_Lab.html').read_bytes()),
        'bundle_sha256': sha((out / 'native-evidence.json').read_bytes()),
        'included_run_id': bundle['runId'],
        'gravity_run_id': gravity_bundle['runId'] if gravity_bundle else None,
        'window_run_id': window_bundle['runId'] if window_bundle else None,
        'oidn_postprocess_included': any(f['role'] == 'oidn-record-0' for f in window_bundle['files']) if window_bundle else False,
        'original_embedded_scripts_preserved': len(before_scripts),
        'original_source_untouched': sha(args.original.read_bytes()) == SOURCE_SHA,
        'scope': 'Additive result reception in the original Evidence ledger. No browser engine dispatch, target device or visual acceptance.',
    }
    (out / 'build-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))

if __name__ == '__main__':
    main()
