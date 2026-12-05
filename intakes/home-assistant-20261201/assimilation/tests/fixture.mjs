import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {createHash} from 'node:crypto';
import {mkdtemp,mkdir,readFile,writeFile,readdir,rm,realpath} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {loadConfig} from '../runtime/bridge.mjs';
export const V='input_boolean.proposethat_trial', TOKEN='fixture-only-token-not-a-real-secret';
export const components=['homeassistant','http','api','input_boolean','websocket_api'];
export const e={id:V,kind:'enum',values:['on','off']};
export const current=(v='off',id=V,attrs={})=>{const at=new Date(Date.now()-2000).toISOString();return {entity_id:id,state:v,last_updated:at,last_changed:at,attributes:attrs};};
export function send(res,status,data){res.writeHead(status,{'Content-Type':'application/json'});res.end(JSON.stringify(data));}
function wsFrame(socket,message){const b=Buffer.from(JSON.stringify(message));let h;if(b.length<126)h=Buffer.from([0x81,b.length]);else{h=Buffer.alloc(4);h[0]=0x81;h[1]=126;h.writeUInt16BE(b.length,2);}socket.write(Buffer.concat([h,b]));}
export async function http(t,handler){const sockets=new Set();const s=createServer(handler);s.on('connection',socket=>{sockets.add(socket);socket.on('close',()=>sockets.delete(socket));});await new Promise((r,j)=>{s.once('error',j);s.listen(0,'127.0.0.1',r);});t.after(async()=>{for(const x of sockets)x.destroy();await new Promise(r=>s.close(r));});return s;}
export const addr=s=>'http://127.0.0.1:'+s.address().port;
export async function fixture(t,opts={}){
 const root=await realpath(await mkdtemp(join(tmpdir(),'ha-bridge-')));t.after(()=>rm(root,{recursive:true,force:true}));const receipts=join(root,'receipts');await mkdir(receipts,{mode:0o700});const token=join(root,'token');await writeFile(token,TOKEN,{mode:0o600});const configFile=join(root,'config.json'),grant=join(root,'grant.json');let state=current(),calls=[],posts=0;const server=await http(t,async(req,res)=>{
  calls.push({method:req.method,path:req.url,auth:req.headers.authorization});if(req.headers.authorization!=='Bearer '+TOKEN||opts.badAuth)return send(res,401,{message:'PRIVATE_TOKEN_ERROR'});
  if(req.url==='/api/config')return send(res,200,{location_name:opts.name||'ProposeTHAT Isolated Trial',components:opts.components||components});
  if(req.url==='/api/states')return send(res,200,opts.extraEntity?[state,current('on','light.real')]:[state]);
  if(req.method==='POST'){posts++;if(opts.claimCheck)assert.ok((await readdir(receipts)).some(p=>p.endsWith('.claim.json')));let b='';for await(const c of req)b+=c;assert.deepEqual(JSON.parse(b),{entity_id:V});if(opts.postFail)return send(res,500,{message:'secret-error'});if(!opts.noChange){const v=req.url.endsWith('/turn_on')?'on':'off';const at=new Date().toISOString();state={...current(v),last_changed:at,last_updated:at};}return send(res,200,[]);}
  if(opts.redirect){res.writeHead(302,{Location:opts.redirect});return res.end();}if(opts.missing)return send(res,404,{});if(opts.big){res.writeHead(200);return res.end('a'.repeat(140000));}if(opts.invalid){res.writeHead(200);return res.end('{');}
  if(req.url==='/api/states/'+V)return send(res,200,opts.response||state);return send(res,404,{});
 });
 server.on('upgrade',(req,socket)=>{
  if(req.url!=='/api/websocket')return socket.destroy();const accept=createHash('sha1').update(req.headers['sec-websocket-key']+'258EAFA5-E914-47DA-95CA-C5AB0DC85B11').digest('base64');socket.write('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: '+accept+'\r\n\r\n');wsFrame(socket,{type:'auth_required'});let buf=Buffer.alloc(0);
  socket.on('data',b=>{buf=Buffer.concat([buf,b]);while(buf.length>=2){const op=buf[0]&15;let n=buf[1]&127,off=2;if(n===126){if(buf.length<4)return;n=buf.readUInt16BE(2);off=4;}if(n===127){socket.destroy();return;}if(!(buf[1]&128)||buf.length<off+4+n)return;const mask=buf.subarray(off,off+4),body=Buffer.from(buf.subarray(off+4,off+4+n));buf=buf.subarray(off+4+n);for(let i=0;i<body.length;i++)body[i]^=mask[i%4];if(op===8){socket.end();return;}if(op!==1)continue;const m=JSON.parse(body.toString());if(m.type==='auth'){if(m.access_token!==TOKEN||opts.badWSAuth){wsFrame(socket,{type:'auth_invalid'});return;}wsFrame(socket,{type:'auth_ok'});}else if(m.type==='subscribe_events'){assert.equal(m.event_type,'state_changed');wsFrame(socket,{id:m.id,type:'result',success:true,result:null});if(opts.disconnect){socket.destroy();return;}if(opts.noEvents)return;const event=(id,v)=>({id:1,type:'event',event:{event_type:'state_changed',time_fired:new Date().toISOString(),data:{entity_id:id,new_state:current(v,id,{secret:'DO_NOT_SAVE'})}}});wsFrame(socket,event('sensor.private','private_payload'));wsFrame(socket,event(V,'on'));}}});
 });
 const config={schema:'proposethat.home-assistant-bridge/v1',controller_id:'trial',ha_origin:addr(server),token_file:token,receipt_dir:receipts,entities:[e],trial_grant_file:grant,...opts.config};await writeFile(configFile,JSON.stringify(config),{mode:0o600});const ctx=await loadConfig(configFile);
 async function permit(id='request-test-001',desired='on',extra={}){await writeFile(grant,JSON.stringify({schema:'proposethat.home-assistant-virtual-grant/v1',request_id:id,config_sha256:ctx.configSha,controller_id:'trial',entity:V,desired,expires_at:new Date(Date.now()+60000).toISOString(),isolated:true,components,...extra}),{mode:0o600});}
 return {root,receipts,token,configFile,grant,ctx,calls,posts:()=>posts,permit,state:()=>state,server};
}
