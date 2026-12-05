/** Disposable local fixture only. It cannot accept a real Home Assistant target or credentials. */
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {sample} from '../runtime/bridge.mjs';
import {fixture,http,send,addr} from './fixture.mjs';
import {digest} from '../runtime/bridge.mjs';
const cleanup=[];const t={after:fn=>cleanup.push(fn)};let busy=false;
let clock,snapshot;function refresh(){clock=Date.now();snapshot={schema:'systems-activity-health.live-fleet/v1',observed_at:new Date(clock-1000).toISOString(),expires_at:new Date(clock+29000).toISOString(),source:{revision:'a'.repeat(40)},nodes:{fivemac:{id:'fivemac'}}};}refresh();
const own=await http(t,(req,res)=>{if(req.url==='/api/live')return send(res,200,snapshot);if(req.url==='/v1/machine-pulse')return send(res,200,{schema:'pineal.machine-pulse/v1',machine:'FiveMac',observed_at_ms:clock-1000,expires_at_ms:clock+29000,source:{owner:'SAH',revision:'a'.repeat(40)},source_snapshot_sha256:digest(JSON.stringify(snapshot)),dispatch_authorized:false,ane_hardware_use_verified:false});send(res,200,{ok:true});});
const f=await fixture(t,{config:{host_id:'FiveMac',owners:{sah:addr(own),pineal:addr(own),cluster:addr(own)}}});
const staticFiles={'/':['index.html','text/html; charset=utf-8'],'/style.css':['style.css','text/css; charset=utf-8'],'/panel.mjs':['panel.mjs','text/javascript; charset=utf-8']};
const s=await http(t,async(req,res)=>{res.setHeader('Cache-Control','no-store');res.setHeader('Content-Security-Policy',"default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; frame-ancestors 'none'");res.setHeader('X-Content-Type-Options','nosniff');if(req.headers.host!=='127.0.0.1:'+s.address().port)return send(res,403,{error:'local only'});if(req.method==='GET'&&staticFiles[req.url]){const [file,mime]=staticFiles[req.url];res.writeHead(200,{'Content-Type':mime});res.end(await readFile(new URL('../preview/'+file,import.meta.url)));return;}if(req.method==='POST'&&req.url==='/trial-sample'&&req.headers.origin===addr(s)&&!busy){busy=true;try{let count=0;for await(const chunk of req){count+=chunk.length;if(count>16){res.destroy();return;}}refresh();send(res,200,await sample(f.ctx));}catch{send(res,503,{error:'fixture unavailable'});}finally{busy=false;}return;}send(res,404,{error:'not admitted'});});
console.log(JSON.stringify({url:addr(s),receipt_dir:f.receipts,mode:'synthetic-local-fixture-only'}));
let closing=false;async function stop(){if(closing)return;closing=true;for(const fn of cleanup.reverse())try{await fn();}catch{}process.exit(0);}
process.on('SIGTERM',stop);process.on('SIGINT',stop);
