#!/usr/bin/env node
/** Existing owner compatibility entry. No new daemon, permission or scheduler. */
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';
import {fail,loadConfig} from './custody.mjs';
import {readEntity} from './observation.mjs';
import {sample,handoff} from './owners.mjs';
import {watch} from './watch.mjs';
import {virtualTrial} from './virtual.mjs';
export {validateConfig,origin,digest,loadConfig} from './custody.mjs';
export {normalize,readEntity,diagnose} from './observation.mjs';
export {readOwners,sample,observation,handoff} from './owners.mjs';
export {watch} from './watch.mjs';
export {virtualTrial} from './virtual.mjs';
export async function main(argv=process.argv.slice(2), {onResult = async () => {}} = {}){const [cmd,path,...args]=argv;if(!['sample','watch','virtual','benchmark-fixture','handoff'].includes(cmd)||!path)fail('usage: bridge.mjs sample|watch|virtual|benchmark-fixture|handoff /absolute/private/config.json');const ctx=await loadConfig(path);let out,ok;
  if(cmd==='sample'&&!args.length){out=await sample(ctx);ok=out.rows.every(r=>r.state==='observed')&&out.owners.every(r=>r.state!=='unverified');}
  else if(cmd==='handoff'&&!args.length){out=await handoff(ctx);ok=true;}
  else if(cmd==='watch'&&args.length===2){out=await watch(ctx,{seconds:Number(args[0]),limit:Number(args[1])});ok=out.state==='bounded-window-ended'&&out.subscription_acknowledged;}
  else if(cmd==='virtual'&&args.length===2){out=await virtualTrial(ctx,args[0],args[1]);ok=out.state==='virtual-state-verified';}
  else if(cmd==='benchmark-fixture'&&!args.length&&ctx.config.entities.length===1){const row=await readEntity(ctx,ctx.config.entities[0]);ok=row.state==='observed';out={ok,metrics:{home_assistant_read_ms:row.elapsed_ms,exact_state_read:ok?1:0},scope:'single-state-read',failure:row.error??null};}
  else fail('invalid-command-arguments');await onResult(out,ctx,ok);console.log(JSON.stringify(out));return ok?0:2;
}
if(process.argv[1]&&import.meta.url===pathToFileURL(resolve(process.argv[1])).href){main().then(code=>{process.exitCode=code;}).catch(err=>{console.error('HOLD: '+(typeof err.code==='string'&&/^[a-z0-9-]+$/.test(err.code)?err.code:'configuration-or-receipt-unavailable'));process.exitCode=2;});}
