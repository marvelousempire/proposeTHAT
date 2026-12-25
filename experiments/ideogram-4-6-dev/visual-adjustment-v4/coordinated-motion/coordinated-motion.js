/* Coordinated digital motion: solve Cartesian targets using the existing Avery pose owner. */
const motionSides=['left','right'];
const motionAxes=['bend','sweep'];
const motionDigest=s=>O.digestText(JSON.stringify(s));
const motionDistance=(a,b)=>Math.hypot(...a.map((v,i)=>v-b[i]));
const motionRound=v=>Math.round(v*1000)/1000;
function motionRoutes(s){
 const q=localObservation(s),v=verifyDigital(q.observation),paths={};
 for(const [lane,from,to] of [['A','S1','S4'],['B','S2','S5']]){
  const spec=s.circuit.signals[lane],r=q.observation.observations.routes[lane];
  if(spec.from!==from||spec.to!==to||!r.path||!v[lane].matched)throw Error('Coordinated movement held: lane '+lane+' requires '+from+' → '+to);
  paths[lane]=r.path;
 }
 return {paths,key:q.key.key};
}
function motionTargets(s,preset){
 const p=C.pose(MODEL.joints,s.articulation),out={};
 for(const side of motionSides){const shoulder=p[side+'_shoulder'],w=p[side+'_wrist'],L=motionDistance(shoulder,p[side+'_elbow'])+motionDistance(p[side+'_elbow'],w),sign=side==='left'?-1:1;
  const factors={forward:[sign*.12,-.40,.72],wide:[sign*.73,-.40,.12],guard:[sign*.10,-.48,.52],current:w.map((v,i)=>(v-shoulder[i])/L)}[preset];
  if(!factors)throw Error('Unknown reach preset');out[side]=factors.map((v,i)=>motionRound(shoulder[i]+v*L));
 }return out;
}
function motionSolveArm(s,side,target){
 const joints=[side+'_shoulder',side+'_elbow'],a=clone(s.articulation),keys=joints.flatMap(j=>motionAxes.map(d=>[j,d]));
 const read=()=>keys.map(([j,d])=>a[j][d]),write=x=>keys.forEach(([j,d],i)=>a[j][d]=x[i]);
 const cost=x=>{write(x);const p=C.pose(MODEL.joints,a)[side+'_wrist'];return motionDistance(p,target)**2;};
 const original=read();let best=original,bestCost=cost(best),evaluations=1;
 const seeds=[original,[0,0,0,0],[-45,0,-45,0],[45,0,45,0],[-45,-45,45,45],[45,45,-45,-45],[0,-60,60,0],[0,60,-60,0]];
 for(const seed of seeds){let x=seed.slice(),f=cost(x);evaluations++;
  for(const step of [30,15,5,2,1]){for(let pass=0;pass<12;pass++){let improved=false;for(let i=0;i<4;i++)for(const dir of [-1,1]){const y=x.slice();y[i]=Math.max(-90,Math.min(90,y[i]+dir*step));if(y[i]===x[i])continue;const c=cost(y);evaluations++;if(c+1e-14<f){x=y;f=c;improved=true;}}if(!improved)break;}}
  if(f<bestCost){best=x;bestCost=f;}
 }
 write(best);return {joints:Object.fromEntries(joints.map(j=>[j,clone(a[j])])),error:Math.sqrt(bestCost),evaluations};
}
function motionPlan(before,targets){
 check(before);const routes=motionRoutes(before),start=C.pose(MODEL.joints,before.articulation),base=C.base(MODEL.joints),next=clone(before),solves={};
 if(!exactKeys(targets,motionSides))throw Error('Two targets required');
 for(const side of motionSides){const t=targets[side];if(!Array.isArray(t)||t.length!==3||!t.every(v=>Number.isFinite(v)&&Math.abs(v)<=6))throw Error('Invalid target coordinates');
  const shoulder=start[side+'_shoulder'],reach=motionDistance(shoulder,start[side+'_elbow'])+motionDistance(start[side+'_elbow'],start[side+'_wrist']);
  if(motionDistance(shoulder,t)>reach+.005)throw Error(side+' target outside geometric reach');
  const r=motionSolveArm(before,side,t);if(r.error>.035)throw Error(side+' target cannot be reached within 0.035 model units');Object.assign(next.articulation,r.joints);solves[side]=r;
 }
 const keys=C.pivots.flatMap(j=>motionAxes.map(d=>[j,d]));const span=Math.max(...keys.map(([j,d])=>Math.abs(next.articulation[j][d]-before.articulation[j][d]))),steps=Math.max(1,Math.ceil(span/6));
 const frames=[],travel=[];let prior=before,maxStep=0,maxBoneError=0;
 for(let i=1;i<=steps;i++){const s=clone(before);for(const [j,d] of keys){s.articulation[j][d]=Math.round(before.articulation[j][d]+(next.articulation[j][d]-before.articulation[j][d])*i/steps);const delta=Math.abs(s.articulation[j][d]-prior.articulation[j][d]);maxStep=Math.max(maxStep,delta);if(delta)travel.push({kind:'literal',id:'step-'+i+'-'+j+'-'+d,amount:delta,unit:'degrees',origin:'AG-001 coordinated motion'});}
  check(s);const p=C.pose(MODEL.joints,s.articulation);const err=Math.max(...C.bones.map(([a,b])=>Math.abs(motionDistance(p[a],p[b])-motionDistance(base[a],base[b]))));if(err>1e-8||!Object.values(p).flat().every(Number.isFinite))throw Error('Frame geometry verification failed');maxBoneError=Math.max(maxBoneError,err);frames.push(s);prior=s;
 }
 if(maxStep>6)throw Error('Frame angular step exceeds limit');
 const end=C.pose(MODEL.joints,next.articulation),errors=Object.fromEntries(motionSides.map(side=>[side,motionDistance(end[side+'_wrist'],targets[side])]));if(Object.values(errors).some(e=>e>.035))throw Error('Final coordinated geometry differs');
 const m=metrics(next);if(!m.original||!m.finite||m.error>1e-8)throw Error('Final owner verification failed');
 // Owner calculator uses exact integer literals. Aggregate each joint axis to keep input bounded.
 const amounts=keys.map(([j,d])=>({kind:'literal',id:j+'-'+d,amount:Math.abs(next.articulation[j][d]-before.articulation[j][d]),unit:'degrees',origin:'AG-001 coordinated motion'}));
 const total=travel.reduce((n,p)=>n+p.amount,0),calc=O.runCalc('calc.sum.build',JSON.stringify({kind:'sum',parts:amounts}));if(calc.status!=='CALCULATED'||calc.amount!==total||calc.unit!=='degrees')throw Error('Independent angular travel tally differs');
 return {next,frames,evidence:{schema:'creation.coordinated-motion/v1',subject:'AG-001',scope:'digital kinematics, not dynamics or collision',beforeHash:motionDigest(before),afterHash:motionDigest(next),targets:clone(targets),actual:Object.fromEntries(motionSides.map(side=>[side,end[side+'_wrist']])),errors,solves,routes:routes.paths,matrixKey:routes.key,steps,maxStep,maxBoneError,angularTravel:total,calculation:calc,frameHashes:frames.map(motionDigest),hardwareAttested:false,executionAuthorized:false}};
}
let motionDraft=null,motionTarget=null,motionPreviewTimer=null,motionPreview=false,motionReceipt=null;
function replayMotionEvidence(before,record){if(!record||record.schema!=='creation.coordinated-motion/v1'||record.beforeHash!==motionDigest(before))throw Error('Evidence does not match current starting state');const plan=motionPlan(before,record.targets),copy=clone(record);if(Object.hasOwn(copy,'status')){if(!['APPLIED_DIGITAL','NO_CHANGE'].includes(copy.status))throw Error('Unknown motion receipt status');delete copy.status;}if(JSON.stringify(copy)!==JSON.stringify(plan.evidence))throw Error('Motion evidence replay differs');return plan;}
function cancelCoordinatedPreview(){if(motionPreviewTimer!==null){clearTimeout(motionPreviewTimer);motionPreviewTimer=null;}if(motionPreview){motionPreview=false;transition(working,true);}}
function requireMotionDraft(){if(!motionDraft||motionDraft.evidence.beforeHash!==motionDigest(working))throw Error('Plan is stale. Solve again from the current creation.');motionRoutes(working);return motionDraft;}
function renderMotionLab(){
 if(!motionTarget)motionTarget=motionTargets(working,'forward');
 controls.append(el('p','Two hands, eight joint axes, one verified movement. Choose target positions rather than joint angles. Both signal lanes must reach their original destinations. Model units, not real-world distances.','sub'));
 const preset=el('div',undefined,'cards');for(const [id,title] of [['forward','Reach forward'],['wide','Open wide'],['guard','Guard position'],['current','Current hands']])preset.append(button(title,()=>{cancelCoordinatedPreview();motionTarget=motionTargets(working,id);motionDraft=null;renderControls();}));controls.append(preset);
 for(const side of motionSides){const sec=el('section',undefined,'group');sec.append(el('h3',words(side)+' hand target'));const grid=el('div',undefined,'motion-coordinates');for(const [i,axis] of ['X','Y','Z'].entries()){const label=el('label',axis+' position'),input=el('input');input.type='number';input.step='.01';input.min='-6';input.max='6';input.value=motionTarget[side][i];input.id='motion-'+side+'-'+axis;label.htmlFor=input.id;input.oninput=()=>{cancelCoordinatedPreview();motionTarget[side][i]=input.value===''?NaN:Number(input.value);motionDraft=null;summary.textContent='Targets changed · solve again';};const cell=el('div');cell.append(label,input);grid.append(cell);}sec.append(grid);controls.append(sec);}
 const summary=el('p',motionDraft?motionSummary(motionDraft):'No trajectory planned.','sub');summary.id='motion-summary';controls.append(summary);
 controls.append(button('Solve coordinated movement',()=>guard(()=>{cancelCoordinatedPreview();motionDraft=null;summary.textContent='Checking targets…';try{motionDraft=motionPlan(working,motionTarget);summary.textContent=motionSummary(motionDraft);say('Verified movement planned · working copy unchanged');}catch(e){summary.textContent='Held: '+e.message;throw e;}}),undefined,'wide'));
 controls.append(button('Preview verified movement',()=>guard(()=>{stopMotion();const plan=requireMotionDraft();if(frame)cancelAnimationFrame(frame);frame=null;motionPreview=true;let i=0;function step(){if(!motionPreview)return;if(i>=plan.frames.length){motionPreviewTimer=null;say('Preview complete · apply to keep or cancel to restore');return;}draw(plan.frames[i++]);motionPreviewTimer=setTimeout(step,Math.max(90,Math.round(working.pace/plan.frames.length)));}step();}),undefined,'wide'));
 controls.append(button('Cancel preview',()=>{cancelCoordinatedPreview();say('Preview cancelled · working copy unchanged');},undefined,'wide'));
 controls.append(button('Apply verified movement',()=>guard(()=>{const plan=requireMotionDraft();cancelCoordinatedPreview();update('Verified coordinated movement',s=>{s.articulation=clone(plan.next.articulation)},false);if(motionDigest(working)!==plan.evidence.afterHash)throw Error('Applied state differs');motionReceipt={...plan.evidence,status:plan.evidence.beforeHash===plan.evidence.afterHash?'NO_CHANGE':'APPLIED_DIGITAL'};motionDraft=null;summary.textContent='Applied · freeze moment to preserve the result';say('Coordinated movement applied · original master retained');}),undefined,'wide'));
 controls.append(button('Inspect motion evidence',()=>guard(()=>{const e=motionDraft?.evidence||motionReceipt;if(!e)throw Error('No verified trajectory');inspect('Coordinated motion evidence',e);}),undefined,'wide'));
 const imported=el('input');imported.type='file';imported.accept='.json,application/json';imported.hidden=true;imported.onchange=async()=>{try{const f=imported.files[0];if(!f)return;if(f.size>200000)throw Error('Motion evidence too large');const before=motionDigest(working),raw=await f.text();if(before!==motionDigest(working))throw Error('Starting state changed during import');const plan=replayMotionEvidence(working,JSON.parse(raw));cancelCoordinatedPreview();motionTarget=clone(plan.evidence.targets);motionDraft=plan;renderControls();say('Motion evidence independently replayed · no change applied');}catch(e){say('Held: '+e.message);}finally{imported.value='';}};controls.append(imported);controls.append(button('Reopen motion evidence',()=>imported.click(),undefined,'wide'));
 controls.append(button('Export motion evidence',()=>guard(()=>{const e=motionDraft?.evidence||motionReceipt;if(!e)throw Error('No verified trajectory');downloadJSON('AG001-Coordinated-Motion.json',e);}),undefined,'wide'));
 controls.append(el('p','Checks reach, route availability, target error, bone lengths and maximum angular step. Does not calculate collisions, gravity, torque or physical hardware safety. Preview is not a saved change.','sub'));
}
function motionSummary(plan){const e=plan.evidence;return e.steps+' verified steps · '+e.angularTravel+'° total angular travel · target errors '+e.errors.left.toFixed(4)+' / '+e.errors.right.toFixed(4)+' model units';}
