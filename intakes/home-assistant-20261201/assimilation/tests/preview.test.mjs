import test from 'node:test';
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
import {createInterface} from 'node:readline';
import {readFile} from 'node:fs/promises';
import {join} from 'node:path';
import {mountPanel} from '../preview/panel.mjs';
import {digest} from '../runtime/bridge.mjs';
class Element{children=[];textContent='';disabled=false;handlers={};addEventListener(name,fn){this.handlers[name]=fn;}append(x){this.children.push(x);}replaceChildren(){this.children=[];}}
function fakeDocument(){const elements=Object.fromEntries(['read','status','devices','observations','owners','diagnoses','receipt'].map(k=>[k,new Element()]));return {elements,getElementById:id=>elements[id],createElement:()=>new Element()};}
test('local preview HTTP and real button handler, not a browser witness',async t=>{
 const p=spawn(process.execPath,[new URL('./preview-server.mjs',import.meta.url).pathname],{stdio:['ignore','pipe','pipe']});const exited=once(p,'exit');t.after(async()=>{p.kill('SIGTERM');await exited;});const lines=createInterface({input:p.stdout});const [line]=await once(lines,'line');const info=JSON.parse(line);
 const html=await (await fetch(info.url)).text();assert.match(html,/Read the trial/);assert.match(html,/Controlled local fixture/);
 const bad=await fetch(info.url+'/trial-sample',{method:'POST',headers:{Origin:'http://wrong.invalid'},body:'{}'});assert.equal(bad.status,404);
 const doc=fakeDocument();let data;mountPanel(doc,async()=>{const r=await fetch(info.url+'/trial-sample',{method:'POST',headers:{Origin:info.url},body:'{}'});assert.equal(r.status,200);data=await r.json();return data;});
 await doc.elements.read.handlers.click();assert.match(doc.elements.status.textContent,/Trial read completed/);assert.equal(doc.elements.devices.children[1].textContent,'off');assert.match(doc.elements.owners.children[1].textContent,/SH snapshot matched/);assert.equal(JSON.parse(doc.elements.receipt.textContent).physical_behavior_verified,false);assert.equal(doc.elements.read.disabled,false);
 for(const item of data.observations){assert.equal(item.envelope.evidence_digest,'sha256:'+digest(await readFile(join(info.receipt_dir,item.file))));}
 await doc.elements.read.handlers.click();assert.equal(doc.elements.devices.children.length,2);
});
