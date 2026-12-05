/** Private settings and durable, non-overwriting receipts. */
import {createHash} from 'node:crypto';
import {open,lstat,realpath} from 'node:fs/promises';
import {constants} from 'node:fs';
import {isAbsolute,join,resolve} from 'node:path';
const ENTITY = /^[a-z_][a-z0-9_]{0,39}\.[a-z0-9_]{1,100}$/;
export const ID = /^[a-zA-Z0-9_-]{1,64}$/;
export const SHA = /^[a-f0-9]{64}$/;
export const VIRTUAL = 'input_boolean.proposethat_trial';
export const MAX = 131072, TIMEOUT = 4000;
export const digest = value => createHash('sha256').update(value).digest('hex');
export const json = v => JSON.stringify(v, null, 2)+'\n';
export const now = () => new Date().toISOString();
export const fail = code => {const e = new Error(code); e.code = code; throw e;};
export const plain = o => o && typeof o === 'object' && !Array.isArray(o);
export function fields(o, allowed, required=allowed){if(!plain(o)||Object.keys(o).some(k=>!allowed.includes(k))||required.some(k=>!Object.hasOwn(o,k)))fail('invalid-fields');}
export function origin(value){if(typeof value!=='string'||!/^http:\/\/127\.0\.0\.1:[1-9][0-9]{0,4}$/.test(value))fail('local-origin-required');const u=new URL(value);if(!u.port||Number(u.port)>65535||u.origin!==value)fail('local-origin-required');return value;}
export async function privateFile(path,limit=65536){
  if(typeof path!=='string'||!isAbsolute(path)||await realpath(path)!==resolve(path))fail('private-file-required');
  const f=await open(path,constants.O_RDONLY|constants.O_NOFOLLOW|constants.O_NONBLOCK);
  try{const s=await f.stat();if(!s.isFile()||(s.mode&0o077)!==0||s.uid!==process.getuid()||s.size>limit)fail('private-file-required');const b=Buffer.alloc(limit+1);let n=0;while(n<b.length){const r=await f.read(b,n,b.length-n,null);if(!r.bytesRead)break;n+=r.bytesRead;}if(n>limit)fail('file-too-large');return b.subarray(0,n);}finally{await f.close();}
}
export async function privateDir(path){if(typeof path!=='string'||!isAbsolute(path)||await realpath(path)!==resolve(path))fail('private-receipt-directory-required');const s=await lstat(path);if(!s.isDirectory()||(s.mode&0o077)!==0||s.uid!==process.getuid())fail('private-receipt-directory-required');return path;}
export async function writeOnce(dir,name,value){if(!/^[a-zA-Z0-9_.-]{1,160}$/.test(name)||name==='.'||name==='..')fail('invalid-receipt-name');await privateDir(dir);const path=join(dir,name);const f=await open(path,constants.O_WRONLY|constants.O_CREAT|constants.O_EXCL|constants.O_NOFOLLOW,0o600);try{await f.writeFile(json(value));await f.sync();}finally{await f.close();}const d=await open(dir,constants.O_RDONLY);try{await d.sync();}finally{await d.close();}return path;}
export function parse(bytes){try{return JSON.parse(bytes.toString('utf8'));}catch{fail('invalid-json');}}
export function validateConfig(o){
  fields(o,['schema','controller_id','ha_origin','token_file','receipt_dir','entities','owners','host_id','trial_grant_file'],['schema','controller_id','ha_origin','token_file','receipt_dir','entities']);
  if(o.schema!=='proposethat.home-assistant-bridge/v1'||typeof o.controller_id!=='string'||!ID.test(o.controller_id))fail('invalid-config');origin(o.ha_origin);
  if(!Array.isArray(o.entities)||!o.entities.length||o.entities.length>24)fail('invalid-entity-allowlist');const seen=new Set();
  for(const e of o.entities){fields(e,['id','kind','unit','values'],['id','kind']);if(typeof e.id!=='string'||!ENTITY.test(e.id)||seen.has(e.id))fail('invalid-entity-allowlist');seen.add(e.id);
    if(e.kind==='number'){if(typeof e.unit!=='string'||!e.unit||e.unit.length>24||/[\x00-\x1f]/.test(e.unit)||Object.hasOwn(e,'values'))fail('invalid-unit');}
    else if(e.kind==='enum'){if(Object.hasOwn(e,'unit')||!Array.isArray(e.values)||!e.values.length||e.values.length>16||new Set(e.values).size!==e.values.length||e.values.some(v=>typeof v!=='string'||! /^[a-z0-9_-]{1,32}$/.test(v)||['unknown','unavailable'].includes(v)))fail('invalid-enum');}
    else fail('invalid-entity-kind');
  }
  for(const k of ['token_file','receipt_dir','trial_grant_file'])if(Object.hasOwn(o,k)&&(typeof o[k]!=='string'||!isAbsolute(o[k])))fail('absolute-private-path-required');
  if(o.owners!==undefined){fields(o.owners,['sah','pineal','cluster'],[]);for(const v of Object.values(o.owners)){origin(v);if(v===o.ha_origin)fail('distinct-owner-origin-required');}if((o.owners.pineal||o.owners.sah)&&(typeof o.host_id!=='string'||!ID.test(o.host_id)))fail('pineal-host-identity-required');}
  if(o.host_id!==undefined&&(typeof o.host_id!=='string'||!ID.test(o.host_id)))fail('invalid-host-identity');
  return o;
}
export async function loadConfig(path){const raw=await privateFile(path);const config=validateConfig(parse(raw));await privateDir(config.receipt_dir);const token=(await privateFile(config.token_file,4096)).toString('utf8').trim();if(!/^[A-Za-z0-9._~+\/-]{8,4096}$/.test(token))fail('invalid-local-token');return {config,token,configSha:digest(raw)};}
