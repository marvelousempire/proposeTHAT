import test from 'node:test';
import assert from 'node:assert/strict';
import {execFile} from 'node:child_process';
import {promisify} from 'node:util';
import {fileURLToPath} from 'node:url';
import {mkdtemp,cp,rm,readFile,readdir,writeFile,realpath} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {verifyScore} from '../runtime/score.mjs';
import {fixture} from './fixture.mjs';
import {digest} from '../runtime/bridge.mjs';
const run=promisify(execFile), entry=fileURLToPath(new URL('../runtime/score.mjs',import.meta.url));
test('all original nodes and 45 owner obligations are preserved; no acceptance invented',async()=>{
 const s=await verifyScore();assert.equal(s.original_nodes,12);assert.equal(s.original_obligations,37);assert.equal(s.obligations.length,45);assert.equal(s.five_star_delivery,'HOLD');assert.ok(s.obligations.every(r=>r.owner_acceptance==='HOLD'));
});
test('score invokes the real fixed read once and keeps an exact private receipt, no model',async t=>{
 const f=await fixture(t);const r=await run(process.execPath,[entry,'sample',f.configFile]);const out=JSON.parse(r.stdout);assert.equal(out.rows[0].value,'off');assert.equal(f.calls.length,1);assert.equal(f.posts(),0);
 const name=(await readdir(f.receipts)).find(p=>p.endsWith('.score.json'));assert.ok(name);
 const saved=JSON.parse(await readFile(join(f.receipts,name),'utf8'));assert.equal(saved.result_sha256,digest(JSON.stringify(out,null,2)+'\n'));assert.equal(saved.config_sha256,f.ctx.configSha);assert.equal(saved.language_model_used,false);assert.equal(saved.five_star_delivery,'HOLD');
});
test('score refuses arbitrary command and ungranted virtual action',async t=>{
 const f=await fixture(t);await assert.rejects(run(process.execPath,[entry,'shell',f.configFile]));await assert.rejects(run(process.execPath,[entry,'virtual',f.configFile,'on','request-test-001']));assert.equal(f.calls.length,0);assert.equal(f.posts(),0);
});
test('changed or missing expression refuses before dispatch',async t=>{
 const dest=await realpath(await mkdtemp(join(tmpdir(),'ha-score-')));t.after(()=>rm(dest,{recursive:true,force:true}));await cp(fileURLToPath(new URL('../../',import.meta.url)),dest,{recursive:true});
 await writeFile(join(dest,'assimilation/score/master.be.md'),'tampered');await assert.rejects(verifyScore(dest),/changed score source/);
});
