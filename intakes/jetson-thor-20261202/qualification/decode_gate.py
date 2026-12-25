#!/usr/bin/env python3
"""Bounded, local-only synthetic video decode qualification. Not AI inference."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile
import time

FRAMES = 90
WIDTH, HEIGHT, FPS = 1920, 1080, 30


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(65536), b''):
            h.update(block)
    return h.hexdigest()


def command(args, timeout=40):
    return subprocess.run(args, check=True, capture_output=True, text=True,
                          timeout=timeout, stdin=subprocess.DEVNULL).stdout


def binary(name):
    found = shutil.which(name)
    if not found:
        raise ValueError(f'HOLD: existing {name} not found; no installation attempted')
    return str(Path(found).resolve())


def create_fixture(ffmpeg, path):
    # Exclusive output; generated pixels only, no external media or device access.
    with tempfile.TemporaryDirectory(prefix='thor-fixture-') as d:
        tmp = Path(d) / 'fixture.mp4'
        command([ffmpeg, '-nostdin', '-v', 'error', '-f', 'lavfi', '-i',
                 'testsrc2=size=1920x1080:rate=30', '-frames:v', str(FRAMES),
                 '-an', '-c:v', 'libx264', '-threads', '1', '-preset', 'ultrafast',
                 '-pix_fmt', 'yuv420p', '-map_metadata', '-1', str(tmp)])
        with path.open('xb') as f:
            f.write(tmp.read_bytes())
    return {'fixture_sha256': digest(path), 'frames': FRAMES, 'synthetic': True}


def check_fixture(ffprobe, path):
    info = json.loads(command([ffprobe, '-v', 'error', '-protocol_whitelist',
        'file,pipe', '-f', 'mov', '-enable_drefs', '0', '-show_entries',
        'stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames',
        '-of', 'json', str(path)]))
    streams = info.get('streams', [])
    if len(streams) != 1:
        raise ValueError('HOLD: fixture must have exactly one video stream')
    s = streams[0]
    expected = {'codec_type': 'video', 'codec_name': 'h264', 'width': WIDTH,
                'height': HEIGHT, 'r_frame_rate': '30/1', 'nb_frames': str(FRAMES)}
    if any(s.get(k) != v for k, v in expected.items()):
        raise ValueError('HOLD: fixture does not match the fixed 90-frame H.264 profile')


def decode(ffmpeg, path):
    start = time.monotonic()
    progress = command([ffmpeg, '-nostdin', '-v', 'error', '-xerror', '-nostats',
        '-progress', 'pipe:1', '-protocol_whitelist', 'file,pipe', '-hwaccel', 'none',
        '-threads', '1', '-f', 'mov', '-enable_drefs', '0', '-i', str(path),
        '-map', '0:v:0', '-an', '-sn', '-dn', '-frames:v', str(FRAMES + 1),
        '-threads', '1', '-f', 'null', '-'])
    frames = [int(line.split('=', 1)[1]) for line in progress.splitlines()
              if line.startswith('frame=')]
    if not frames or frames[-1] != FRAMES or 'progress=end' not in progress.splitlines():
        raise ValueError('HOLD: incomplete decode')
    elapsed = time.monotonic() - start
    return {'frames': frames[-1], 'elapsed_s': elapsed, 'fps': frames[-1] / elapsed}


def run(ffmpeg, ffprobe, fixture, streams, label):
    if fixture.is_symlink() or not fixture.is_file() or fixture.stat().st_size > 20_000_000:
        raise ValueError('HOLD: use a regular, generated fixture under 20 MB')
    with tempfile.TemporaryDirectory(prefix='thor-decode-') as d:
        path = Path(d) / 'fixture.mp4'
        with fixture.open('rb') as source:
            payload = source.read(20_000_001)
        if len(payload) > 20_000_000:
            raise ValueError('HOLD: fixture exceeds size limit')
        path.write_bytes(payload)
        check_fixture(ffprobe, path)
        fixture_hash = digest(path)
        start = time.monotonic()
        with ThreadPoolExecutor(max_workers=streams) as pool:
            results = list(pool.map(lambda _: decode(ffmpeg, path), range(streams)))
        elapsed = time.monotonic() - start
    return {'schema': 'proposethat.synthetic-decode/v1', 'label': label,
            'observed_at': datetime.now(timezone.utc).isoformat(),
            'system': platform.system(), 'architecture': platform.machine(),
            'ffmpeg_sha256': digest(Path(ffmpeg)),
            'ffmpeg_version': command([ffmpeg, '-version']).splitlines()[0],
            'fixture_sha256': fixture_hash, 'mode': 'software-decode-one-thread-per-stream',
            'streams': streams, 'stream_results': results, 'wall_s': elapsed,
            'aggregate_fps': streams * FRAMES / elapsed,
            'all_streams_realtime': all(r['elapsed_s'] <= FRAMES / FPS for r in results),
            'ai_inference_measured': False, 'chat_measured': False,
            'purchase_decision': 'HOLD: decode only; owner inference and concurrent chat proof needed'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    prepare = sub.add_parser('prepare')
    prepare.add_argument('fixture', type=Path)
    measure = sub.add_parser('run')
    measure.add_argument('fixture', type=Path)
    measure.add_argument('--streams', type=int, choices=(1, 4), default=1)
    measure.add_argument('--label', choices=('sandbox', 'fivemac', 'dgx-spark', 'jetson-thor'), required=True)
    measure.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.action == 'prepare':
            if args.fixture.exists() or args.fixture.is_symlink():
                raise ValueError('HOLD: fixture output already exists')
            result = create_fixture(binary('ffmpeg'), args.fixture)
        else:
            if args.out.exists() or args.out.is_symlink():
                raise ValueError('HOLD: receipt output already exists')
            result = run(binary('ffmpeg'), binary('ffprobe'), args.fixture,
                         args.streams, args.label)
            with args.out.open('x') as f:
                json.dump(result, f, indent=2, allow_nan=False)
                f.write('\n')
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        parser.exit(2, f'HOLD: {type(exc).__name__}; no successful receipt produced\n')


if __name__ == '__main__':
    main()
