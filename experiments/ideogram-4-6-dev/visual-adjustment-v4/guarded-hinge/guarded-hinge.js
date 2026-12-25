/* Local digital command receiver. No physical or production execution authority. */
function prepareGuardedHinge(before, signal, gain) {
  if (!Number.isInteger(signal) || signal < 0 || signal > 90 || ![.5,1,1.5,2].includes(gain)) throw Error('Invalid hinge input');
  check(before);
  const lane=before.circuit.signals.A;
  if(lane.from!=='S1'||lane.to!=='S4') throw Error('Hinge requires S1 to S4 on lane A');
  const observed=localObservation(before), verified=verifyDigital(observed.observation), path=observed.observation.observations.routes.A.path;
  if(!path||!verified.A.matched) throw Error('Hinge held: lane A has no verified route');
  const angle=AGJoint.product(signal,gain);
  if(angle!==signal*gain||!Number.isInteger(angle)||angle<0||angle>90) throw Error('Hinge refuses noninteger or out-of-range result');
  const next=clone(before); next.focus=AGJoint.JOINT; next.articulation[AGJoint.JOINT].bend=angle; check(next);
  const prior=metrics(before), after=metrics(next), a=prior.geometry.pose,b=after.geometry.pose;
  // Independently predict the wrist: undo sweep, apply bend delta, restore sweep.
  const pivot=a.left_elbow,[x,y,z]=a.left_wrist.map((v,i)=>v-pivot[i]);
  const s=before.articulation.left_elbow.sweep*Math.PI/180,d=(angle-before.articulation.left_elbow.bend)*Math.PI/180;
  const u=x*Math.cos(s)+y*Math.sin(s),v=-x*Math.sin(s)+y*Math.cos(s),w=v*Math.cos(d)-z*Math.sin(d),q=v*Math.sin(d)+z*Math.cos(d);
  const expected=[pivot[0]+u*Math.cos(s)-w*Math.sin(s),pivot[1]+u*Math.sin(s)+w*Math.cos(s),pivot[2]+q];
  const wristError=Math.hypot(...b.left_wrist.map((v,i)=>v-expected[i]));
  if(!after.finite||!after.original||after.error>1e-8||wristError>1e-8||after.faces!==prior.faces||Object.keys(a).some(k=>k!=='left_wrist'&&Math.hypot(...a[k].map((v,i)=>v-b[k][i]))>1e-8)) throw Error('Hinge geometry verification failed');
  const readback=localObservation(next),replay=verifyDigital(readback.observation);
  if(JSON.stringify(readback.observation.observations.routes.A.path)!==JSON.stringify(path)||!replay.A.matched) throw Error('Hinge route changed during verification');
  return {next,evidence:{schema:'creation.guarded-hinge/v1',scope:'local digital model',subject:'AG-001',joint:AGJoint.JOINT,signal,gain,angle,previousBend:before.articulation.left_elbow.bend,route:path,independentHops:verified.A.hops,matrixKey:readback.key.key,geometry:{expectedWrist:expected,actualWrist:b.left_wrist,wristError,maxBoneError:after.error,faces:after.faces,calculation:after.calc},beforeHash:observed.payload.settingHash,afterHash:readback.payload.settingHash,executionAuthorized:false,hardwareAttested:false}};
}
let lastGuardedHinge=null;
function applyGuardedHinge(signal,gain) {
  lastGuardedHinge=null;
  return guard(()=>{
    const plan=prepareGuardedHinge(working,signal,gain),changed=JSON.stringify(working)!==JSON.stringify(plan.next);
    if(changed) update('Verified routed hinge',s=>{s.focus=plan.next.focus;s.articulation[AGJoint.JOINT].bend=plan.next.articulation[AGJoint.JOINT].bend},false);
    if(O.digestText(JSON.stringify(working))!==plan.evidence.afterHash) throw Error('Hinge result was not applied');
    lastGuardedHinge={...plan.evidence,status:changed?'APPLIED_DIGITAL':'NO_CHANGE'};
    say((changed?'Verified hinge applied: ':'Verified hinge unchanged: ')+plan.evidence.angle+'° · '+plan.evidence.route.join(' → '));
    return true;
  });
}
