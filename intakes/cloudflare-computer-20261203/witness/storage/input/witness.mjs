import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { DatabaseSync } from 'node:sqlite';
import { performance } from 'node:perf_hooks';

// A synthetic donor experiment, never a production workspace or identity owner.
const sha = value => createHash('sha256').update(value).digest('hex');
const donor = new URL('./node-storage.ts', import.meta.url);
const expected = '4180c0b98e9f72f03f8aad5e92a803fbf4050a3f6ee35806ed3cc3aa0fa93c04';
assert.equal(sha(fs.readFileSync(donor)), expected, 'exact donor source required');
const { NodeSQLiteStorage } = await import(donor.href);
const db = '/output/workspace.sqlite';
const master = 'synthetic immutable source v1';
const digest = sha(master);
const request = 'witness-001';
const select = 'SELECT digest, content FROM pads WHERE id = ?';
const check = [];
const pass = name => check.push(name);
const phase = process.argv[2];
function open() { return new NodeSQLiteStorage({location:db, synchronous:'full'}); }
function get(store, id) { return store.sql.exec(select,id).toArray()[0]; }
function readback(store, proposedDigest) {
  const row = get(store, request);
  if (!row || row.digest !== proposedDigest) throw Error('HOLD: missing or mismatched retained request');
  return row.content;
}
if (phase === 'write') {
  assert.equal(fs.existsSync(db),false,'fresh experiment only');
  const store = open();
  try {
    store.sql.exec('CREATE TABLE pads (id TEXT PRIMARY KEY, digest TEXT NOT NULL, content TEXT NOT NULL)');
    store.transactionSync(()=>store.sql.exec('INSERT INTO pads VALUES (?,?,?)',request,digest,master));
    assert.equal(readback(store,digest),master); pass('bound-write-read');
    assert.throws(()=>store.transactionSync(()=>{store.sql.exec('UPDATE pads SET content=? WHERE id=?','bad',request);throw Error('rollback');}),/rollback/);
    assert.equal(readback(store,digest),master); pass('outer-rollback');
    store.transactionSync(()=>{
      store.sql.exec('INSERT INTO pads VALUES (?,?,?)','working-copy',digest,master);
      assert.throws(()=>store.transactionSync(()=>{store.sql.exec('UPDATE pads SET content=? WHERE id=?','bad',request);throw Error('nested');}),/nested/);
      store.sql.exec('UPDATE pads SET content=? WHERE id=?','draft','working-copy');
    });
    assert.equal(readback(store,digest),master);
    assert.equal(get(store,'working-copy').content,'draft'); pass('nested-savepoint-and-master-preserved');
    const cp=store.checkpoint(); assert.ok(cp.sizeBytes>0); pass('checkpoint');
    console.log(JSON.stringify({phase,checks:check,checkpoint:cp,master_sha256:digest}));
  } finally { store.close(); }
} else if (phase === 'reopen') {
  assert.ok(fs.existsSync(db),'retained database required');
  const before=sha(fs.readFileSync(db));
  const store=open();
  try {
    assert.equal(readback(store,digest),master); pass('fresh-process-reopen');
    assert.equal(readback(store,digest),master); pass('same-request-readback');
    assert.throws(()=>readback(store,sha('different')),/HOLD/); pass('changed-request-refusal');
    assert.equal(store.sql.exec('SELECT count(*) AS n FROM pads').toArray()[0].n,2); pass('no-duplicate-effect');
    const direct=new DatabaseSync(db,{readOnly:true});
    let donorMs,directMs;
    const count=10000;
    try {
      const statement=direct.prepare(select);
      const observed=statement.get(request);
      assert.equal(observed.content,master); assert.equal(observed.digest,digest); pass('independent-sqlite-readback');
      const start=performance.now(); for(let i=0;i<count;i++) assert.equal(get(store,request).content,master); donorMs=performance.now()-start;
      const other=performance.now(); for(let i=0;i<count;i++) assert.equal(statement.get(request).content,master); directMs=performance.now()-other;
      pass('same-query-measurement');
    } finally { direct.close(); }
    store.close();
    assert.equal(sha(fs.readFileSync(db)),before); pass('readback-does-not-change-database');
    console.log(JSON.stringify({phase,checks:check,query_count:count,donor_ms:donorMs,direct_ms:directMs,db_sha256:before,node:process.version}));
  } catch(e) { try { store.close(); } catch {} throw e; }
} else { throw Error('Use write or reopen; no other operation is admitted'); }
