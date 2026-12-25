"""Copy exactly the reviewed upstream Git blobs from a locally available commit.
No checkout hooks, network, installs, executable startup or source mutation.
"""
import hashlib,json,subprocess,sys
from pathlib import Path
checkout=Path(sys.argv[1]).resolve(strict=True)
destination=Path(sys.argv[2]); pins=json.loads(Path(__file__).with_name('source-pins.json').read_text()); revision=pins['revision']
assert subprocess.check_output(['git','-C',str(checkout),'rev-parse',revision],text=True).strip()==revision
# Validate all blobs before writing any files.
objects={}
for name,h in pins['files'].items():
 data=subprocess.check_output(['git','-C',str(checkout),'cat-file','blob',revision+':controllers/'+name]); assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==h,name; objects[name]=data
destination.mkdir(parents=True,exist_ok=False)
for name,data in objects.items():
 p=destination/name; p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
print(f'Staged {len(objects)} hash-checked upstream blobs as data only.')
