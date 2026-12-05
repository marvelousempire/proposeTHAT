/** Source-bound owner evidence reads and SAH observation envelope. No owner ingestion claim. */
import {randomUUID} from 'node:crypto';
import {readFile} from 'node:fs/promises';
import {digest,json,now,fail,plain,SHA,writeOnce} from './custody.mjs';
import {failure,request,diagnose,readEntity,time} from './observation.mjs';
const SOURCE_FILES=['bridge.mjs','custody.mjs','observation.mjs','owners.mjs','watch.mjs','virtual.mjs'];
const SOURCE_DIGEST=digest(JSON.stringify(await Promise.all(SOURCE_FILES.map(async name=>[name,digest(await readFile(new URL(name,import.meta.url)))]))));
export async function readOwners(ctx){
 const spec={sah:'/api/live',pineal:'/v1/machine-pulse',cluster:'/healthz'};
 const results=await Promise.all(Object.entries(spec).map(async ([id,path])=>{
  const base=ctx.config.owners?.[id];if(!base)return {owner:id,state:'not-configured'};
  const start=performance.now();try{
   const r=await request(base,path);let extra={};const p=r.body;if(!plain(p))fail('owner-contract-invalid');
   if(id==='sah'){
    if(p.schema!=='systems-activity-health.live-fleet/v1'||! /^[a-f0-9]{40}$/.test(p.source?.revision||'')||p.nodes?.[ctx.config.host_id.toLowerCase()]?.id!==ctx.config.host_id.toLowerCase())fail('owner-contract-invalid');
    const observed=time(p.observed_at),expires=Date.parse(p.expires_at);if(!Number.isFinite(expires)||expires<=Date.now()||expires<=observed||expires-observed>60000)fail('owner-stale');
    extra={observed_at_ms:observed,expires_at_ms:expires,source_revision:p.source.revision,snapshot_sha256:r.response_sha256};
   }
   if(id==='pineal'){
    if(p.schema!=='pineal.machine-pulse/v1'||p.machine!==ctx.config.host_id||p.source?.owner!=='SAH'||! /^[a-f0-9]{40}$/.test(p.source?.revision||'')||!SHA.test(p.source_snapshot_sha256||'')||!Number.isSafeInteger(p.observed_at_ms)||!Number.isSafeInteger(p.expires_at_ms)||p.observed_at_ms>Date.now()||p.expires_at_ms<=Date.now()||p.expires_at_ms<=p.observed_at_ms||p.expires_at_ms-p.observed_at_ms>60000||p.dispatch_authorized!==false||p.ane_hardware_use_verified!==false)fail('owner-stale');
    extra={observed_at_ms:p.observed_at_ms,expires_at_ms:p.expires_at_ms,source_revision:p.source.revision,snapshot_sha256:p.source_snapshot_sha256,dispatch_authorized:false};
   }
   return {owner:id,state:'response-observed',elapsed_ms:r.elapsed_ms,response_sha256:r.response_sha256,observed_at:now(),...extra};
  }catch(e){return {owner:id,state:'unverified',error:failure(e),elapsed_ms:Math.round((performance.now()-start)*1000)/1000};}
 }));
 const sah=results.find(r=>r.owner==='sah'),pineal=results.find(r=>r.owner==='pineal');if(pineal.state==='response-observed')pineal.sah_snapshot_match=sah.state==='response-observed'&&sah.snapshot_sha256===pineal.snapshot_sha256&&sah.source_revision===pineal.source_revision?'matched':'not-proven';
 return results;
}
export function observation(row,controller,receiptId,revision=null,mode='read',index=0){const evidence=Buffer.from(json(row));const state=row.state==='observed'?'present':row.state==='unavailable'?'degraded':'unknown';return {schema:'systems-activity-health.observation/v1',id:receiptId+':'+digest(row.entity+':'+index).slice(0,16),target:{id:controller+':'+row.entity,kind:'other',owner:'Home Assistant'},check:{id:mode==='event'?'home-assistant.event-subscribe':'home-assistant.state-read',purpose:'Observe registered entity state; no action or physical proof',effect:mode==='event'?'passive':'bounded-read'},source:{owner:'ProposeTHAT',reference:'runtime/bridge.mjs#closure-sha256:'+SOURCE_DIGEST,...(revision?{commit:revision}:{}),collector_version:'0.1.0'},observed_at:row.observed_at,ttl_seconds:30,elapsed_ms:row.elapsed_ms??0,state,proof_tier:row.state==='unobserved'?'source-only':'connected',privacy:'private',method:mode==='event'?'Authenticated allowlisted Home Assistant state_changed event; exact evidence sidecar':'Authenticated allowlisted Home Assistant state read; exact evidence sidecar',evidence_digest:'sha256:'+digest(evidence),interpretation:'State read only; not independently witnessed physical behavior.',...(row.error?{error_code:row.error,next_safe_step:diagnose(row).next}:{}),...(typeof row.value==='number'?{measurement:{value:row.value,unit:row.unit,sample_count:1}}:{})};}
export async function writeObservations(ctx,rows,id,mode='read'){
 const observations=[];for(const [i,row] of rows.entries()){const env=observation(row,ctx.config.controller_id,id,null,mode,i);const stem=env.id.replace(':','-');await writeOnce(ctx.config.receipt_dir,stem+'.evidence.json',row);await writeOnce(ctx.config.receipt_dir,stem+'.sah.json',env);observations.push({envelope:env,file:stem+'.evidence.json'});}return observations;
}
export async function handoff(ctx){
 const id=randomUUID();const result={schema:'proposethat.home-assistant-owner-handoff/v1',id,adapter:{schema:'systems-activity-health.adapter/v1',adapter_id:'home-assistant-'+ctx.config.controller_id,owner:'ProposeTHAT',target_kind:'endpoint',mode:'read-only-metadata',allowlist:ctx.config.entities.map(e=>ctx.config.ha_origin+'/api/states/'+e.id),timeout_seconds:4,maximum_response_bytes:131072,minimum_interval_seconds:15,privacy:'secret-local-only',proof_cap:'connected'},config_sha256:ctx.configSha,collector_sha256:SOURCE_DIGEST,state:'candidate-owner-registration-required'};await writeOnce(ctx.config.receipt_dir,id+'.handoff.json',result);return result;
}
export async function sample(ctx){
 const id=randomUUID(),rows=[];const ownerPromise=readOwners(ctx);for(let i=0;i<ctx.config.entities.length;i+=4)rows.push(...await Promise.all(ctx.config.entities.slice(i,i+4).map(e=>readEntity(ctx,e))));const owners=await ownerPromise;
 const observations=await writeObservations(ctx,rows,id);
 const result={schema:'proposethat.home-assistant-sample/v1',id,controller:ctx.config.controller_id,observed_at:now(),config_sha256:ctx.configSha,collector_sha256:SOURCE_DIGEST,rows,owners,diagnoses:rows.map(r=>({entity:r.entity,...diagnose(r)})),observations,owner_ingestion_verified:false,physical_behavior_verified:false};await writeOnce(ctx.config.receipt_dir,id+'.sample.json',result);return result;
}
