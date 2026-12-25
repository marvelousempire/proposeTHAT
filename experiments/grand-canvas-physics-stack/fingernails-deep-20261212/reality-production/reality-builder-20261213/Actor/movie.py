"""Render the actual saved physics project at 30 frames per second in a second process."""
import sys,subprocess,shutil,pathlib,tempfile,json,hashlib
P=pathlib.Path
if '--' in sys.argv:
    import bpy
    work=P(sys.argv[-1]);s=bpy.context.scene;s.cycles.samples=10;s.render.resolution_x=576;s.render.resolution_y=432
    s.render.use_persistent_data=True;s.render.filepath=str(work/'f')
    bpy.ops.render.render(animation=True)
elif __name__=='__main__':
    out=P(sys.argv[1]).resolve();dst=out/'motion.mp4';project=out/'project.blend'
    if dst.exists():raise SystemExit('Choose a fresh run')
    a=json.loads((out/'receipt.json').read_text())
    digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    if a['files']['project.blend']!=digest(project):raise SystemExit('Check project')
    with tempfile.TemporaryDirectory() as folder:
        with (out/'movie.log').open('w') as f:
            subprocess.run(['blender','-b','--disable-autoexec',str(project),'-t','5','--python-exit-code','7','--python',str(P(__file__).resolve()),'--',folder],check=True,stdout=f,stderr=subprocess.STDOUT,timeout=1100)
        n=len(list(P(folder).glob('f*.png')))
        if n!=json.loads((out/'scene.json').read_text())['frames']:raise SystemExit('Missing frame')
        subprocess.run(['ffmpeg','-loglevel','error','-framerate','30','-start_number','1','-i',folder+'/f%04d.png','-vf','hqdn3d=2:1:2:1','-crf','16','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(dst)],check=True)
    (out/'video.json').write_text(json.dumps(dict(source=digest(project),frames=n,fps=30,samples=10,filter='hqdn3d=2:1:2:1',mp4=digest(dst)),indent=2))
