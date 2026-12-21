import hashlib,json,sys
from pathlib import Path
root=Path(sys.argv[1]); pins=json.loads(Path(sys.argv[2]).read_text())['files']
paths=list(root.rglob('*'))
assert not any(p.is_symlink() for p in paths),'symlink refused'
actual={str(p.relative_to(root)) for p in paths if p.is_file()}
assert actual==set(pins),f'source file set mismatch; missing={set(pins)-actual}; extra={actual-set(pins)}'
for name,expected in pins.items():
 data=(root/name).read_bytes(); assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==expected,name
print(f'PASS: {len(pins)} upstream source blob hashes and exact subset')
