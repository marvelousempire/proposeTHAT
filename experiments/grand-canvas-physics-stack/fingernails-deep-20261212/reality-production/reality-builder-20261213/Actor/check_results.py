from pathlib import Path as P
from hashlib import sha256
import json,math,subprocess,struct,sys
def read(p):return json.loads(P(p).read_text())
def write(k,d):P('receipts/'+k+'.json').write_text(json.dumps(d,indent=2)+'\n')
def sha(p):return sha256(P(p).read_bytes()).hexdigest()
builds={}
for k in ('drape','resonator','lamp'):
 p=P('results')/k;r=read(p/'receipt.json')
 for f,h in r['files'].items():assert sha(p/f)==h,f
 for f,name in [('native.py','native'),('builder.py','compiler')]:
  assert any(sha(d/f)==r[name] for d in [P('.'),P('history/first-operators')])
 assert read(p/'scene.json')==read('examples/'+k+'.json')
 view=read(p/'inspect.json');img=(p/'frame.png').read_bytes();glb=(p/'model.glb').read_bytes()
 assert list(struct.unpack('>II',img[16:24]))==view['resolution']==[1152,864] and view['engine']=='CYCLES'
 assert glb[:4]==b'glTF' and struct.unpack('<I',glb[8:12])[0]==len(glb)
 nodes=json.loads(glb[20:20+struct.unpack('<I',glb[12:16])[0]])['nodes']
 assert sorted(n['name'] for n in nodes)==view['meshes']
 builds[k]=dict(frame=sha(p/'frame.png'),glb=sha(p/'model.glb'),parts=len(nodes),resolution=view['resolution'],version=view['blender'],build_seconds=r['wall_seconds'])
 if k!='lamp':
  video=read(p/'video.json');assert video['source']==sha(p/'project.blend') and video['mp4']==sha(p/'motion.mp4')
  assert video['frames']==len(read(p/'trajectory.json'))
  builds[k]['video']=video
assert len(set(v['frame'] for v in builds.values()))==3
write('transfer',builds)
rows=read('results/drape/trajectory.json');minz=[r['silk']['min_z'] for r in rows];maxz=rows[-1]['silk']['max_z']
assert len(rows)==43 and minz[0]-minz[-1]>.4 and 1.48<maxz<1.54
write('cloth',dict(frames=len(rows),vertices=rows[-1]['silk']['vertex_count'],low_at_start_m=minz[0],low_at_end_m=minz[-1],change_m=minz[0]-minz[-1],top_at_end_m=maxz,scope='Extrema of evaluated mesh, no field calibration'))
rows=read('results/resonator/trajectory.json')
zs=[r['marble'][2] for r in rows];g=9.81;gap=1.58-.36-.195
closest=next(i for i in range(1,len(rows)-1) if zs[i-1]>zs[i]<zs[i+1]);ref=math.sqrt(2*gap/g)
assert len(rows)==46 and abs(zs[-1]-.555)<.005 and abs(rows[closest]['seconds']-ref)<1/30
write('contact',dict(first_sample_minimum_s=rows[closest]['seconds'],analytic_time_s=ref,interval_s=1/30,settled_center_m=zs[-1],expected_center_m=.555,difference_m=abs(zs[-1]-.555),scope='Nearest sampled minimum after release, not exact contact time'))
run=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s','tests','-v'],capture_output=True,text=True);assert run.returncode==0
write('behavior',dict(code=run.returncode,text=run.stderr.strip()))
print('Actor read back three native projects and matching GLBs. Motion and contract tests passed.')
