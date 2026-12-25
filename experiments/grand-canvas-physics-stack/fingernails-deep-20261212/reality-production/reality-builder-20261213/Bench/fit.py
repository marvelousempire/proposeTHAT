"""Compare aligned 16 bit linear RGB swatches. Fitting may only use 'key'. One held-out light."""
import hashlib,math,json,struct,subprocess,argparse,array,sys
from pathlib import Path as P
def read(p):
 a=p.read_bytes()
 if a[:8]!=b'\x89PNG\r\n\x1a\n' or struct.unpack('>IIBB',a[16:26])!=(256,256,16,2):raise ValueError('Need 256 square linear RGB 16-bit PNG')
 pixels=subprocess.check_output(['ffmpeg','-v','error','-f','image2pipe','-i','-','-frames:v','1','-f','rawvideo','-pix_fmt','rgb48le','-'],input=a)
 v=array.array('H');v.frombytes(pixels)
 if sys.byteorder!='little':v.byteswap()
 if len(v)!=256*256*3:raise ValueError('Unexpected image size')
 data=[v[3*i+c]/65535 for i in range(65536) if (i%256-127.5)**2+(i//256-127.5)**2<100**2 for c in range(3)]
 if max(data)>=.999 or max(data)<.0005:raise ValueError('Clipped or dark swatch '+p.name)
 return data
def error(a,b):
 return math.sqrt(sum((x-y)**2 for x,y in zip(a,b))/sum(x*x for x in a))
def fit(folder,reference):
 setup=json.loads((folder/'setup.json').read_text())
 seen={}
 def record(p):
  seen[p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
  return read(p)
 def sample(name,r):return record(folder/(name+'-'+str(round(100*r))+'.png'))
 key=record(reference/'key-reference.png')
 scores=[(r,error(key,sample('key',r))) for r in setup['candidates']]
 ranked=sorted(scores,key=lambda x:x[1]);best,fit_error=ranked[0]
 check=record(reference/'check-reference.png')
 if seen['check-reference.png']==seen['key-reference.png']:raise ValueError('Check must use the other light')
 second_scores=[(r,error(check,sample('check',r))) for r in setup['candidates']]
 second=dict(second_scores)[best]
 return dict(reference='synthetic' if folder.resolve()==reference.resolve() else 'external, unverified',roughness=best,training_scores=scores,check_scores=second_scores,training_error=fit_error,check_error=second,margin=ranked[1][1]-fit_error,method='relative RGB L2 on a centered disk of radius 100 px',files=seen,within_example_limits=max(second,fit_error)<.10 and ranked[1][1]-fit_error>.015,certified=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('scan',type=P);p.add_argument('--reference',type=P);p.add_argument('--export',type=P);a=p.parse_args()
 r=fit(a.scan,a.reference or a.scan);print(json.dumps(r,indent=2))
 if a.export:
  if not r['within_example_limits']:raise SystemExit('Check failed or ambiguous. Original recipe preserved.')
  scene=json.loads((P(__file__).resolve().parents[1]/'Actor/examples/lamp.json').read_text())
  scene['materials']['toasted-copper']['roughness']=r['roughness']
  with a.export.open('x') as f:json.dump(scene,f,indent=2)
