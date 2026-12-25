#!/usr/bin/env python3
import json,hashlib,pathlib,sys,subprocess,shutil,struct
def validate(p):
    assert p.get('schema')=='avery.real-human.source/v1','Wrong passport schema'
    assert p.get('owner_authorized') is True,'No source authorization'
    assert p.get('provenance') in ('consented_scan','licensed_real_human_scan'),'Not authorized scan provenance'
    assert isinstance(p.get('source_rights'),str) and p['source_rights'].strip(),'Source rights not recorded'
    h=p.get('measured_height_m')
    assert type(h) in (int,float) and 0.5<=h<=2.7,'Measured full-body height required'
    f=pathlib.Path(p['asset'])
    assert f.is_absolute() and f.is_file() and f.suffix.lower()=='.glb','Readable absolute GLB required'
    assert hashlib.sha256(f.read_bytes()).hexdigest()==p.get('sha256'),'Source SHA-256 mismatch'
    with f.open('rb') as handle: header=handle.read(12)
    assert len(header)==12 and struct.unpack('<4sII',header)==(b'glTF',2,f.stat().st_size),'Not a valid GLB v2 header'
    return f
def main():
    passport=pathlib.Path(sys.argv[1]).resolve()
    validate(json.loads(passport.read_text()))
    blender=shutil.which('blender') or '/Applications/Blender.app/Contents/MacOS/Blender'
    assert pathlib.Path(blender).is_file(),'Blender not found'
    out=pathlib.Path(sys.argv[2]).resolve();out.mkdir(mode=0o700,parents=True,exist_ok=False)
    subprocess.run([blender,'--background','--factory-startup','--disable-autoexec','--python-exit-code','23','--python',str(pathlib.Path(__file__).with_name('render.py')),'--',str(passport),str(out)],check=True,timeout=7200)
    r=json.loads((out/'render-receipt.json').read_text())
    for name,d in r['artifacts'].items():assert hashlib.sha256((out/name).read_bytes()).hexdigest()==d
    subprocess.run([blender,'--background','--disable-autoexec',str(out/'witness.blend'),'--python-exit-code','23','--python-expr',"import bpy; assert any(o.type=='MESH' for o in bpy.context.scene.objects); print('PACKED BLEND READBACK PASS')"],check=True,timeout=120)
    print('RENDER WITNESS SAVED; INDEPENDENT ACCEPTANCE STILL PENDING')
if __name__=='__main__': main()
