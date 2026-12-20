#!/usr/bin/env python3
import sys,pathlib,json,hashlib,zipfile,stat,subprocess
root=pathlib.Path(__file__).resolve().parents[1]
out=pathlib.Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
archive=root/'Foundry-Creation.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='c609e7c73708623f050eb67ed7b15dd7e4bb73dd974a8f91f70a5efbad590f80','Original Foundry source differs'
with zipfile.ZipFile(archive) as z:
    assert all(not pathlib.PurePosixPath(i.filename).is_absolute() and '..' not in pathlib.PurePosixPath(i.filename).parts and not stat.S_ISLNK(i.external_attr>>16) for i in z.infolist())
    z.extractall(out/'source')
sys.path.insert(0,str(out/'source/Foundry-Creation/Tools'))
import bench,creation_service
b=bench.Bench(out/'runs')
try:
    r=creation_service.rehearse(b,(root/'contracts/Blueprint.json').read_bytes())
    (out/'Owner-Evidence.zip').write_bytes(creation_service.archive(b.runs/'creations',r['id']))
    print(json.dumps(r,indent=2))
except Exception as e:
    print('HOLD:',str(e),file=sys.stderr);raise
finally: b.close()
