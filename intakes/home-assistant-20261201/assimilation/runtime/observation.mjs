/** HA transport, normalization and bounded diagnostic handoff; not DiagnoseTHAT itself. */
import {digest,now,fail,plain,parse,MAX,TIMEOUT} from './custody.mjs';
export function failure(err){const known=['auth-refused','not-found','http-refused','invalid-json','response-too-large','wrong-entity','invalid-state','invalid-time','unsafe-state','unit-mismatch','owner-contract-invalid','owner-stale','timeout','connection-unavailable','websocket-refused','event-gap','invalid-event'];return known.includes(err?.code)?err.code:err?.name==='TimeoutError'||err?.name==='AbortError'?'timeout':'connection-unavailable';}
export async function request(base,path,{token,body}={}){
  const start=performance.now();let response;
  try{response=await fetch(base+path,{method:body===undefined?'GET':'POST',headers:{Accept:'application/json',...(token?{Authorization:'Bearer '+token}:{}),...(body===undefined?{}:{'Content-Type':'application/json'})},body:body===undefined?undefined:JSON.stringify(body),redirect:'error',signal:AbortSignal.timeout(TIMEOUT)});}catch(e){fail(failure(e));}
  if(!response.ok){await response.body?.cancel();fail([401,403].includes(response.status)?'auth-refused':response.status===404?'not-found':'http-refused');}
  const reader=response.body.getReader();let total=0,parts=[];
  try{for(;;){const r=await reader.read();if(r.done)break;total+=r.value.byteLength;if(total>MAX){await reader.cancel();fail('response-too-large');}parts.push(Buffer.from(r.value));}}finally{reader.releaseLock();}
  const bytes=Buffer.concat(parts);return {body:parse(bytes),elapsed_ms:Math.round((performance.now()-start)*1000)/1000,response_sha256:digest(bytes)};
}
export function time(s){
 const m=typeof s==='string'&&/^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d):(\d\d)(?:\.(\d{1,6}))?(Z|[+-]\d\d:\d\d)$/.exec(s);if(!m)fail('invalid-time');
 const [y,mo,d,h,mi,se]=m.slice(1,7).map(Number);const day=new Date(Date.UTC(y,mo-1,d));if(y<1970||day.getUTCFullYear()!==y||day.getUTCMonth()!==mo-1||day.getUTCDate()!==d||h>23||mi>59||se>59)fail('invalid-time');
 if(m[8]!=='Z'){const oh=Number(m[8].slice(1,3)),om=Number(m[8].slice(4));if(oh>14||om>59||(oh===14&&om!==0))fail('invalid-time');}
 const t=Date.parse(s);if(!Number.isFinite(t)||t>Date.now()+5000)fail('invalid-time');return t;
}
export function normalize(e,raw){if(!plain(raw)||raw.entity_id!==e.id)fail('wrong-entity');if(typeof raw.state!=='string')fail('invalid-state');const updated=time(raw.last_updated),changed=time(raw.last_changed);if(changed>updated)fail('invalid-time');const base={entity:e.id,last_updated:new Date(updated).toISOString(),last_changed:new Date(changed).toISOString()};
  if(['unknown','unavailable'].includes(raw.state))return {...base,state:raw.state,value:null,unit:e.unit??null};
  if(e.kind==='number'){if(raw.attributes?.unit_of_measurement!==e.unit)fail('unit-mismatch');if(!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(raw.state)||!Number.isFinite(Number(raw.state)))fail('unsafe-state');return {...base,state:'observed',value:Number(raw.state),unit:e.unit};}
  if(!e.values.includes(raw.state))fail('unsafe-state');return {...base,state:'observed',value:raw.state,unit:null};
}
function rowError(entity,code,elapsed_ms){return {entity,state:'unobserved',value:null,unit:null,error:code,elapsed_ms,observed_at:now()};}
export function diagnose(row){const check={'auth-refused':'Review the dedicated Home Assistant read credential with its owner.','not-found':'Review the exact entity registration; do not discover or add devices automatically.','connection-unavailable':'Ask NetworkTHAT to verify the approved controller route; no network scan performed.','timeout':'Check route and controller responsiveness; neither cause is established.','unit-mismatch':'Check the registered measurement unit and sensor contract.','unsafe-state':'Review the entity allowlist and sanitized value contract.','event-gap':'Refresh with an independent state read; no continuity claim.'};if(row.state==='observed')return {state:'no-anomaly-in-this-read',root_cause:null,next:'Continue owner-authorized observation.'};if(['unavailable','unknown'].includes(row.state))return {state:'device-state-uncertain',root_cause:null,next:'Ask MonitorTHAT and DiagnoseTHAT to correlate owner and NetworkTHAT evidence.'};return {state:'needs-investigation',root_cause:null,next:check[row.error]||'Inspect the exact source and bounded response; preserve the previous evidence.'};}
export async function readEntity(ctx,e){const start=performance.now();try{const r=await request(ctx.config.ha_origin,'/api/states/'+e.id,{token:ctx.token});return {...normalize(e,r.body),observed_at:now(),elapsed_ms:r.elapsed_ms,response_sha256:r.response_sha256};}catch(err){return rowError(e.id,failure(err),Math.round((performance.now()-start)*1000)/1000);}}
