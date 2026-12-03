/** Receiving component; the preview transport is a fixture, not a native grant. */
export function mountPanel(doc,read){
 const el=id=>doc.getElementById(id);const node=(parent,text,cls)=>{const p=doc.createElement('p');p.textContent=text;if(cls)p.className=cls;parent.append(p);};
 let active=false;
 el('read').addEventListener('click',async()=>{if(active)return;active=true;el('read').disabled=true;el('status').textContent='Reading the selected trial…';try{
  const value=await read();if(value?.schema!=='proposethat.home-assistant-sample/v1'||!Array.isArray(value.rows)||!Array.isArray(value.owners)||!Array.isArray(value.diagnoses)||value.owner_ingestion_verified!==false||value.physical_behavior_verified!==false)throw Error('Unexpected receipt');
  for(const key of ['devices','observations','owners','diagnoses'])el(key).replaceChildren();
  for(const row of value.rows){node(el('devices'),row.entity,'detail');node(el('devices'),row.state==='observed'?String(row.value)+(row.unit?' '+row.unit:''):row.state,'reading');node(el('observations'),`${row.entity} · ${row.state} · ${row.elapsed_ms} ms`,'detail');}
  for(const row of value.owners)node(el('owners'),`${row.owner} · ${row.state}${row.sah_snapshot_match?' · SH snapshot '+row.sah_snapshot_match:''}`,'detail');
  for(const row of value.diagnoses)node(el('diagnoses'),row.next,'detail');
  el('receipt').textContent=JSON.stringify(value,null,2);el('status').textContent=value.rows.every(r=>r.state==='observed')?'Trial read completed; physical and owner acceptance are not established.':'Trial has unresolved observations. Inspect the receipt.';
 }catch{el('status').textContent='Read unavailable. No successful result is inferred.';}finally{active=false;el('read').disabled=false;}});
}
if(globalThis.document)mountPanel(document,async()=>{const r=await fetch('/trial-sample',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}',cache:'no-store'});if(!r.ok)throw Error('Trial unavailable');return r.json();});
