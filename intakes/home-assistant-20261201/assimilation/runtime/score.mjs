/** Source-bound entrance for the existing Home Assistant bridge. No grammar compiler or new authority. */
import {createHash,randomUUID} from 'node:crypto';
import {readFile,lstat,realpath} from 'node:fs/promises';
import {resolve,join,isAbsolute} from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
const ROOT=resolve(fileURLToPath(new URL('../../',import.meta.url)));
const MANIFEST='assimilation/score/manifest.json';
const PIN='073e51bb5725089319fc4c808a6df8d68c32dfa9';
const operations=['sample','watch','handoff','benchmark-fixture','virtual'];
const need=(c,m)=>{if(!c)throw Error(m);};
const gitBlob=bytes=>createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
const digest=bytes=>createHash('sha256').update(bytes).digest('hex');
async function member(root,path){
 need(typeof path==='string'&&path.length>0&&path.length<250&&!isAbsolute(path)&&!path.includes('\\')&&path.split('/').every(x=>x&&x!=='.'&&x!=='..'),'unsafe score member');
 let p=root;
 for(const segment of path.split('/')){p=join(p,segment);need(!(await lstat(p)).isSymbolicLink(),'linked score member: '+path);}
 const s=await lstat(p);need(s.isFile()&&s.size>0&&s.size<=8*1024*1024,'invalid score member: '+path);
 return readFile(p);
}
export async function verifyScore(root=ROOT){
 root=resolve(root);need(await realpath(root)===root,'linked score root');
 const raw=await member(root,MANIFEST);need(gitBlob(raw)===PIN,'score revision mismatch');
 const m=JSON.parse(raw);
 need(m.schema==='proposethat.home-assistant-expression-receiving/v1'&&m.order==='home-assistant'&&m.state==='HOLD'&&m.authority_granted===false&&m.original_nodes===12&&m.original_obligations===37&&m.expanded_obligations===45,'invalid order');
 need(JSON.stringify(m.fixed_operations)===JSON.stringify(operations),'operation inventory mismatch');
 for(const [path,sha] of Object.entries(m.files)){need(/^[a-f0-9]{40}$/.test(sha)&&gitBlob(await member(root,path))===sha,'changed score source: '+path);}
 const required=JSON.parse(await member(root,m.obligations)).obligations, original=JSON.parse(await member(root,'assimilation/contracts/owner-matrix.json')).rows;
 need(required.length===45&&original.length===37&&new Set(required.map(r=>r.id)).size===45&&original.every((r,i)=>r.id===required[i].id),'obligation coverage mismatch');
 const nodes=JSON.parse(await member(root,'oh-negative/node.json')).children;
 need(nodes.length===12&&nodes.every(n=>required.some(r=>r.original_node==='oh-negative/'+n.folder+'/node.json')),'original node coverage mismatch');
 for(const row of required){
   need(row.live_verified===false&&row.owner_ingestion_verified===false&&row.five_star_delivery==='HOLD','false owner acceptance');
   need(m.files[row.expression]&&m.files[row.matrix]&&JSON.parse(await member(root,row.matrix)).id===row.id,'missing individual expression or matrix');
   need(row.routes.every(r=>operations.includes(r)),'unrecognized operation');
 }
 return {schema:'proposethat.home-assistant-score-inspection/v1',order:m.order,score_git_blob:PIN,score_sha256:digest(raw),source_files:Object.keys(m.files).length,original_nodes:12,original_obligations:37,expanded_obligations:45,operations,obligations:required.map(r=>({id:r.id,owner:r.owner,source_state:r.source_state,routes:r.routes,owner_acceptance:'HOLD'})),grammar_verified:false,five_star_delivery:'HOLD'};
}
export async function performScore(argv=process.argv.slice(2)){
 const [command,...args]=argv;
 need(command==='inspect'&&args.length===0||operations.includes(command),'unknown score operation');
 const score=await verifyScore();
 if(command==='inspect'){console.log(JSON.stringify(score));return 0;}
 // The existing bridge validates all private settings, known operations and virtual grants.
 // The callback observes that same invocation and exact context without a second action.
 const bridge=await import('./bridge.mjs');
 const custody=await import('./custody.mjs');
 const id=randomUUID();
 return bridge.main([command,...args],{onResult:async(out,ctx,ok)=>{
   await custody.writeOnce(ctx.config.receipt_dir,id+'.score.json',{schema:'proposethat.home-assistant-score-invocation/v1',id,command,score_sha256:score.score_sha256,config_sha256:ctx.configSha,result_sha256:digest(Buffer.from(custody.json(out))),result_id:out.id??out.request_id??null,owner_returned:ok===true,language_model_used:false,owner_ingestion_verified:false,physical_behavior_verified:false,five_star_delivery:'HOLD'});
 }});
}
if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href){
 performScore().then(code=>{process.exitCode=code;}).catch(()=>{console.error('HOLD: score or owner operation refused; preserve retained receipts');process.exitCode=2;});
}
