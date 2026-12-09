import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,statSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {performance} from 'node:perf_hooks';
import os from 'node:os';
const hash=x=>createHash('sha256').update(x).digest('hex');
const pinned=readFileSync(new URL('./owner/tools/resolver-matrix/construction.mjs',import.meta.url));
assert.equal(hash(pinned),'c1975f2b539860008a635e69f904d31f136cb66462955256dc08afef34d981f3');
const {calculateConstruction:calc}=await import('data:text/javascript;base64,'+pinned.toString('base64'));
const lot=(id,amount,origin='synthetic source',unit='baseballs')=>({kind:'literal',id,amount,unit,origin});
const sum=(...parts)=>({kind:'sum',parts});
const move=(from,to,part)=>({kind:'transfer',from,to,part});
const workloads={literal:lot('ten',10),contributors:sum(lot('a',2,'Contributor A'),lot('b',1,'Contributor B')),nested:sum(sum(move('Source A','Recipient',lot('a',4)),lot('b',3)),sum(lot('c',2),lot('d',1))),boundary:sum(...Array.from({length:255},(_,i)=>lot('lot-'+i,1))),duplicate:sum(lot('same',2),move('A','B',lot('same',2))),mixed:sum(lot('a',2),lot('b',1,'Source B','bats')),overflow:sum(lot('a',Number.MAX_SAFE_INTEGER),lot('b',1))};
let deep=lot('z',1);for(let i=0;i<25;i++)deep=move('a','b',deep);
const cases=[...Object.values(workloads),null,{},[],{kind:[]},{kind:{}},lot('a',-1),lot('a',1.5),lot(' ',1),lot('a',Number.MAX_SAFE_INTEGER+1),lot('a',0,'\ufeff'),lot('😀'.repeat(129),1),sum(lot('a',1)),move('a','a',lot('a',1)),{...lot('a',1),execute:true},deep,sum(...Array.from({length:256},(_,i)=>lot('b'+i,1)))];
cases.push(lot("😀",1),lot(String.raw`\uD800`,1));
let seed=8128;function rng(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed}
for(let i=0;i<240;i++){const a=lot('a',rng()%1000),b=lot('b',rng()%1000);cases.push(i%3===0?sum(a,b):i%3===1?move('A','B',sum(a,b)):sum(a,move('A','B',i%2===0?a:b)))}
const lanes={native:['./build/resolver-native'],wasm:[process.execPath,'--no-warnings','wasi-run.mjs']};
function run(lane,input,args=[]){const [cmd,...a]=lanes[lane];const start=performance.now();const p=spawnSync(cmd,[...a,...args],{input:JSON.stringify(input),encoding:'utf8',timeout:30000,maxBuffer:8*1024*1024,env:{PATH:process.env.PATH}});assert.equal(p.status,0,p.error?.message||p.stderr);return {value:JSON.parse(p.stdout),elapsed_ms:performance.now()-start};}
const expected=cases.map(calc);assert.equal(expected.filter(r=>r.executionAuthorized!==false||r.sourceVerified!==false).length,0);
const parity={};for(const lane of Object.keys(lanes)){const p=run(lane,cases);assert.deepEqual(p.value,expected);parity[lane]={matched:cases.length,process_ms:p.elapsed_ms};}
const benchmark={};for(const [id,input]of Object.entries(workloads)){const baseline=calc(input);let js=[];for(let i=0;i<16;i++)calc(input);for(let b=0;b<5;b++){let r=[];const start=performance.now();for(let i=0;i<128;i++)r.push(calc(input));js.push((performance.now()-start)*1000/128);for(const v of r)assert.deepEqual(v,baseline)};benchmark[id]={js:{batch_mean_us:js}};for(const lane of Object.keys(lanes)){const p=run(lane,[input],['bench']);assert.deepEqual(p.value.result,baseline);benchmark[id][lane]={batch_mean_us:p.value.batch_mean_us,process_ms:p.elapsed_ms};}}
const boundary={};for(const lane of Object.keys(lanes)){const [cmd,...a]=lanes[lane];for(const [id,input]of Object.entries({oversized:'x'.repeat(4*1024*1024+1),invalid_json:'{bad',not_array:'{}',invalid_utf8:Buffer.from([255]),too_many:JSON.stringify(Array(1025).fill(null)),lone_surrogate:String.raw`[{"kind":"literal","id":"\uD800","amount":2,"unit":"baseballs","origin":"source"}]`,duplicate_key:'[{"kind":"literal","id":"a","amount":2,"amount":5,"unit":"baseballs","origin":"source"}]' })){const p=spawnSync(cmd,a,{input,encoding:'utf8',timeout:30000,maxBuffer:1024*1024,env:{PATH:process.env.PATH}});assert.equal(p.status,2,id+': '+p.stderr);assert.equal(p.stdout,'');boundary[lane]??={};boundary[lane][id]='refused';}}
const receipt={schema:'proposethat.sandbox-observation/v1',scope:'exact owner JS versus independent Go native and Go WASI on Node; synthetic JSON cases; not Wasmtime, not security certification, not owner acceptance',source_sha256:hash(pinned),owner_blob:'d45d7df7ef71c84f88af4e6b2efd535aeeb500ce',host:{os:os.platform(),arch:os.arch(),node:process.version,cpu:os.cpus()[0]?.model},case_count:cases.length,held:expected.filter(x=>x.status==='HOLD').length,calculated:expected.filter(x=>x.status==='CALCULATED').length,parity,boundary,benchmark,benchmark_scope:'5 batches of 128 in-process function calls per workload per lane; 16 warmups; startup separate for Go CLI and WASI process; JS native direct not same runtime; no memory or language winner claim',files:Object.fromEntries(['candidate.go','wasi-run.mjs','qualify.mjs','build/resolver-native','build/resolver.wasm'].map(x=>[x,{sha256:hash(readFileSync(x)),bytes:statSync(x).size}])),promotable:false,execution_authorized:false,native_receiving:'HOLD'};
writeFileSync('receipt.json',JSON.stringify(receipt,null,2)+'\n');console.log(JSON.stringify({case_count:receipt.case_count,calculated:receipt.calculated,held:receipt.held,parity,boundary,contributors:benchmark.contributors,files:receipt.files},null,2));
