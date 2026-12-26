"""Recompile the exact existing Pineal C BM25 referee; compare only synthetic indexes."""
import ctypes as C
import hashlib
import json
import math
import pathlib
import subprocess
import sys
import tempfile

PINS = {'src/pn_bm25.c': '43b180b77e54924698b62bf008f03c1e3260a219',
        'include/pineal.h': 'bab1d0b357eb8b9fbb94d8c615a82490c7bdf7c6'}
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
    assert len(sys.argv) == 3, 'usage: referee.py PINNED_KERNEL_SOURCE SYNTHETIC_OUTPUT'
    source, output = (pathlib.Path(x).resolve(strict=True) for x in sys.argv[1:])
    receipt = json.loads((output / 'index-receipt.json').read_text())
    assert receipt['scope'] == 'synthetic lexical index only'
    files = {n: output / (n + '.sqlite') for n in ('original', 'revised', 'rebuilt')}
    before = {n: digest(p) for n, p in files.items()}
    assert all(before[n] == receipt[n + '_index_sha256'] for n in files)
    with tempfile.TemporaryDirectory(prefix='pineal-native-referee-') as tmp:
        root = pathlib.Path(tmp)
        for name, pin in PINS.items():
            raw = (source / name).read_bytes()
            blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
            assert blob == pin, 'HOLD: Pineal source fingerprint differs'
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
        libpath = root / 'referee.so'
        subprocess.run(['cc', '-std=c99', '-O2', '-fPIC', '-shared', '-ffp-contract=off', '-I', str(root/'include'), str(root/'src/pn_bm25.c'), '-o', str(libpath), '-lsqlite3'], check=True)
        lib = C.CDLL(str(libpath))
        lib.pn_bm25_open.argtypes = [C.POINTER(C.c_void_p), C.c_char_p]
        lib.pn_bm25_close.argtypes = [C.c_void_p]
        lib.pn_bm25_close.restype = None
        lib.pn_bm25_search.argtypes = [C.c_void_p, C.c_char_p, C.c_char_p, C.c_uint32, C.c_void_p, C.POINTER(C.c_double), C.POINTER(C.c_size_t)]
        lib.pn_bm25_sqlite_version.restype = C.c_char_p
        def search(path, query, scope=None):
            handle = C.c_void_p()
            assert lib.pn_bm25_open(C.byref(handle), str(path).encode()) == 0
            try:
                ids, scores, count = C.create_string_buffer(1280), (C.c_double * 10)(), C.c_size_t()
                assert lib.pn_bm25_search(handle, query.encode(), scope.encode() if scope else None, 10, ids, scores, C.byref(count)) == 0
                return [[ids.raw[i*128:(i+1)*128].split(b'\0',1)[0].decode(), scores[i]] for i in range(count.value)]
            finally:
                lib.pn_bm25_close(handle)
        comparisons = 0
        for edition in ('revised', 'rebuilt'):
            for q in receipt['queries']:
                got = search(files[edition], q['query'], q['source'])
                expected = q['rows']
                assert [r[0] for r in got] == [r[0] for r in expected], (edition, q, got)
                assert all(math.isclose(a[1], b[1], rel_tol=1e-12, abs_tol=1e-15) for a,b in zip(got,expected))
                comparisons += 1
        assert search(files['original'], 'topaz') == []
        assert [r[0] for r in search(files['original'], 'citrine')] == ['alpha']
        assert before == {n: digest(p) for n,p in files.items()}
        print(json.dumps({'scope':'exact Pineal C lexical referee on synthetic output', 'source_blobs':PINS, 'sqlite':lib.pn_bm25_sqlite_version().decode(), 'matched_rankings_and_scores':comparisons, 'historical_reads':2, 'all_index_bytes_unchanged':True, 'rust_runtime_tested':False,'production_changed':False},sort_keys=True))
if __name__ == '__main__':
    main()
