// Ideogram 4.6 Dev: bounded receiving helper for the existing ComfyUI owner.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const ROOT=path.dirname(fileURLToPath(import.meta.url));
export const REPO='ideogram-ai/Ideogram-4.6-dev-Comfy';
export const TEMPLATES=[
 ['image_ideogram_4_6_image_edit.json','4c11a13120e354e70ebcd20f197e3886b961a084','2ae6fc652eb2c3a06e0e7c27009871488d87b799'],
 ['image_ideogram_4_6_text_to_image.json','3e8383770ee8e4e7fb0665a7184e149f78fb7a5c','5e5b3b657e599b5ef653304e5fc4db8fa2eb3fbd']];
export const required=['UNETLoader','CLIPLoader','VAELoader','LoraLoader','Ideogram46MagicPrompt','Ideogram46Snapback','Ideogram4Scheduler','ReferenceMultiLatent','SamplerCustomAdvanced','SaveImage'];
export function modelPaths(profile){
 if(!['bf16','int8'].includes(profile))throw Error('Choose bf16 or int8 explicitly');
 const p=profile==='bf16'?'bf16':'int8_convrot';
 return [`diffusion_models/ideogram_4.6_${p}.safetensors`,`text_encoders/qwen3vl_8b_${p}.safetensors`,'vae/flux2-vae.safetensors','loras/qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors'];
}
export function makeLock(info,profile){
 if(!/^[0-9a-f]{40}$/.test(info.sha))throw Error('Missing exact model revision');
 return {schema:'proposethat.ideogram-receive/v1',repo:REPO,revision:info.sha,profile,files:modelPaths(profile).map(file=>{
  const s=info.siblings?.find(x=>x.rfilename===file), sha256=s?.lfs?.sha256, size=s?.lfs?.size??s?.size;
  if(!/^[0-9a-f]{64}$/.test(sha256??'')||!Number.isSafeInteger(size)||size<=0)throw Error('Missing published SHA256/size for '+file);
  return {file,sha256,size};
 })};
}
export function validateLock(l){
 if(l.schema!=='proposethat.ideogram-receive/v1'||l.repo!==REPO||!Array.isArray(l.files))throw Error('Invalid lock identity');
 const expected=modelPaths(l.profile);if(l.files.length!==expected.length||l.files.some((f,i)=>f.file!==expected[i]))throw Error('Unexpected weight paths');
 return makeLock({sha:l.revision,siblings:l.files.map(x=>({rfilename:x.file,lfs:{sha256:x.sha256,size:x.size}}))},l.profile);
}
export function blobHash(b){return crypto.createHash('sha1').update(`blob ${b.length}\0`).update(b).digest('hex');}
export async function shaFile(p){const h=crypto.createHash('sha256');for await(const b of fs.createReadStream(p))h.update(b);return h.digest('hex');}
export function checkRegular(p){const s=fs.lstatSync(p);if(!s.isFile()||s.isSymbolicLink())throw Error('Not a regular file: '+p);return s;}
export async function verify(p,e){if(checkRegular(p).size!==e.size||await shaFile(p)!==e.sha256)throw Error('Weight integrity mismatch: '+e.file);}
export function safeDir(p){p=path.resolve(p);if(fs.realpathSync(p)!==p||!fs.statSync(p).isDirectory())throw Error('Use a real, non-symlink directory: '+p);return p;}
export function mkdirChild(root,rel){let p=safeDir(root);for(const n of rel.split('/')){if(!n||n==='.'||n==='..')throw Error('Unsafe directory');p=path.join(p,n);try{fs.mkdirSync(p,{mode:0o700});}catch(e){if(e.code!=='EEXIST')throw e;}safeDir(p);}return p;}
export async function place(src,dst,e){await verify(src,e);if(fs.existsSync(dst)||(()=>{try{fs.lstatSync(dst);return true;}catch{return false;}})()){await verify(dst,e);return 'retained';}
 // Same-filesystem hard link is atomic and refuses overwrites. Cross-volume files are staged and verified first.
 try{fs.linkSync(src,dst);return 'linked';}catch(err){if(err.code!=='EXDEV')throw err;}
 const tmp=path.join(path.dirname(dst),'.ideogram-'+crypto.randomUUID());
 try{fs.copyFileSync(src,tmp,fs.constants.COPYFILE_EXCL);await verify(tmp,e);fs.linkSync(tmp,dst);return 'copied';}finally{if(fs.existsSync(tmp))fs.unlinkSync(tmp);}
}
export function checkNodes(nodes){const missing=required.filter(n=>!Object.hasOwn(nodes,n));if(missing.length)throw Error('Existing ComfyUI needs owner-approved update; missing '+missing.join(', '));}
export function localURL(s){const u=new URL(s);if(u.protocol!=='http:'||!['127.0.0.1','[::1]'].includes(u.hostname)||u.username||u.password||u.pathname!=='/'||u.search||u.hash)throw Error('Explicit loopback ComfyUI URL required');return u.origin;}
export function workflow(b,expected,profile){if(blobHash(b)!==expected)throw Error('Official workflow fingerprint mismatch');const g=JSON.parse(b);if(!Array.isArray(g.nodes)||!g.nodes.some(n=>n.type==='Ideogram4Scheduler'&&n.widgets_values?.[0]===12)||!g.nodes.some(n=>n.type==='Ideogram46MagicPrompt'))throw Error('Unexpected official workflow structure');
 for(const n of g.nodes){if(profile==='bf16'&&['UNETLoader','CLIPLoader'].includes(n.type))n.widgets_values[0]=n.widgets_values[0].replace('int8_convrot','bf16');if(n.properties?.models)for(const m of n.properties.models){if(profile==='bf16')m.name=m.name.replace('int8_convrot','bf16');delete m.url;}if(n.type==='SaveImage')n.widgets_values[0]='ideogram_trial/'+(g.nodes.some(x=>x.type==='Ideogram46Snapback')?'edit':'generate');}
 // These are UI graph copies, not API graphs or a claim of model execution.
 return g;
}
function writeNew(p,data){fs.writeFileSync(p,typeof data==='string'?data:JSON.stringify(data,null,2)+'\n',{flag:'wx',mode:0o600});}
function run(cmd,args,opts={}){const r=spawnSync(cmd,args,{stdio:'inherit',...opts});if(r.error||r.status!==0)throw Error(cmd+' failed; prior files preserved');}
async function get(url){const r=await fetch(url,{redirect:'error',signal:AbortSignal.timeout(30000)});if(!r.ok)throw Error('Read failed: '+r.status+' '+url);return r;}
async function main(){
 const [action,...argv]=process.argv.slice(2);const arg=k=>{const i=argv.indexOf(k);return i>=0?argv[i+1]:undefined;};
 if(!['doctor','plan','stage','receive','open'].includes(action))throw Error('Use doctor, plan, stage, receive or open; see README.md');
 const rootArg=arg('--comfy-root');if(!rootArg||!path.isAbsolute(rootArg))throw Error('Explicit absolute ComfyUI checkout required');const root=safeDir(rootArg);checkRegular(path.join(root,'main.py'));const modelRoot=safeDir(path.join(root,'models'));
 const url=localURL(arg('--url')??'');const stage=arg('--stage');if(!stage||!path.isAbsolute(stage))throw Error('Explicit absolute private staging directory required');
 const st=safeDir(stage);if(st===root||st.startsWith(root+path.sep)||root.startsWith(st+path.sep))throw Error('Stage and ComfyUI checkout must be separate');
 const lockPath=path.join(st,'weights.lock.json');
 const nodes=await (await get(url+'/object_info')).json();checkNodes(nodes);
 if(action==='doctor'){console.log(JSON.stringify({state:'source-compatible-node-list-only',host:os.hostname(),platform:os.platform(),arch:os.arch(),memory_bytes:os.totalmem(),comfy_root:root,comfy_url:url,runtime_tested:false},null,2));return;}
 if(action==='plan'){const profile=arg('--profile');modelPaths(profile);const info=await (await get('https://huggingface.co/api/models/'+REPO+'?blobs=true')).json();const lock=makeLock(info,profile);writeNew(lockPath,lock);console.log(JSON.stringify(lock,null,2));console.log('Plan only. Review license, host and exact file hashes before stage.');return;}
 const lock=validateLock(JSON.parse(fs.readFileSync(lockPath,'utf8')));
 if(action==='stage'||action==='receive'){
  if(!argv.includes('--license-reviewed')||!argv.includes('--owner-approved-trial'))throw Error('HOLD: explicit local license review and owner-approved nonproduction trial required');
 }
 if(action==='stage'){
  const weights=mkdirChild(st,'weights');const free=fs.statfsSync(st,{bigint:true});const needed=lock.files.reduce((s,e)=>s+(fs.existsSync(path.join(weights,e.file))?0n:BigInt(e.size)),0n);if(free.bavail*free.bsize<needed+2n*1024n**3n)throw Error('Insufficient stage disk space (full download plus 2 GiB reserve)');
  for(const e of lock.files){const dir=mkdirChild(weights,path.dirname(e.file));const dest=path.join(dir,path.basename(e.file));if(!fs.existsSync(dest)){try{fs.lstatSync(dest);throw Error('Refusing dangling weight symlink');}catch(e){if(e.code!=='ENOENT')throw e;}run('hf',['download',REPO,e.file,'--revision',lock.revision,'--local-dir',weights],{env:{...process.env,HF_HUB_DISABLE_TELEMETRY:'1',HF_ENDPOINT:'https://huggingface.co'}});}await verify(dest,e);}
  const workflows=mkdirChild(st,'workflows');for(const [name,rev,sha] of TEMPLATES){const p=path.join(workflows,name);if(fs.existsSync(p)){const original=fs.readFileSync(path.join(workflows,'original-'+name));const expected=JSON.stringify(workflow(original,sha,lock.profile),null,2)+'\n';if(fs.readFileSync(p,'utf8')!==expected)throw Error('Existing workflow differs: '+name);continue;}const source=await get(`https://raw.githubusercontent.com/Comfy-Org/workflow_templates/${rev}/templates/${name}`);const b=Buffer.from(await source.arrayBuffer());const g=workflow(b,sha,lock.profile);const original=path.join(workflows,'original-'+name);if(fs.existsSync(original)){if(blobHash(fs.readFileSync(original))!==sha)throw Error('Existing original differs');}else fs.writeFileSync(original,b,{flag:'wx',mode:0o600});writeNew(p,g);}
  console.log('STAGED: verified weights and two pinned official UI workflows. No live model files changed.');return;
 }
 if(action==='receive'||action==='open'){
  const weights=safeDir(path.join(st,'weights'));const workflows=safeDir(path.join(st,'workflows'));
  for(const [name,,sha] of TEMPLATES){const original=fs.readFileSync(path.join(workflows,'original-'+name));const expected=JSON.stringify(workflow(original,sha,lock.profile),null,2)+'\n';if(fs.readFileSync(path.join(workflows,name),'utf8')!==expected)throw Error('Workflow modified: '+name);}
  // Preflight every existing destination before making any changes.
  for(const e of lock.files){await verify(path.join(weights,e.file),e);const d=path.join(modelRoot,e.file);if(fs.existsSync(path.dirname(d)))safeDir(path.dirname(d));if(fs.existsSync(d))await verify(d,e);else if(action==='open')throw Error('Model not received: '+e.file);}
  if(action==='receive'){const placed=[];for(const e of lock.files){const d=mkdirChild(modelRoot,path.dirname(e.file));placed.push({file:e.file,status:await place(path.join(weights,e.file),path.join(d,path.basename(e.file)),e)});}const receipt={schema:'proposethat.ideogram-receiving-receipt/v1',date:new Date().toISOString(),model_revision:lock.revision,profile:lock.profile,root,placed,workflow_dir:workflows,runtime_tested:false,independent_acceptance:false};writeNew(path.join(st,'receipt-'+crypto.randomUUID()+'.json'),receipt);console.log(JSON.stringify(receipt,null,2));}
  console.log('Open ComfyUI, refresh model list, import the staged workflows and use synthetic fixtures only. Actual image generation and offline isolation still require independent witness.');
  if(action==='open')run(os.platform()==='darwin'?'open':'xdg-open',[url]);return;
 }
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))main().catch(e=>{console.error('HOLD: '+e.message);process.exitCode=2;});
