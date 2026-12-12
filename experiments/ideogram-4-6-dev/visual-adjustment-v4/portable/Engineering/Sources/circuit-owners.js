/* Exact original core/owner/bridge compartments, scoped by an additive receiver. */
const CreationCircuit=(()=>{

'use strict';
const H=(()=>{
 const dirs=[[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]], modes=['both','forward','reverse','closed'];
 const nodes=[{id:'S0',q:0,r:0},...dirs.map(([q,r],i)=>({id:'S'+(i+1),q,r}))];
 const ids=nodes.map(n=>n.id), edges=[];
 for(const a of nodes)for(const b of nodes)if(a.id<b.id&&dirs.some(([q,r])=>b.q-a.q===q&&b.r-a.r===r))edges.push({id:a.id+'-'+b.id,a:a.id,b:b.id});
 function initial(){return {schema:'ag.honeycomb-study/v1',present:Object.fromEntries(ids.map(id=>[id,true])),links:Object.fromEntries(edges.map(e=>[e.id,{A:'both',B:'both'}])),signals:{A:{from:'S1',to:'S4',on:true},B:{from:'S2',to:'S5',on:true}}};}
 function exact(x,keys){return x&&typeof x==='object'&&!Array.isArray(x)&&Object.keys(x).sort().join('|')===keys.slice().sort().join('|');}
 function validate(s){if(!exact(s,['schema','present','links','signals'])||s.schema!=='ag.honeycomb-study/v1'||!exact(s.present,ids)||!exact(s.links,edges.map(e=>e.id))||!exact(s.signals,['A','B']))throw Error('Unknown or incomplete study');for(const id of ids)if(typeof s.present[id]!=='boolean')throw Error('Invalid module state');for(const e of edges){const l=s.links[e.id];if(!exact(l,['A','B'])||!modes.includes(l.A)||!modes.includes(l.B))throw Error('Invalid lane');}for(const k of ['A','B']){const t=s.signals[k];if(!exact(t,['from','to','on'])||!ids.includes(t.from)||!ids.includes(t.to)||t.from===t.to||typeof t.on!=='boolean')throw Error('Invalid signal');}return JSON.parse(JSON.stringify(s));}
 function allows(s,l,a,b){if(!s.present[a]||!s.present[b])return false;const e=edges.find(e=>(e.a===a&&e.b===b)||(e.a===b&&e.b===a));if(!e)return false;const m=s.links[e.id][l];return m==='both'||(m==='forward'&&e.a===a)||(m==='reverse'&&e.b===a);}
 function route(s,l){const t=s.signals[l];if(!t.on||!s.present[t.from]||!s.present[t.to])return null;const queue=[[t.from]],seen=new Set([t.from]);while(queue.length){const p=queue.shift(),at=p.at(-1);if(at===t.to)return p;for(const next of ids)if(!seen.has(next)&&allows(s,l,at,next)){seen.add(next);queue.push([...p,next]);}}return null;}
 function signature(s,l){return JSON.stringify([ids.map(id=>s.present[id]),edges.map(e=>s.links[e.id][l]),s.signals[l]]);}
 function resolve(s,cache,l){const key=signature(s,l),old=cache[l];if(old&&old.key===key)return {...old,reused:true};const entry={key,path:route(s,l),reused:false};cache[l]=entry;return entry;}
 return {dirs,nodes,ids,edges,modes,initial,validate,allows,route,resolve};
})();

const PF_DATA={"groups":[{"id":"information","name":"Information","entries":[{"id":"text-file","name":"Text file","setting":"append_source","bootstrap":"TEXT.FILE","meters":[["x","bytes"],["y","revisions"],["z","retention duration"]]},{"id":"set-variable","name":"Set variable","setting":"select_revision","bootstrap":"SET.VAR","meters":[["x","references"],["y","revision count"],["z","permitted revision interval"]]},{"id":"set-dictionary","name":"Set dictionary","setting":"read_named_field","bootstrap":"SET.DICT","meters":[["x","fields"],["y","field count"],["z","permitted field values"]]}]},{"id":"matter","name":"Matter","entries":[{"id":"gas","name":"Gas","setting":"edit_draft","bootstrap":"WATER.GAS","meters":[["x","editable bytes"],["y","edit fraction"],["z","edit limits"]]},{"id":"liquid","name":"Liquid","setting":"adapt_copy","bootstrap":"WATER.LIQUID","meters":[["x","transformed fields"],["y","conversion factor"],["z","transformation limits"]]},{"id":"solid","name":"Solid","setting":"protect_revision","bootstrap":"WATER.SOLID","meters":[["x","frozen revisions"],["y","integrity fraction"],["z","retention duration"]]}]},{"id":"electricity","name":"Electricity","entries":[{"id":"voltage","name":"Voltage","setting":"observe_readiness","bootstrap":"ELEC.VOLTAGE","meters":[["x","available work units"],["y","capacity ratio"],["z","capacity limits"]]},{"id":"current","name":"Current","setting":"observe_flow","bootstrap":"ELEC.CURRENT","meters":[["x","events"],["y","events per second"],["z","throughput limits"]]},{"id":"magnetic-field","name":"Magnetic field","setting":"observe_influence","bootstrap":"ELEC.MAGNETIC","meters":[["x","dependencies"],["y","connection count"],["z","dependency depth"]]}]},{"id":"operating-state","name":"Operating state","entries":[{"id":"off","name":"Off","setting":"refuse_dispatch","bootstrap":"TERN.ZERO","meters":[["x","refused requests"],["y","requests per second"],["z","refusal observation window"]]},{"id":"on","name":"On","setting":"require_authorized_dispatch","bootstrap":"TERN.ONE","meters":[["x","active requests"],["y","requests per second"],["z","execution duration"]]},{"id":"auxiliary","name":"Auxiliary","setting":"hold_context","bootstrap":"TERN.TWO","meters":[["x","held contexts"],["y","context bytes"],["z","hold duration"]]}]},{"id":"connection","name":"Connection","entries":[{"id":"tethered","name":"Tethered","setting":"require_binding","bootstrap":null,"meters":[["x","bindings"],["y","connection count"],["z","binding duration"]]},{"id":"untethered","name":"Untethered","setting":"require_local_limits","bootstrap":null,"meters":[["x","local operations"],["y","operations per second"],["z","local operating limits"]]},{"id":"hybrid","name":"Hybrid","setting":"require_binding_and_limits","bootstrap":null,"meters":[["x","combined operations"],["y","operations per second"],["z","combined operating limits"]]}]},{"id":"time","name":"Time","entries":[{"id":"past","name":"Past","setting":"read_history","bootstrap":null,"meters":[["x","events"],["y","events per second"],["z","history window"]]},{"id":"present","name":"Present","setting":"read_observation","bootstrap":null,"meters":[["x","observations"],["y","observations per second"],["z","freshness window"]]},{"id":"future","name":"Future","setting":"label_intent","bootstrap":null,"meters":[["x","intentions"],["y","intent count"],["z","planning horizon"]]}]}],"cck":{"extension":"particular_frequency","preserve_base_fields":77,"authority":false},"neutral":{"label_percent":100,"hex":"#808080","meaning":"natural or established condition before additional influence","modes":["fixed","ambient"],"ambient_requires_fresh_unmodified_reference":true},"axes":{"x":"volume","y":"scale","z":"range"},"fixture":{"schema":"pfn.atomic-record/v1","id":"fixture-cell","text":"Set synthetic brightness to 60 percent.","brightness":60,"shape":"hexagon","mode":"fixture"},"functions":[{"id":"increase.points","version":1,"verb":"increase","basis":"points","direction":1,"scope":"offline-brightness-fixture","status":"candidate","sense_review":"HOLD","pf_binding":null,"execution_authorized":false},{"id":"increase.relative","version":1,"verb":"increase","basis":"relative","direction":1,"scope":"offline-brightness-fixture","status":"candidate","sense_review":"HOLD","pf_binding":null,"execution_authorized":false},{"id":"decrease.points","version":1,"verb":"decrease","basis":"points","direction":-1,"scope":"offline-brightness-fixture","status":"candidate","sense_review":"HOLD","pf_binding":null,"execution_authorized":false},{"id":"decrease.relative","version":1,"verb":"decrease","basis":"relative","direction":-1,"scope":"offline-brightness-fixture","status":"candidate","sense_review":"HOLD","pf_binding":null,"execution_authorized":false}]};const SOURCE_REV='e8e5e269ccec57e3595996fcd6967f34dc2d6482';const SOURCE_BLOB='285676a65508b96c43598a1a0cc165cbe2a40907';
const MX=(()=>{// The working language matrix. "resolver" in the study CLI still reads the historical specimen.
const rows = [
  ['When', 'ALWAYS'], ['Make', 'NOTE'], ['Input', 'TALK'], ['From', 'ROOT'],
  ['Use', 'TOOL'], ['As', 'RULE'], ['To', 'SORT'], ['Which', 'ANY'],
  ['What', 'DATA'], ['How', 'FAST'], ['Upon', 'EVERY'], ['Intent', 'TASK'],
  ['Being', 'BORN'], ['Control', 'ACCESS'], ['Manage', 'LIFE'], ['Route', 'HOME']
].map(([support, key]) => ({ support, key }));

const matrix = {
  status: 'WORKING-MATRIX',
  rows,
  route: {
    ROOT: 'Earliest origin given by the speaker.',
    BEGIN: 'Where this trip starts.',
    PATH: 'The passage taken.',
    WAY: 'The direction of travel.',
    TRIP: 'The whole journey.',
    END: 'Where this trip ends.',
    HOME: 'Where the thing lives.'
  },
  legend: ['equals', 'is', 'being', 'state'],
  states: {
    location: ['home', 'away'],
    access: ['open', 'close'],
    life: ['on', 'off']
  },
  direction: '(NORTH + WEST)',
  vocabulary: {
    preferredLength: 4,
    maximumLength: 5,
    openKeyWords: ['ALWAYS', 'ACCESS']
  },
  cards: {
    ccqDarts: 'docs/case-studies/CCQ-DARTS.md',
    hexagon: 'docs/case-studies/HEXAGON-AND-HONEYCOMB-FORMULA.md',
    focus: 'docs/case-studies/DSLR-FOCUS.md'
  },
  executionAuthorized: false
};

function inspectMatrix(input) {
  if (!input || Object.getPrototypeOf(input) !== Object.prototype || Object.keys(input).length) {
    return { status: 'HOLD', reason: 'Use an empty object to read the working matrix.', executionAuthorized: false };
  }
  return structuredClone(matrix);
}

return {inspectMatrix};})();const MK=(()=>{const {inspectMatrix}=MX;
// Visual proposals, not new semantics or verified native renderings.
const symbols = Object.freeze({
 ALWAYS:'clock', NOTE:'note.text', TALK:'mic', ROOT:'arrow.uturn.backward',
 TOOL:'wrench', RULE:'list.bullet', SORT:'arrow.up.arrow.down', ANY:'questionmark',
 DATA:'externaldrive', FAST:'bolt', EVERY:'repeat', TASK:'checklist',
 BORN:'plus', ACCESS:'lock', LIFE:'power', HOME:'house'
});
const REEL_SIZE = 9;
const MAX_REELS = 32; // Studio specimen safety bound, not a language limit.
function catalog() {
 return inspectMatrix({}).rows.map(({support,key},i)=>({
  id:'resolver.'+key.toLowerCase(), address:'resolver/'+(i+1),
  support,key,label:support+' '+key, sfSymbol:symbols[key]??null,
  symbolStatus:'proposed-native-check-pending', variable:{state:'unset'},
  cueCard:{source:'docs/resolver-unified-matrix-calculator.md',row:i+1},
  constitution:'resolver-study/v1', executionAuthorized:false
 }));
}
function symbolMatrix() {
 return catalog().map(k=>({name:k.sfSymbol,keyId:k.id,status:k.symbolStatus}));
}
// Imported names are inventory only. No automatic language meaning or permission.
function importSymbolNames(names,sourceVersion) {
 if(!Array.isArray(names)||typeof sourceVersion!=='string'||!sourceVersion.trim()) throw Error('Source version and names required');
 const seen=new Set();
 return names.map(name=>{
  if(typeof name!=='string'||!/^[A-Za-z0-9][A-Za-z0-9._-]*$/.test(name)||seen.has(name)) throw Error('Invalid or duplicate symbol name');
  seen.add(name);
  return {name,sourceVersion,keyId:null,status:'unmapped'};
 });
}
function reelBank(offset=0) {
 const keys=catalog();
 if(!Number.isInteger(offset)||offset<0||offset>=keys.length) throw Error('Invalid bank offset');
 return Array.from({length:REEL_SIZE},(_,i)=>keys[(offset+i)%keys.length].id);
}
function jsonValue(value) {
 if(value===null||typeof value==='string'||typeof value==='boolean') return true;
 if(typeof value==='number') return Number.isFinite(value);
 if(Array.isArray(value)) return value.every(jsonValue);
 return !!value&&Object.getPrototypeOf(value)===Object.prototype&&Object.values(value).every(jsonValue);
}
function align(reels) {
 const keys=new Map(catalog().map(k=>[k.id,k]));
 if(!Array.isArray(reels)||!reels.length||reels.length>MAX_REELS) throw Error('Choose 1–32 reels in this specimen');
 const positions=reels.map(({options,selected,variables},i)=>{
  if(!Array.isArray(options)||options.length!==REEL_SIZE||new Set(options).size!==REEL_SIZE||options.some(id=>!keys.has(id))) throw Error('Each reel must have nine distinct known keys');
  if(!Number.isInteger(selected)||selected<0||selected>=REEL_SIZE) throw Error('Choose a reel position');
  if(!Array.isArray(variables)||variables.length!==REEL_SIZE) throw Error('Declare a variable for every position');
  for(const variable of variables){
   if(!variable||!['set','unset'].includes(variable.state)) throw Error('Explicit variable state required');
   if(variable.state==='set'&&(!Object.hasOwn(variable,'value')||!jsonValue(variable.value))) throw Error('Set requires a JSON value');
   if(variable.state==='unset'&&Object.hasOwn(variable,'value')) throw Error('Unset cannot carry a value');
  }
  const variable=variables[selected];
  const key=keys.get(options[selected]);
  return {reel:i+1,position:selected+1,keyId:key.id,address:key.address,label:key.label,sfSymbol:key.sfSymbol,variable:structuredClone(variable),bank:options.map((id,j)=>({keyId:id,variable:structuredClone(variables[j])})),cueCard:key.cueCard};
 });
 return {schema:'bootstrap.matrix-alignment/v1',expression:positions.map(p=>p.label).join(' · '),positions,
  status:positions.some(p=>p.variable.state==='unset')?'HOLD-UNSET':'CANDIDATE-REVIEW',
  meaningConfirmed:false,executionAuthorized:false,required:['Resolver interpretation','CCQ Darts evidence review','existing owner admission','Architecture of Truth observed receipt']};
}

// A line is an offset per reel, counted relative to its chosen position.
// Offsets wrap the nine vertices; selecting a line never changes the bank.
function alignLines(reels,lines){
 if(!Array.isArray(lines)||!lines.length||lines.length>32)throw Error('Choose 1–32 expression lines');
 const base=align(reels);
 const ids=new Set();
 return {schema:'bootstrap.matrix-lines/v1',lines:lines.map(line=>{
  if(!line||typeof line.id!=='string'||!line.id.trim()||ids.has(line.id)||!Array.isArray(line.offsets)||line.offsets.length!==reels.length||line.offsets.some(x=>!Number.isInteger(x)||x< -8||x>8))throw Error('Each line needs a distinct name and one bounded offset per reel');
  ids.add(line.id);
  const result=align(reels.map((r,i)=>({...r,selected:(r.selected+line.offsets[i]+9)%9})));
  return {id:line.id,offsets:[...line.offsets],...result};
 }),center:base,meaningConfirmed:false,executionAuthorized:false};
}
function inspectSymbolInventory(input){
 if(!input||typeof input!=='object'||!Array.isArray(input.names)||input.names.length<1||input.names.length>20000)throw Error('Supply 1–20000 symbol names');
 const imported=importSymbolNames(input.names,input.sourceVersion);
 const links=new Map(symbolMatrix().map(r=>[r.name,r]));
 const rows=imported.map(r=>links.has(r.name)?{...r,...links.get(r.name)}:r);
 return {schema:'bootstrap.symbol-inventory/v1',sourceVersion:input.sourceVersion,count:rows.length,mapped:rows.filter(r=>r.keyId!==null).length,missingProposals:[...links.keys()].filter(k=>!input.names.includes(k)),complete:false,rows,executionAuthorized:false};
}


return {catalog,reelBank,align};})();const W=(()=>{// Founder declarations: keep original vocabulary and unresolved forms visible.
const declarations = Object.freeze({
 when:['ALWAYS'],make:['NOTE'],input:['TALK'],from:['ROOT'],use:['TOOL'],as:['RULE'],to:['SORT'],which:['ANY'],what:['DATA'],how:['FAST'],upon:['EVERY'],intent:['TASK'],being:['BORN'],access:[],life:['ALIVE','DEAD','IDLE'],route:['HOME']
});
Object.values(declarations).forEach(Object.freeze);
const pairs=Object.freeze([['function','form'],['coordinates','bonds'],['calibration','parameters']].map(Object.freeze));
const facets=Object.freeze(['calibration','parameters','settings','customizations']);
const SIZE=9;
const plain=x=>x!==null&&typeof x==='object'&&Object.getPrototypeOf(x)===Object.prototype;
const blank=()=>Object.fromEntries(facets.map(k=>[k,null]));
function jsonValue(x,depth=0){
 if(depth>16) return false;
 if(x===null||typeof x==='string'||typeof x==='boolean')return true;
 if(typeof x==='number')return Number.isFinite(x);
 if(Array.isArray(x))return Array.from(x).every(v=>jsonValue(v,depth+1));
 return plain(x)&&Object.entries(x).every(([k,v])=>!['__proto__','constructor','prototype'].includes(k)&&jsonValue(v,depth+1));
}
function slotsFor(fn){
 if(!Object.hasOwn(declarations,fn))throw Error('Unknown function');
 return Array.from({length:SIZE},(_,i)=>({form:declarations[fn][i]??null,variable:{state:'unset'},...blank()}));
}
function createCell(id,fn){return {id,function:fn,selected:0,slots:slotsFor(fn),saved:{}}}
function selectFunction(cell,fn){
 if(!Object.hasOwn(declarations,fn))throw Error('Unknown function');
 if(cell.function===fn)return cell;
 cell.saved[cell.function]={selected:cell.selected,slots:cell.slots};
 const old=Object.hasOwn(cell.saved,fn)?cell.saved[fn]:null;
 cell.function=fn;cell.selected=old?.selected??0;cell.slots=old?.slots??slotsFor(fn);delete cell.saved[fn];return cell;
}
function checkSlots(fn,selected,slots){
 if(!Number.isInteger(selected)||selected<0||selected>=SIZE||!Array.isArray(slots)||slots.length!==SIZE)throw Error('Nine slots and a selected position required');
 return Array.from(slots,(s,i)=>{
  if(!plain(s)||s.form!==(declarations[fn][i]??null))throw Error('Form is not declared for this function and position');
  const v=s.variable;
  if(!plain(v)||!['set','unset'].includes(v.state)||Object.keys(v).length!==(v.state==='set'?2:1)|| (v.state==='set'&&(!Object.hasOwn(v,'value')||!jsonValue(v.value))))throw Error('Invalid variable state');
  if(s.form===null&&v.state==='set')throw Error('Undeclared position cannot be set');
  const values={};for(const k of facets){if(s[k]!==null&&(!plain(s[k])||!jsonValue(s[k])))throw Error(k+' must be a JSON object or null');values[k]=structuredClone(s[k]);}
  if(s.form===null&&facets.some(k=>s[k]!==null))throw Error('Undeclared position cannot carry parameters');
  return {form:s.form,variable:structuredClone(v),...values};
 });
}
function assemble(cells){
 if(!Array.isArray(cells)||!cells.length||cells.length>32)throw Error('Use 1–32 cells');
 const ids=new Set(Array.from(cells,c=>c?.id));
 if(ids.size!==cells.length||Array.from(cells).some(c=>!plain(c)||typeof c.id!=='string'||!/^cell-[1-9][0-9]{0,8}$|^[a-zA-Z][a-zA-Z0-9_-]{0,63}$/.test(c.id)))throw Error('Unique cell IDs required');
 const rows=cells.map((c,i)=>{
  if(!Object.hasOwn(declarations,c.function))throw Error('Unknown function');
  let slots,selected;
  // Preserve existing study input compatibility; new workspaces always use nine explicit slots.
  if(Object.hasOwn(c,'slots')){
   slots=checkSlots(c.function,c.selected,c.slots);selected=c.selected;
  }else{
   if(c.form!==null&&!declarations[c.function].includes(c.form))throw Error('Form is not declared for this function');
   slots=slotsFor(c.function);selected=c.form===null?slots.findIndex(s=>s.form===null):declarations[c.function].indexOf(c.form);
   for(const k of facets)slots[selected][k]=c[k]??null;
   slots=checkSlots(c.function,selected,slots);
  }
  const s=slots[selected];
  return {id:c.id,function:c.function,form:s.form,position:selected+1,coordinates:{column:i+1},bonds:{previous:cells[(i+cells.length-1)%cells.length].id,next:cells[(i+1)%cells.length].id},...Object.fromEntries(facets.map(k=>[k,s[k]])),variable:s.variable,slots};
 });
 const phrase=rows.map(r=>r.function+' '+(r.form??'[unresolved]')).join(' · ');
 const signature=rows.map(r=>r.function+' '+r.form).join('|');
 const short='make NOTE|input TALK|from ROOT';
 const full=Object.entries(declarations).slice(0,13).map(([f,v])=>f+' '+v[0]).join('|');
 const sentence=signature===short?'Make a note using spoken input from its original source.':signature===full?'Always make a note from spoken input at its source, using a tool as a rule to sort any data quickly whenever a task is born.':null;
 return {schema:'bootstrap.honeycomb-study/v1',rows,expression:phrase,sentence,topologyClosed:true,meaningComplete:false,executionAuthorized:false,status:rows.some(r=>r.form===null)?'HOLD-UNDECLARED-FORM':'CANDIDATE-REVIEW'};
}
function exportWorkspace(cells){
 assemble(cells);
 const copy=Array.from(cells,c=>{
  if(!plain(c.saved))throw Error('Saved declarations must be an object');
  const saved={};for(const [fn,v] of Object.entries(c.saved)){
   if(!Object.hasOwn(declarations,fn)||fn===c.function||!plain(v))throw Error('Invalid saved declaration');
   saved[fn]={selected:v.selected,slots:checkSlots(fn,v.selected,v.slots)};
  }
  return {id:c.id,function:c.function,selected:c.selected,slots:checkSlots(c.function,c.selected,c.slots),saved};
 });
 const result={schema:'bootstrap.honeycomb-workspace/v1',cells:copy};
 if(JSON.stringify(result).length>262144)throw Error('Workspace exceeds size limit');
 return result;
}
function importWorkspace(raw){
 if(typeof raw!=='string'||raw.length>262144)throw Error('Workspace exceeds size limit');
 const p=JSON.parse(raw);
 if(!plain(p)||p.schema!=='bootstrap.honeycomb-workspace/v1'||!Array.isArray(p.cells))throw Error('Unknown workspace');
 return exportWorkspace(p.cells).cells;
}


return {declarations,facets,SIZE,createCell,selectFunction,assemble,exportWorkspace,importWorkspace};})();const BR=(()=>{function calculate(registry,request,limit){
 const hold=reason=>({status:"HOLD",reason,execution_authorized:false});
 if(!Array.isArray(registry)||registry.length!==4)return hold("registry shape");
 const keys=new Set();
 for(const r of registry){if(!r||Object.keys(r).sort().join(",")!=="basis,direction,execution_authorized,id,pf_binding,scope,sense_review,status,verb,version"||!["increase","decrease"].includes(r.verb)||!["points","relative"].includes(r.basis)||r.id!==r.verb+"."+r.basis||keys.has(r.id)||r.direction!==(r.verb==="increase"?1:-1)||r.version!==1||r.scope!=="offline-brightness-fixture"||r.status!=="candidate"||r.sense_review!=="HOLD"||r.pf_binding!==null||r.execution_authorized!==false)return hold("registry row not admitted");keys.add(r.id);}
 if(!request||Object.keys(request).sort().join(",")!=="basis,confirmed,initial,raw"||typeof request.raw!=="string"||request.raw.length>256||request.confirmed!==true)return hold("explicit confirmation required");
 const m=/^(Increase|Decrease) the brightness of the light by (0|[1-9][0-9]{0,2}) percent\.$/.exec(request.raw);
 if(!m||m[0]!==request.raw||Number(m[2])>100)return hold("unknown complete expression");
 if(!Number.isInteger(limit)||limit<0||limit>100||!Number.isInteger(request.initial)||request.initial<0||request.initial>limit)return hold("invalid bounds");
 const row=registry.find(r=>r.id===m[1].toLowerCase()+"."+request.basis);
 if(!row)return hold("confirm percent basis");
 const amount=Number(m[2]), numerator=row.basis==="relative"?request.initial*(100+row.direction*amount):100*(request.initial+row.direction*amount);
 if(numerator%100||numerator<0||numerator>100*limit)return hold("unsupported result");
 return {status:"FIXTURE_READY",raw:request.raw,function_id:row.id,function_version:row.version,initial:request.initial,amount,basis:row.basis,brightness:numerator/100,execution_authorized:false,production_status:"HOLD",record:{schema:"pfn.atomic-record/v1",id:"verb-to-code-registry-fixture",text:request.raw,brightness:numerator/100,shape:"hexagon",mode:"fixture"}};
}

function checks(calculate,registry){
 const q={raw:"Increase the brightness of the light by 20 percent.",initial:50,basis:"relative",confirmed:true},d={...q,raw:q.raw.replace("Increase","Decrease")};
 const tests=[["increase relative",q,60],["increase points",{...q,basis:"points"},70],["decrease relative",d,40],["decrease points",{...d,basis:"points"},30],["unconfirmed",{...q,confirmed:false},null],["missing basis",{...q,basis:null},null],["unknown",{...q,raw:"Delete everything."},null],["overflow",{...q,initial:80},null],["underflow",{...d,initial:10,basis:"points"},null],["fraction",{...q,initial:51},null],["suffix",{...q,raw:q.raw+"\n"},null],["extra field",{...q,code:"eval"},null]];
 const out=tests.map(([name,input,expected])=>{const r=calculate(registry,input,80);return {name,passed:expected===null?r.status==="HOLD":r.brightness===expected&&r.raw===input.raw&&r.execution_authorized===false&&r.record.brightness===expected}});
 for(const [name,mut] of [["duplicate",r=>[r[0],r[0],...r.slice(2)]],["changed direction",r=>r.map((x,i)=>i?x:{...x,direction:-1})],["authority escalation",r=>r.map((x,i)=>i?x:{...x,execution_authorized:true})],["unknown function",r=>r.map((x,i)=>i?x:{...x,id:"eval"})]])out.push({name,passed:calculate(mut(registry),q,80).status==="HOLD"});
 return out;
}

return {calculate,checks};})();
// Research-only bridge. All routing uses Honeycomb 01; all wheel and key semantics use pinned owner modules.
const B=(()=>{
 const PF=PF_DATA, clone=x=>JSON.parse(JSON.stringify(x)), exact=(x,keys)=>x!==null&&typeof x==='object'&&!Array.isArray(x)&&Object.keys(x).sort().join('|')===keys.slice().sort().join('|');
 const keys=MK.catalog(), wheelFunctions=Object.keys(W.declarations);
 const keyIds=['always','note','talk','root','tool','rule','sort','any','data','fast','every','task','born','access','life','home'];
 const mapping=Object.fromEntries(wheelFunctions.map((fn,i)=>[fn,'resolver.'+keyIds[i]]));
 const variants=PF.groups.flatMap(g=>g.entries.map(e=>({...e,group:g.id,variant:'pfn.'+g.id+'.'+e.id})));
 function textSafe(v,depth=0){if(depth>20)return false;if(typeof v==='string'){return !/[\uD800-\uDFFF]/u.test(v)&&v.length<=4096;}if(v===null||typeof v==='boolean')return true;if(typeof v==='number')return Number.isSafeInteger(v);if(Array.isArray(v))return v.every(x=>textSafe(x,depth+1));return !!v&&typeof v==='object'&&Object.keys(v).every(k=>!['__proto__','prototype','constructor'].includes(k)&&textSafe(k,depth+1)&&textSafe(v[k],depth+1));}
 // Lone UTF-16 surrogates are refused; valid surrogate pairs are Unicode scalar values under /u.
 function initial(){return {workspace:W.exportWorkspace(H.ids.map(id=>W.createCell(id,'life'))),brightness:Object.fromEntries(H.ids.map(id=>[id,PF.fixture.brightness]))};}
 function validate(b){if(!exact(b,['workspace','brightness'])||!exact(b.brightness,H.ids)||!textSafe(b))throw Error('Unknown node record or unsupported value');if(Object.values(b.brightness).some(v=>!Number.isInteger(v)||v<0||v>100))throw Error('Invalid synthetic brightness');const cells=W.importWorkspace(JSON.stringify(b.workspace));if(JSON.stringify(cells.map(x=>x.id))!==JSON.stringify(H.ids))throw Error('Station identities or order changed');const w=W.exportWorkspace(cells);if(JSON.stringify(w)!==JSON.stringify(b.workspace))throw Error('Workspace is not the exact owner form');return {workspace:w,brightness:clone(b.brightness)};}
 function cell(b,id){const c=b.workspace.cells.find(c=>c.id===id);if(!c)throw Error('Unknown station');return c;}
 function inspect(b,id,variant){const c=cell(b,id),e=variants.find(e=>e.variant===variant);if(!e)throw Error('Unknown PF characteristic');const form=c.slots[c.selected];const key=keys.find(k=>k.id===mapping[c.function]);if(!key)throw Error('Unmapped owner key');const bank=MK.reelBank(keys.indexOf(key));const a=MK.align([{options:bank,selected:0,variables:bank.map((_,i)=>i===0?clone(form.variable):{state:'unset'})}]);const row=W.assemble([c]).rows[0];return {station:id,function:row.function,form:row.form,slot:row.position,variable:row.variable,key:key.id,address:key.address,label:a.expression,key_status:row.form===null?'HOLD-UNDECLARED-FORM':a.status,meaningConfirmed:false,executionAuthorized:false,brightness:b.brightness[id],pfn:{variant:e.variant,name:e.name,setting:e.setting,bootstrap:e.bootstrap,meters:e.meters.map(([axis,quantity])=>({axis,quantity,value:null,unit:null,reference:null,status:'owner calibration required'}))}};}
 function edit(b,id,action,value){const n=validate(b),c=cell(n,id);if(action==='function'){W.selectFunction(c,value);}else if(action==='position'){if(!Number.isInteger(value)||value<0||value>=W.SIZE)throw Error('Choose a wheel position');c.selected=value;}else if(action==='variable'){if(c.slots[c.selected].form===null)throw Error('Undeclared form remains HOLD');if(!exact(value,value.state==='set'?['state','value']:['state'])||!['set','unset'].includes(value.state)||!textSafe(value))throw Error('Explicit bounded variable required');c.slots[c.selected].variable=clone(value);}else throw Error('Unknown action');n.workspace=W.exportWorkspace(n.workspace.cells);return validate(n);}
 function light(b,id,raw,basis,confirmed,present){const n=validate(b);cell(n,id);if(present!==true)return {state:b,result:{status:'HOLD',reason:'Station detached; settings retained',execution_authorized:false}};const result=BR.calculate(PF.functions,{raw,initial:n.brightness[id],basis,confirmed},100);if(result.status!=='FIXTURE_READY')return {state:b,result};n.brightness[id]=result.brightness;return {state:validate(n),result};}
 function save(s,b){return {schema:'ag.honeycomb-study/v2',routing:H.validate(s),nodes:validate(b)};}
 function reopen(raw){if(typeof raw!=='string'||raw.length>524288)throw Error('Study exceeds size limit');const obj=JSON.parse(raw);if(raw!==JSON.stringify(obj,null,2)+'\n')throw Error('Use an exact exported study; duplicate or noncanonical input refused');if(obj.schema==='ag.honeycomb-study/v1')return {routing:H.validate(obj),nodes:initial()};if(!exact(obj,['schema','routing','nodes'])||obj.schema!=='ag.honeycomb-study/v2')throw Error('Unknown study');return {routing:H.validate(obj.routing),nodes:validate(obj.nodes)};}
 function observe(s,b){const state=save(s,b),route={};for(const l of ['A','B']){const p=H.route(state.routing,l);route[l]={path:p,hops:p===null?null:p.length-1,state:!s.signals[l].on?'off':p?'reachable':'hold'};}return {schema:'ag.honeycomb-observation/v1',scope:'digital-simulation',source_revision:SOURCE_REV,source_blob:SOURCE_BLOB,study:state,observations:{installed:H.ids.filter(id=>s.present[id]).length,shared_borders:H.edges.length,logical_ports_per_station:12,owner_groups:PF.groups.length,owner_characteristics:variants.length,owner_dimensions:variants.reduce((n,e)=>n+e.meters.length,0),routes:route,stations:H.ids.map(id=>{const p=inspect(b,id,variants[0].variant);return {id,installed:s.present[id],brightness:p.brightness,key:p.key,key_status:p.key_status,form:p.form,slot:p.slot};})},physical:{voltage:null,current:null,resistance:null,temperature:null,energy:null,latency:null},hardware_attested:false,execution_authorized:false,promotable:false};}
 return {PF,variants,keys,wheelFunctions,initial,validate,cell,inspect,edit,light,save,reopen,observe};
})();

return Object.freeze({H,B});})();
