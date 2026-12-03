import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import { DatabaseSync } from 'node:sqlite';
const sha = b => createHash('sha256').update(b).digest('hex');
const donor = new URL('./node-storage.ts', import.meta.url);
assert.equal(sha(fs.readFileSync(donor)), '4180c0b98e9f72f03f8aad5e92a803fbf4050a3f6ee35806ed3cc3aa0fa93c04');
const { NodeSQLiteStorage } = await import(donor.href);
// Synthetic fixed cards only. This is a qualification fixture, not a storage service.
const cards = [
  {id:'alpha',source:'fixture-a',title:'Factory',body:'Citrine is the original material.'},
  {id:'beta',source:'fixture-b',title:'Clock',body:'Amber sets the clock.'},
  {id:'gamma',source:'fixture-a',title:'Motion',body:'Amber moves the object.'}
];
const root='/output';
fs.mkdirSync(`${root}/masters`);
const raw = c => Buffer.from(`# ${c.title}\n\n${c.body}\n`);
const master = cards.map(c=>({id:c.id,source:c.source,title:c.title,file:`${c.id}.md`,digest:sha(raw(c))}));
for (const c of cards) fs.writeFileSync(`${root}/masters/${c.id}.md`,raw(c),{flag:'wx',mode:0o400});
const changed = {...cards[0],body:'Topaz supersedes Citrine.'};
fs.writeFileSync(`${root}/alpha-v2.md`,raw(changed),{flag:'wx',mode:0o400});
const next=[{...master[0],file:'alpha-v2.md',digest:sha(raw(changed))},master[1],master[2]];
const sql='SELECT doc_id, -bm25(docs) AS score FROM docs WHERE docs MATCH ? ORDER BY bm25(docs) LIMIT ?';
const checks=[];
const pass=name=>checks.push(name);
function resolve(rows){
  return rows.map(c=>{
    const path=c.file==='alpha-v2.md'?`${root}/${c.file}`:`${root}/masters/${c.file}`;
    const bytes=fs.readFileSync(path);
    assert.equal(sha(bytes),c.digest,'HOLD: source digest differs');
    const prefix=`# ${c.title}\n\n`;
    assert.ok(bytes.toString().startsWith(prefix),'HOLD: malformed fixture card');
    return [c.id,c.source,c.title,bytes.toString().slice(prefix.length).trimEnd()];
  });
}
function build(name,rows){
  const data=resolve(rows); // Validate every card before opening a new index.
  const path=`${root}/${name}.sqlite`;
  assert.equal(fs.existsSync(path),false,'HOLD: existing index');
  const s=new NodeSQLiteStorage({location:path,synchronous:'full',journalMode:'delete'});
  try{
    s.transactionSync(()=>{
      s.sql.exec('CREATE VIRTUAL TABLE docs USING fts5(doc_id UNINDEXED, source UNINDEXED, title, body)');
      for(const row of data)s.sql.exec('INSERT INTO docs VALUES(?,?,?,?)',...row);
    });
  }finally{s.close();}
  return path;
}
function read(path,term,source=null){
  const db=new DatabaseSync(path,{readOnly:true});
  try{
    const query=source===null?sql:'SELECT doc_id, -bm25(docs) AS score FROM docs WHERE docs MATCH ? AND source = ? ORDER BY bm25(docs) LIMIT ?';
    const args=source===null?[`"${term}"`,10]:[`"${term}"`,source,10];
    return db.prepare(query).all(...args).map(r=>[r.doc_id,r.score]);
  }finally{db.close();}
}
const original=build('original',master);
const revised=build('revised',next);
const before=sha(fs.readFileSync(original));
assert.throws(()=>build('bad',[{...next[0],digest:'0'.repeat(64)},...next.slice(1)]),/HOLD/);
assert.equal(fs.existsSync(`${root}/bad.sqlite`),false); pass('bad-source-refused-before-write');
assert.throws(()=>build('missing',[{...next[0],file:'missing.md'},...next.slice(1)]),/ENOENT/);
assert.equal(fs.existsSync(`${root}/missing.sqlite`),false); pass('missing-source-held');
assert.deepEqual(read(original,'topaz'),[]);
assert.deepEqual(read(revised,'topaz').map(r=>r[0]),['alpha']); pass('new-edition-visible');
assert.deepEqual(read(revised,'amber','fixture-b').map(r=>r[0]),['beta']); pass('source-filter');
assert.deepEqual(read(revised,'unmatched'),[]); pass('explicit-empty-result');
assert.equal(sha(fs.readFileSync(original)),before); pass('old-edition-retained');
const rebuilt=build('rebuilt',next);
const queries=[['topaz',null],['amber',null],['amber','fixture-b'],['citrine',null],['unmatched',null]];
const expected=queries.map(([query,source])=>({query,source,rows:read(revised,query,source)}));
for(const q of expected)assert.deepEqual(read(rebuilt,q.query,q.source),q.rows);
pass('rebuild-from-original-card-references');
for(const c of master)assert.equal(sha(fs.readFileSync(`${root}/masters/${c.file}`)),c.digest);
assert.equal(sha(fs.readFileSync(`${root}/alpha-v2.md`)),next[0].digest);
pass('protected-source-bytes-unchanged');
const receipt={scope:'synthetic lexical index only',node:process.version,checks,queries:expected,source_digests:master.map(c=>c.digest),revision2_digest:next[0].digest,original_index_sha256:before,revised_index_sha256:sha(fs.readFileSync(revised)),rebuilt_index_sha256:sha(fs.readFileSync(rebuilt)),execution_authorized:false};
fs.writeFileSync(`${root}/index-receipt.json`,JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(receipt));
