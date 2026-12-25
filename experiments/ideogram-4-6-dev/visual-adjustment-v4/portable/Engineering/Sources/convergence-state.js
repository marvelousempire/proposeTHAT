/* Local receiver: one creation state, original circuit semantics, and source-backed construction coordinates. */
const HC=CreationCircuit.H, HB=CreationCircuit.B;
const lanes=Object.freeze(['intended','scheduled','actual','projected','alternative']);
const exactKeys=(o,ks)=>o!==null&&typeof o==='object'&&!Array.isArray(o)&&Object.keys(o).sort().join('|')===ks.slice().sort().join('|');
const initialCoordinate=()=>({day:'2026-12-12',minute:0,checkpoint:0,station:0,lane:'actual'});
function checkCoordinate(c){if(!exactKeys(c,['day','minute','checkpoint','station','lane'])||typeof c.day!=='string'||!/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(c.day)||!Number.isFinite(Date.parse(c.day+'T00:00:00Z'))||new Date(c.day+'T00:00:00Z').toISOString().slice(0,10)!==c.day||!Number.isInteger(c.minute)||c.minute<0||c.minute>1439||!Number.isInteger(c.checkpoint)||c.checkpoint<0||c.checkpoint>=ConstructionProjection.stations.length||!Number.isInteger(c.station)||c.station<0||c.station>=ConstructionProjection.sandwich.length||!lanes.includes(c.lane))throw Error('Invalid independent construction coordinates');return c;}
function clockText(c){return String(Math.floor(c.minute/60)).padStart(2,'0')+':'+String(c.minute%60).padStart(2,'0');}
function localObservation(s){
 const g=metrics(s);const raw=JSON.stringify({schema:'creation.digital-observation/v1',subject:'AG-001',settingHash:O.digestText(JSON.stringify(s)),focus:s.focus,authoredAngle:g.angle,faces:g.faces,parts:g.parts,unit:'faces',coordinate:s.coordinate});
 // The original what DATA key carries a bounded observation string; no dispatch or physical transmission is authorized.
 const from=s.circuit.signals.A.from;
 let n=HB.initial();n=HB.edit(n,from,'function','what');n=HB.edit(n,from,'variable',{state:'set',value:raw});
 return {payload:JSON.parse(raw),key:HB.inspect(n,from,HB.variants[0].variant),observation:HB.observe(s.circuit,n)};
}
function verifyDigital(o){
 // Separate shortest-distance check, independent of original breadth-first route; native SAH runs its own exact replay on exports.
 const r=o.study.routing,ids=HC.ids;const checks={};for(const lane of ['A','B']){const signal=r.signals[lane];const dist=Object.fromEntries(ids.map(id=>[id,Infinity]));if(signal.on&&r.present[signal.from]&&r.present[signal.to]){dist[signal.from]=0;for(let k=0;k<ids.length-1;k++)for(const e of HC.edges){if(!r.present[e.a]||!r.present[e.b])continue;const mode=r.links[e.id][lane];if(mode==='both'||mode==='forward')dist[e.b]=Math.min(dist[e.b],dist[e.a]+1);if(mode==='both'||mode==='reverse')dist[e.a]=Math.min(dist[e.a],dist[e.b]+1)}}const expected=Number.isFinite(dist[signal.to])?dist[signal.to]:null;const observed=o.observations.routes[lane];if(expected!==observed.hops)throw Error('Independent route distance mismatch '+lane);checks[lane]={hops:expected,matched:true};}return checks;
}
function constructionReceipt(s){const x=localObservation(s);return {coordinate:clone(s.coordinate),checkpoint:ConstructionProjection.stations[s.coordinate.checkpoint],station:ConstructionProjection.sandwich[s.coordinate.station],payload:x.payload,matrixKey:x.key,observations:x.observation.observations,routeCheck:verifyDigital(x.observation),physical:x.observation.physical,executionAuthorized:false};}
