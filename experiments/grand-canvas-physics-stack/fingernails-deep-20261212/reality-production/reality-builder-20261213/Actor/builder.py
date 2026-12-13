"""Local scene compiler and isolated Blender operator. No plug-ins, scripts or URLs from input."""
import argparse, hashlib, json, math, pathlib, re, shutil, subprocess, sys, time
P=pathlib.Path
ROOT=P(__file__).resolve().parent
def check(ok,msg):
    if not ok: raise ValueError(msg)
def scalar(v,a,b):
    check(type(v) in (int,float) and math.isfinite(v) and a<=v<=b,f'Expected number in [{a},{b}]')
def vec(v,a=-50,b=50):
    check(type(v) is list and len(v)==3,'Provide a three-number vector')
    for n in v: scalar(n,a,b)
def ident(s):check(type(s) is str and re.fullmatch('[a-z][a-z0-9-]{0,39}',s),'Use a unique lowercase name')
def fields(d,req,opt=''):
    check(type(d) is dict and set(req.split())<=d.keys()<=set((req+' '+opt).split()),'Check fields for '+req)
def unique(pairs):
    d=dict(pairs);check(len(d)==len(pairs),'Duplicate field');return d
def validate(d):
    fields(d,'id units camera target objects materials lights frames shot','lens')
    ident(d['id']);check(d['units']=='m','Use metres, Z up')
    for k in ['frames','shot']:check(type(d[k]) is int and 1<=d[k]<=96,'Require 1–96 frames')
    check(d['shot']<=d['frames'],'Shot after simulation')
    vec(d['camera']);vec(d['target']);check(math.dist(d['camera'],d['target'])>.1,'Check camera aim');scalar(d.get('lens',50),18,120)
    check(type(d['materials']) is dict and 1<=len(d['materials'])<=40,'Supply materials')
    for key,m in d['materials'].items():
        ident(key);fields(m,'rgb roughness metallic','grain sheen glow')
        vec(m['rgb'],0,1);scalar(m.get('glow',0),0,12)
        for k in ['roughness','metallic','sheen','grain']:scalar(m.get(k,0),0,1)
    check(type(d['lights']) is list and 1<=len(d['lights'])<=10,'Use 1 to 10 area lights')
    for l in d['lights']:
        fields(l,'at watts size color');vec(l['at']);vec(l['color'],0,1);scalar(l['watts'],1,8000);scalar(l['size'],.02,15)
        check(math.dist(l['at'],d['target'])>.03,'Light requires a direction')
    names={'frame','seconds'};cloth=0
    check(type(d['objects']) is list and 1<=len(d['objects'])<=90,'1 to 90 objects')
    for o in d['objects']:
        fields(o,'name shape at size material','rotation rim role mass_kg gsm bounce top thickness tube')
        ident(o['name']);check(o['name'] not in names,'Duplicate name');names.add(o['name'])
        vec(o['at']);vec(o['size'],.001,30);vec(o.get('rotation',[0]*3),-360,360)
        s=o['shape'];check(s in ['box','cylinder','sphere','ring','cloth','cone'],'Unsupported shape')
        check(isinstance(o['material'],str) and o['material'] in d['materials'],'Material missing')
        role=o.get('role','visual');check(role in ['visual','fall','support'],'Unknown role')
        if 'tube' in o:check(s=='ring','Tube applies to a ring');scalar(o['tube'],.01,.7)
        if s=='cone':
            check(role=='visual' and o['size'][0]==o['size'][1],'Require a circular, visual-only shade')
            scalar(o.get('top'),.01,.999*o['size'][0]);scalar(o.get('thickness'),.0005,.15*min(o['top'],o['size'][2]))
        else:check('top' not in o and 'thickness' not in o,'Taper for shade only')
        if s=='cloth':
            cloth+=1;check(role=='visual' and 'gsm' in o,'Cloth needs gsm and starts flat');scalar(o['gsm'],20,1800)
        else:check('gsm' not in o,'gsm is for cloth')
        if s=='ring':check(role=='visual','Ring has no contact surface')
        if role=='fall':
            scalar(o.get('mass_kg'),.001,500)
            if s=='sphere':check(min(o['size'])==max(o['size']),'Falling ball needs a uniform diameter')
        else:check('mass_kg' not in o,'Mass is for moving bodies')
        if 'rim' in o:check(s in ['box','cylinder'],'Use a rim on a box or cylinder');scalar(o['rim'],0,min(o['size'])*.49)
        if 'bounce' in o:check(role!='visual','Bounce needs a collision body');scalar(o['bounce'],0,1)
    check(cloth<=2,'No more than two sheets per shot')
    return d
def load(f):
    p=P(f);check(p.stat().st_size<=256000,'Recipe too large');return validate(json.loads(p.read_text(),object_pairs_hook=unique))
def digest(f):return hashlib.sha256(P(f).read_bytes()).hexdigest()
def run(recipe,out,quick=False):
    d=load(recipe);blender=shutil.which('blender');check(blender,'Install Blender with Cycles or use check')
    out=P(out).resolve();out.mkdir(parents=True,exist_ok=False)
    (out/'scene.json').write_text(json.dumps(d,indent=2))
    start=time.monotonic()
    for mode in ('render','inspect'):
        cmd=[blender,'-b','--factory-startup','--disable-autoexec','-t','5','--python-exit-code','7','--python',str(ROOT/'native.py'),'--',str(out),mode,'quick' if quick else 'full']
        with (out/(mode+'.log')).open('w') as file:
            ret=subprocess.run(cmd,stdout=file,stderr=subprocess.STDOUT,timeout=750)
        check(ret.returncode==0,'Blender stopped. See '+str(out/(mode+'.log')))
    read=json.loads((out/'inspect.json').read_text())
    check(set(read['meshes'])=={o['name'] for o in d['objects']} and read['engine']=='CYCLES','Scene readback mismatch')
    check((out/'model.glb').read_bytes()[:4]==b'glTF','Missing 3D model')
    check((out/'frame.png').read_bytes().startswith(b'\x89PNG'),'Missing frame')
    files={f.name:digest(f) for f in out.iterdir() if f.is_file()}
    receipt=dict(id=d['id'],mode='quick' if quick else 'full',wall_seconds=round(time.monotonic()-start,3),files=files,
                 compiler=digest(__file__),native=digest(ROOT/'native.py'),field_certification=False)
    (out/'receipt.json').write_text(json.dumps(receipt,indent=2));return receipt
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=['check','build']);p.add_argument('recipe');p.add_argument('--out');p.add_argument('--quick',action='store_true');a=p.parse_args()
    try:
        if a.action=='check':print('Valid:',load(a.recipe)['id'])
        else:
            check(a.out,'Choose an empty new output path with --out')
            print(json.dumps(run(a.recipe,a.out,a.quick),indent=2))
    except (ValueError,OSError,subprocess.TimeoutExpired) as e:sys.exit(str(e))
