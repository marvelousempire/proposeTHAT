/** Fixed virtual-only trial; no general service calls or independent Approval Engine. */
import {unlink} from 'node:fs/promises';
import {join} from 'node:path';
import {ID,SHA,VIRTUAL,fail,fields,parse,privateFile,now,writeOnce} from './custody.mjs';
import {request,readEntity,failure} from './observation.mjs';
export async function virtualTrial(ctx,action,requestId){
  // No arbitrary service or physical device. An explicitly scoped local trial grant is mandatory.
  if(!['on','off'].includes(action)||typeof requestId!=='string'||!ID.test(requestId)||requestId.length<8||!ctx.config.trial_grant_file)fail('virtual-trial-not-admitted');const g=parse(await privateFile(ctx.config.trial_grant_file));
  fields(g,['schema','request_id','config_sha256','controller_id','entity','desired','expires_at','isolated','components']);
  if(g.schema!=='proposethat.home-assistant-virtual-grant/v1'||g.request_id!==requestId||g.config_sha256!==ctx.configSha||g.controller_id!==ctx.config.controller_id||g.entity!==VIRTUAL||g.desired!==action||g.isolated!==true||!SHA.test(g.config_sha256)||typeof g.expires_at!=='string'||!/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{3})?Z$/.test(g.expires_at)||!Number.isFinite(Date.parse(g.expires_at))||Date.parse(g.expires_at)<=Date.now()||Date.parse(g.expires_at)>Date.now()+600000)fail('virtual-trial-not-admitted');
  const e=ctx.config.entities.find(x=>x.id===VIRTUAL&&x.kind==='enum'&&x.values.includes('on')&&x.values.includes('off'));if(!e||ctx.config.entities.length!==1)fail('virtual-trial-not-admitted');
  if(!Array.isArray(g.components)||g.components.length>64||g.components.some(x=>typeof x!=='string'||! /^[a-z_]+$/.test(x))||new Set(g.components).size!==g.components.length||!g.components.includes('input_boolean')||g.components.some(x=>!['homeassistant','http','api','frontend','input_boolean','websocket_api','auth','config','network','system_health','device_automation','lovelace','persistent_notification','onboarding','person','zone','logger','hardware','repairs','diagnostics','application_credentials','file_upload','image','search','tag','backup','trace','blueprint','translation','media_source'].includes(x)))fail('virtual-components-not-admitted');
  const hold=ctx.config.controller_id+'.virtual-active.json';
  await writeOnce(ctx.config.receipt_dir,hold,{request_id:requestId,state:'preflight',desired:action});let claimed=false,release=false;
  try{
  const {body:profile}=await request(ctx.config.ha_origin,'/api/config',{token:ctx.token});if(profile?.location_name!=='ProposeTHAT Isolated Trial'||!Array.isArray(profile.components)||JSON.stringify([...profile.components].sort())!==JSON.stringify([...g.components].sort()))fail('virtual-controller-not-admitted');
  const {body:entities}=await request(ctx.config.ha_origin,'/api/states',{token:ctx.token});if(!Array.isArray(entities)||entities.length!==1||entities[0]?.entity_id!==VIRTUAL)fail('virtual-controller-not-admitted');const before=await readEntity(ctx,e);if(before.state!=='observed'||before.value===action)fail('virtual-transition-required');
  if(Date.parse(g.expires_at)<=Date.now())fail('virtual-trial-not-admitted');const started=now();await writeOnce(ctx.config.receipt_dir,requestId+'.claim.json',{request_id:requestId,config_sha256:ctx.configSha,desired:action,started_at:started,state:'admitted',scope:'isolated-virtual-only',before});
  claimed=true;let result;try{await request(ctx.config.ha_origin,'/api/services/input_boolean/turn_'+action,{token:ctx.token,body:{entity_id:VIRTUAL}});const after=await readEntity(ctx,e);const verified=after.state==='observed'&&after.value===action&&Date.parse(after.last_changed)>Date.parse(before.last_changed)&&Date.parse(after.last_changed)>=Date.parse(started)-1000;result={state:verified?'virtual-state-verified':'held-uncertain',after};}catch(err){result={state:'held-uncertain',error:failure(err)};}
  const out={schema:'proposethat.home-assistant-virtual-result/v1',request_id:requestId,scope:'isolated-virtual-only',config_sha256:ctx.configSha,before,desired:action,...result,physical_behavior_verified:false,approval_engine_received:false};await writeOnce(ctx.config.receipt_dir,requestId+'.result.json',out);release=out.state==='virtual-state-verified';return out;
  }finally{if(!claimed||release){await unlink(join(ctx.config.receipt_dir,hold));}}
}
