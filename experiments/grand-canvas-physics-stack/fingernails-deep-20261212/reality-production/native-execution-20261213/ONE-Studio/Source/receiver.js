/* Additive receiver for the existing ONE Studio evidence ledger. No engine dispatch. */
(()=>{
'use strict';
const scope='Actual Blender Cycles process on this Linux CPU workspace; received files and local run measurements. Target Mac/DGX, physical accuracy, independent SAH and visual acceptance remain unverified.';
const schema='one-studio.native-engine-evidence/v1', maxBytes=128*1024*1024;
const commonRequired=['operator','project','engine-receipt','execution','runtime'];
const oidnRoles=['oidn-operator','oidn-source','oidn-extraction','oidn-record-0','oidn-record-1','oidn-record-2','oidn-image-0','oidn-image-1','oidn-image-2'];
const allowed=new Set([...commonRequired,'asset','image','source-project','trajectory','reference','provenance','operator-original','log','project-readback','measurements','cloth-frames','sanity','comparison','control-receipt','control-cloth-frames','comparison-driven-receipt','render-0','render-1','render-2',...oidnRoles]);
const $n=id=>document.getElementById(id);
const plain=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const fail=m=>{throw Error(m)};
const hash=b=>digest(b);
const decoder=new TextDecoder('utf-8',{fatal:true});
let received=null, serial=0, previewURL=null, frameSerial=0;
function status(message,state=''){ $n('native-status').textContent=message;$n('native-status').dataset.state=state; }
function sourceJSON(bytes){try{return JSON.parse(decoder.decode(bytes))}catch{fail('A required JSON source cannot be read.')}}
function decode64(s){
  if(typeof s!=='string'||s.length>Math.ceil(maxBytes*4/3)+4||!s.length||s.length%4!==0||!/^[A-Za-z0-9+/]*={0,2}$/.test(s))fail('Invalid encoded file.');
  const raw=atob(s),out=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)out[i]=raw.charCodeAt(i);return out;
}
function finite(x){return typeof x==='number'&&Number.isFinite(x)&&x>=0}
function arg(command,key){const i=command.indexOf(key);return i>=0?command[i+1]:null}
function basename(s){return String(s).split(/[\\/]/).pop()}
function pngSize(b){
  if(b.length<33||![137,80,78,71,13,10,26,10].every((v,i)=>b[i]===v)||decoder.decode(b.slice(12,16))!=='IHDR')fail('The image is not a PNG.');
  const v=new DataView(b.buffer,b.byteOffset,b.byteLength),w=v.getUint32(16),h=v.getUint32(20);
  if(!w||!h||w*h>16e6)fail('Image dimensions exceed the original laboratory limit.');return [w,h];
}
async function verify(bundle){
  if(!plain(bundle)||bundle.schema!==schema||!['blender-cycles-cpu-still','blender-bullet-gravity','blender-native-window'].includes(bundle.kind))fail('This receiver accepts the admitted native Cycles, gravity and window evidence formats.');
  const required=[...commonRequired,...(bundle.kind==='blender-bullet-gravity'?['source-project','trajectory','reference','log']:bundle.kind==='blender-native-window'?['source-project','measurements','cloth-frames','sanity','comparison','control-receipt','control-cloth-frames','comparison-driven-receipt','render-0','render-1','render-2']:['asset','image'])];
  if(!Array.isArray(bundle.files)||bundle.files.length<7||bundle.files.length>32)fail('Required original files are missing.');
  const byRole=new Map();let total=0;
  for(const f of bundle.files){
    if(!plain(f)||!allowed.has(f.role)||byRole.has(f.role))fail('Unexpected or repeated evidence role.');
    if(typeof f.name!=='string'||!/^[A-Za-z0-9][A-Za-z0-9_.-]{0,160}$/.test(f.name))fail('Invalid filename.');
    if(!Number.isInteger(f.bytes)||f.bytes<1||f.bytes>maxBytes||!(/^[a-f0-9]{64}$/.test(f.sha256)))fail('Invalid file size or fingerprint.');
    total+=f.bytes;if(total>maxBytes)fail('Evidence bundle exceeds 128 MiB.');
    const bytes=decode64(f.base64);if(bytes.length!==f.bytes)fail('File length mismatch: '+f.name);
    if(await hash(bytes)!==f.sha256)fail('File fingerprint mismatch: '+f.name);
    byRole.set(f.role,{...f,data:bytes});
  }
  for(const role of required)if(!byRole.has(role))fail('Missing original '+role+'.');
  const get=r=>byRole.get(r), receipt=sourceJSON(get('engine-receipt').data), execution=sourceJSON(get('execution').data),runtime=sourceJSON(get('runtime').data);
  if(bundle.kind==='blender-bullet-gravity')return verifyGravity(bundle,byRole,receipt,execution,runtime);
  if(bundle.kind==='blender-native-window'){const result=await verifyWindow(bundle,byRole,receipt,execution,runtime);if(oidnRoles.some(r=>byRole.has(r)))await attachOIDN(result);return result;}
  if(receipt.schema!=='ag.cinematic.production-witness/v1'||receipt.device!=='CPU'||receipt.mode!=='still'||receipt.frameCount!==1)fail('Engine receipt is outside this receiver’s admitted scope.');
  if(receipt.visualAcceptance!==false||receipt.dispatch_authorized!==false)fail('Receipt claims acceptance or execution authority this receiver cannot grant.');
  if(receipt.sourceAssetSha256!==get('asset').sha256||receipt.receiverSha256!==get('operator').sha256||receipt.sceneSha256!==get('project').sha256)fail('The engine receipt does not bind these exact inputs and project.');
  if(!Array.isArray(receipt.frames)||receipt.frames.length!==1||receipt.frames[0].sha256!==get('image').sha256||receipt.frames[0].name!==get('image').name)fail('The engine receipt does not bind this exact image.');
  if(decoder.decode(get('asset').data.slice(0,4))!=='glTF'||decoder.decode(get('project').data.slice(0,7))!=='BLENDER')fail('Original GLB asset and native Blender project are required.');
  decoder.decode(get('operator').data);
  const dimensions=pngSize(get('image').data),settings=receipt.renderSettings;
  if(!plain(settings)||settings.width!==dimensions[0]||settings.height!==dimensions[1]||!Number.isInteger(settings.samples)||settings.samples<1||!Number.isInteger(settings.threads)||settings.threads<1)fail('Image dimensions or run settings disagree with the recorded run.');
  const command=execution.command;
  if(execution.returnCode!==0||!Array.isArray(command)||!command.every(x=>typeof x==='string')||!command.includes('--background')||arg(command,'--device')!=='CPU'||basename(arg(command,'--python'))!==get('operator').name)fail('A successful matching native CPU process record is required.');
  if(Number(arg(command,'--width'))!==settings.width||Number(arg(command,'--samples'))!==settings.samples||Number(arg(command,'--threads'))!==settings.threads)fail('Process command and render settings disagree.');
  if(!finite(execution.wallSeconds)||!finite(execution.childUserSeconds)||!finite(execution.childSystemSeconds)||!finite(execution.childMaxResidentKiB))fail('Recorded process measurements are incomplete.');
  if(!Number.isFinite(Date.parse(execution.startedAt))||!Number.isFinite(Date.parse(execution.finishedAt))||Date.parse(execution.finishedAt)<Date.parse(execution.startedAt))fail('Recorded run times are invalid.');
  if(typeof runtime.host!=='string'||!runtime.host.startsWith('Linux-')||runtime.blender!==receipt.blender||runtime.cycles_available!==true||!runtime.devices?.some(d=>d.type==='CPU'))fail('The recorded runtime does not identify this Linux CPU Blender run.');
  const runId=await hash(new TextEncoder().encode([get('engine-receipt').sha256,get('execution').sha256,get('project').sha256].join(':')));
  if(bundle.runId!==runId)fail('Run identity does not match its source records.');
  const files=[...byRole.values()].map(({data,base64,...f})=>f);
  const record={schema:'one-studio.native-engine-received/v1',experiment:'native-engine',title:'Blender Cycles · received native CPU still',run_id:runId,scope,
    evidence_kind:'received-native-process-evidence',engine:'Blender Cycles',engine_version:receipt.blender,host:runtime.host,device:'CPU',
    sources:{files,engine_receipt:receipt,execution,runtime},result:{image_sha256:get('image').sha256,project_sha256:get('project').sha256,width:dimensions[0],height:dimensions[1],
      wall_seconds:execution.wallSeconds,child_user_seconds:execution.childUserSeconds,child_system_seconds:execution.childSystemSeconds,peak_resident_kib:execution.childMaxResidentKiB},
    qualification:{operational_evidence_received:true,engine_invoked_by_this_browser:false,independent_sah_measurement:false,target_device_experienced:false,physical_accuracy_qualified:false,visual_acceptance:false},
    byte_verification:'All received file bytes match the hashes in this package. This check is not an independent witness of the original process.',dispatch_authorized:false};
  return {bundle,record,byRole};
}
async function verifyGravity(bundle,byRole,receipt,execution,runtime){
  const get=r=>byRole.get(r),reference=sourceJSON(get('reference').data),rows=sourceJSON(get('trajectory').data);
  if(receipt.schema!=='dream-machine.native-gravity-reference/v1'||receipt.host?.system!=='Linux'||receipt.host?.machine!=='x86_64')fail('A matching native room gravity receipt is required.');
  if(receipt.source_sha256!==get('source-project').sha256||receipt.script_sha256!==get('operator').sha256)fail('Gravity input and operator fingerprints disagree.');
  if(JSON.stringify(reference)!==JSON.stringify(receipt.reference))fail('Predeclared reference and producer receipt disagree.');
  // This admitted schema is the exact one-metre vacuum drop, with a 0.54 m
  // support surface and 0.105 m sphere radius recorded by the received script.
  const g=9.80665,height=1,base=.54+.105,margin=.0005;
  const close=(a,b)=>typeof a==='number'&&Number.isFinite(a)&&Math.abs(a-b)<=1e-9;
  if(reference.drop_height_m!==height||reference.gravity_m_s2!==g||!close(reference.expected_contact_s,Math.sqrt(2*height/g))||!close(reference.expected_inbound_speed_m_s,Math.sqrt(2*g*height))||reference.contact_time_relative_error_max!==.01||reference.inbound_speed_relative_error_max!==.01||reference.maximum_penetration_m!==.002||reference.settled_centre_error_m!==.002)fail('Gravity reference is outside the admitted one-metre experiment.');
  const fps=receipt.fps;
  if(!Number.isInteger(fps)||fps<60||fps>1000||receipt.substeps_per_frame!==5||!Array.isArray(rows)||rows.length!==2*fps+1)fail('The full two-second gravity trajectory is required.');
  for(let i=0;i<rows.length;i++){const r=rows[i];if(!plain(r)||r.frame!==i+1||!close(r.time_s,i/fps)||!Number.isFinite(r.centre_z_m)||Math.abs(r.centre_z_m)>10000)fail('Trajectory samples or time spacing are invalid.');}
  if(Math.abs(rows[0].centre_z_m-(base+height))>1e-6)fail('Trajectory does not begin at the declared drop height.');
  const contact=rows.findIndex(r=>r.centre_z_m<=base+margin);if(contact<2)fail('A valid post-release contact sample is missing.');
  const precontactSpeed=(rows[contact-2].centre_z_m-rows[contact-1].centre_z_m)*fps;
  const midpoint=(rows[contact-1].time_s+rows[contact-2].time_s)/2;
  const extrapolated=precontactSpeed+g*(reference.expected_contact_s-midpoint);
  const measured={contact_time_s:rows[contact].time_s,contact_time_uncertainty_s:1/fps,precontact_speed_m_s:precontactSpeed,precontact_midpoint_s:midpoint,
    gravity_extrapolated_inbound_speed_m_s:extrapolated,contact_time_relative_error:Math.abs(rows[contact].time_s-reference.expected_contact_s)/reference.expected_contact_s,
    inbound_speed_relative_error:Math.abs(extrapolated-reference.expected_inbound_speed_m_s)/reference.expected_inbound_speed_m_s,
    maximum_penetration_m:Math.max(0,base-Math.min(...rows.map(r=>r.centre_z_m))),settled_centre_error_m:Math.abs(rows.at(-1).centre_z_m-base)};
  for(const [k,v]of Object.entries(measured))if(!close(receipt.measured?.[k],v))fail('Received trajectory does not reproduce '+k+'.');
  if(!finite(receipt.measured.simulation_seconds))fail('Simulation duration was not recorded.');
  const checks={contact_time:measured.contact_time_relative_error<=.01,inbound_speed:measured.inbound_speed_relative_error<=.01,penetration:measured.maximum_penetration_m<=.002,settled_centre:measured.settled_centre_error_m<=.002};
  const passed=Object.values(checks).every(Boolean);
  if(Object.keys(checks).some(k=>receipt.checks?.[k]!==checks[k])||receipt.pass!==passed)fail('Producer checks do not agree with trajectory replay.');
  const command=execution.command;
  if(!Array.isArray(command)||!command.every(x=>typeof x==='string')||!(command.includes('-b')||command.includes('--background'))||basename(arg(command,'--python'))!==get('operator').name||Number(arg(command,'--fps'))!==fps||execution.returnCode!==(passed?0:1))fail('Matching native gravity execution record is required.');
  if(!command.some(x=>basename(x)===get('source-project').name)||!finite(execution.wallSeconds)||!finite(execution.childMaxResidentKiB)||!Number.isFinite(Date.parse(execution.startedAt))||!Number.isFinite(Date.parse(execution.finishedAt))||Date.parse(execution.finishedAt)<Date.parse(execution.startedAt))fail('Gravity process source or measurement record is incomplete.');
  if(typeof runtime.host!=='string'||!runtime.host.startsWith('Linux-')||receipt.engine!=='Blender '+runtime.blender+' original rigid body (Bullet)')fail('Gravity runtime and engine version disagree.');
  const runId=await hash(new TextEncoder().encode([get('engine-receipt').sha256,get('execution').sha256,get('project').sha256].join(':')));
  if(bundle.runId!==runId)fail('Run identity does not match its source records.');
  const record={schema:'one-studio.native-engine-received/v1',experiment:'native-engine',title:'Room gravity and contact · received native specimen',run_id:runId,
    scope:'Original Blender/Bullet one-metre vacuum drop on this Linux CPU. The receiver recomputes the declared comparisons from actual trajectory samples. This is a bounded specimen; whole-room, material, target-device and independent SAH qualification remain unverified.',
    evidence_kind:'received-native-physics-evidence',engine:'Blender Bullet',engine_version:runtime.blender,host:runtime.host,device:'CPU',
    sources:{files:[...byRole.values()].map(({data,base64,...f})=>f),engine_receipt:receipt,execution,runtime,predeclared_reference:reference},
    result:{trajectory_sha256:get('trajectory').sha256,project_sha256:get('project').sha256,sample_count:rows.length,fps,wall_seconds:execution.wallSeconds,peak_resident_kib:execution.childMaxResidentKiB,
      measured:receipt.measured,receiver_recomputed:measured,checks,reference_passed:passed,speed_method:'Gravity-extrapolated from the last fully precontact finite-difference midpoint; not a raw observed impact velocity.'},
    qualification:{operational_evidence_received:true,declared_specimen_replayed:passed,engine_invoked_by_this_browser:false,independent_sah_measurement:false,target_device_experienced:false,physical_accuracy_qualified:false,visual_acceptance:false},
    byte_verification:'All received files match this package. Original input and script hashes also match the producer receipt; numerical output is replayed from its recorded trajectory. This is not independent testimony of the native process.',dispatch_authorized:false};
  return {bundle,record,byRole,trajectory:rows};
}
async function verifyWindow(bundle,byRole,receipt,execution,runtime){
  const get=r=>byRole.get(r),read=r=>sourceJSON(get(r).data),rows=read('measurements'),geometry=read('cloth-frames'),sanity=read('sanity'),comparison=read('comparison'),control=read('control-receipt'),controlGeometry=read('control-cloth-frames'),compared=read('comparison-driven-receipt');
  const near=(a,b,t=1e-8)=>typeof a==='number'&&Number.isFinite(a)&&Math.abs(a-b)<=t;
  if(receipt.schema!=='dream-machine.native-window-run/v1'||receipt.host?.system!=='Linux'||receipt.host?.machine!=='x86_64'||receipt.engine?.name!=='Blender'||receipt.engine.renderer!=='Cycles'||receipt.engine.device!=='CPU'||receipt.maximum_qualification_level!==2)fail('A matching bounded native window receipt is required.');
  if(receipt.source?.sha256!==get('source-project').sha256||receipt.program?.sha256!==get('operator').sha256)fail('Native window source or program fingerprint disagrees.');
  for(const role of ['project','measurements','cloth-frames','sanity','operator'])if(receipt.outputs?.[get(role).name]!==get(role).sha256)fail('Native window receipt does not bind '+get(role).name+'.');
  if(JSON.stringify(receipt.numerical_sanity)!==JSON.stringify(sanity)||sanity.state!=='PASS'||!Object.values(sanity.checks||{}).every(v=>v===true))fail('The received numerical-sanity report is not the admitted passing producer report.');
  const physics=receipt.physics;
  if(!plain(physics)||physics.fps!==24||physics.frames!==240||physics.rigid_body_wind_weight!==0||physics.field_id!=='room-window-prescribed-field-001'||!finite(physics.strength_native_units)||physics.strength_native_units<=0||JSON.stringify(physics.shared_field_receivers)!==JSON.stringify(['Native curtain','Native loose paper']))fail('Window field, independent brass or shared cloth receiver contract disagrees.');
  if(!Array.isArray(rows)||rows.length!==240)fail('All 240 native window measurements are required.');
  const names=['Native curtain','Native loose paper'];
  for(let i=0;i<rows.length;i++){
    const row=rows[i];if(row.frame!==i+1||!near(row.time_s,i/24)||!finite(row.opening_fraction)||row.opening_fraction>1||!near(row.field_strength,row.opening_fraction*physics.strength_native_units,1e-5)||!near(row.hinge_rad,-Math.PI/3*row.opening_fraction,1e-6))fail('Window position, field and native frame sequence disagree.');
    for(const name of names){const v=row[name];if(!plain(v)||!['max_displacement_m','max_pin_displacement_m','max_collider_penetration_m','edge_length_ratio_min','edge_length_ratio_max'].every(k=>finite(v[k]))||!finite(v.minimum_z_m))fail('A cloth measurement is incomplete.');}
  }
  if(rows[0].opening_fraction!==0||rows[119].opening_fraction!==1||rows.at(-1).opening_fraction!==0)fail('Recorded frames do not contain the required closed/open/closed window sequence.');
  for(const name of names){
    const observed=sanity.observed?.[name],summary={max_displacement_m:Math.max(...rows.map(r=>r[name].max_displacement_m)),min_edge_ratio:Math.min(...rows.map(r=>r[name].edge_length_ratio_min)),max_edge_ratio:Math.max(...rows.map(r=>r[name].edge_length_ratio_max)),max_pin_displacement_m:Math.max(...rows.map(r=>r[name].max_pin_displacement_m)),max_collider_penetration_m:Math.max(...rows.map(r=>r[name].max_collider_penetration_m)),final_displacement_m:rows.at(-1)[name].max_displacement_m};
    for(const [key,value]of Object.entries(summary))if(!near(observed?.[key],value))fail('Cloth summary does not reproduce '+name+' '+key+'.');
    if(summary.min_edge_ratio<.95||summary.max_edge_ratio>1.05||summary.max_pin_displacement_m>1e-5||summary.max_collider_penetration_m>.001)fail('Recorded cloth state violates its declared sanity bounds.');
  }
  const replayedSanity={
    curtain_pins_under_10_micrometres:Math.max(...rows.map(r=>r['Native curtain'].max_pin_displacement_m))<1e-5,
    edges_within_five_percent_of_rest:rows.every(r=>names.every(n=>r[n].edge_length_ratio_min>=.95&&r[n].edge_length_ratio_max<=1.05)),
    collider_vertex_penetration_under_one_mm:rows.every(r=>names.every(n=>r[n].max_collider_penetration_m<.001)),
    closed_start_curtain_drift_under_two_mm:rows.filter(r=>r.frame<=24).every(r=>r['Native curtain'].max_displacement_m<.002),
    curtain_bottom_stays_below_one_metre:rows.every(r=>r['Native curtain'].minimum_z_m<1),
    independent_brass_reference_stays_on_table:rows.filter(r=>r.frame>=24).every(r=>Array.isArray(r.brass_centre_m)&&r.brass_centre_m.length===3&&r.brass_centre_m.every(Number.isFinite)&&Math.hypot(...r.brass_centre_m.map((x,i)=>x-[.31,-.73,.645][i]))<.001)
  };
  if(Object.keys(sanity.checks).length!==Object.keys(replayedSanity).length||Object.entries(replayedSanity).some(([k,v])=>v!==true||sanity.checks[k]!==v))fail('The six declared numerical sanity checks do not reproduce.');
  if(comparison.schema!=='dream-machine.matched-native-wind-check/v1'||comparison.construction_program_sha256!==get('operator').sha256||comparison.source_blend_sha256!==get('source-project').sha256||comparison.rigid_body_excluded_from_native_wind!==true||comparison.physical_accuracy_qualified!==false||comparison.frames!==240||comparison.quality!==physics.quality)fail('Matched zero-force comparison is not for this source and operator.');
  if(!Object.values(comparison.input_receipt_sha256||{}).includes(get('control-receipt').sha256)||!Object.values(comparison.input_receipt_sha256||{}).includes(get('comparison-driven-receipt').sha256))fail('Matched comparison does not bind its exact control and driven receipts.');
  for(const r of [control,compared])if(r.schema!=='dream-machine.native-window-run/v1'||r.source?.sha256!==get('source-project').sha256||r.program?.sha256!==get('operator').sha256||r.physics?.rigid_body_wind_weight!==0||r.physics?.quality!==physics.quality)fail('Control and driven construction differ.');
  if(JSON.stringify({...control.physics,strength_native_units:physics.strength_native_units})!==JSON.stringify(physics)||JSON.stringify(compared.physics)!==JSON.stringify(physics)||JSON.stringify(comparison.native_strengths)!==JSON.stringify([0,physics.strength_native_units]))fail('Control and driven physical settings differ beyond the declared field strength.');
  if(control.physics.strength_native_units!==0||compared.physics.strength_native_units!==physics.strength_native_units||control.outputs?.[get('control-cloth-frames').name]!==get('control-cloth-frames').sha256||compared.outputs?.[get('cloth-frames').name]!==get('cloth-frames').sha256)fail('Native geometry does not match the exact zero/driven comparison.');
  if(geometry.schema!=='dream-machine.native-cloth-evidence/v1'||controlGeometry.schema!==geometry.schema||geometry.fps!==24||controlGeometry.fps!==24||geometry.field_id!==physics.field_id||controlGeometry.field_id!==physics.field_id||JSON.stringify(geometry.objects)!==JSON.stringify(controlGeometry.objects)||geometry.frames?.length!==controlGeometry.frames?.length||geometry.frames.length<3||geometry.frames.length>240)fail('Matched native geometry frames or topology disagree.');
  const comparisonReplay={};
  for(const name of names){
    const frameResults=[];
    for(let i=0;i<geometry.frames.length;i++){
      const a=geometry.frames[i],b=controlGeometry.frames[i],vs=a.objects?.[name],ws=b.objects?.[name];
      if(a.frame!==b.frame||!Number.isInteger(a.frame)||a.frame<1||a.frame>240||i>0&&a.frame<=geometry.frames[i-1].frame||!Array.isArray(vs)||!Array.isArray(ws)||vs.length>100000||vs.length!==ws.length||vs.length!==geometry.objects[name].vertex_count)fail('Matched cloth vertices or frame identity disagree.');
      let peak=0,sum=0;
      for(let j=0;j<vs.length;j++){if(vs[j].length!==3||ws[j].length!==3||![...vs[j],...ws[j]].every(Number.isFinite))fail('Nonfinite native cloth vertex.');const d=Math.hypot(...vs[j].map((x,k)=>x-ws[j][k]));peak=Math.max(peak,d);sum+=d*d}
      frameResults.push({frame:a.frame,max_difference_m:peak,rms_difference_m:Math.sqrt(sum/vs.length)});
    }
    const expected=comparison.matched_objects?.[name],peak=Math.max(...frameResults.map(x=>x.max_difference_m));
    if(!near(expected?.peak_max_difference_m,peak))fail('Matched peak displacement does not reproduce.');
    for(const key of ['open_frame_121','after_close_frame_240']){const e=expected?.[key],r=frameResults.find(x=>x.frame===e?.frame);if(!r||!near(e.max_difference_m,r.max_difference_m)||!near(e.rms_difference_m,r.rms_difference_m))fail('Matched frame displacement does not reproduce.');}
    comparisonReplay[name]={peak_max_difference_m:peak,open_frame_121:frameResults.find(x=>x.frame===121),after_close_frame_240:frameResults.find(x=>x.frame===240)};
  }
  const command=execution.command;
  if(execution.returnCode!==0||!Array.isArray(command)||!command.every(x=>typeof x==='string')||!(command.includes('-b')||command.includes('--background'))||basename(arg(command,'--python'))!==receipt.program.file||!finite(execution.wallSeconds)||!finite(execution.childMaxResidentKiB)||!Number.isFinite(Date.parse(execution.startedAt))||!Number.isFinite(Date.parse(execution.finishedAt))||Date.parse(execution.finishedAt)<Date.parse(execution.startedAt))fail('Successful native window process measurements are required.');
  if(typeof runtime.host!=='string'||!runtime.host.startsWith('Linux-')||runtime.blender!==receipt.engine.version||runtime.cycles_available!==true||!runtime.devices?.some(d=>d.type==='CPU'))fail('Native window runtime version disagrees.');
  if(!Array.isArray(receipt.renders)||receipt.renders.length!==3)fail('All three original Cycles window frames are required.');
  const renders=receipt.renders.map((r,i)=>{const f=get('render-'+i);if(r.sha256!==f.sha256||r.file!==f.name||!Number.isInteger(r.frame)||r.frame<1||r.frame>240||!finite(r.seconds))fail('Native window render fingerprint or frame identity disagrees.');const [width,height]=pngSize(f.data);return {...r,role:f.role,width,height,opening_fraction:rows[r.frame-1].opening_fraction};});
  if(new Set(renders.map(r=>r.frame)).size!==3||!renders.some(r=>r.frame===1)||!renders.some(r=>r.frame===120)||!renders.some(r=>r.frame===240))fail('Native closed/open/return render set is incomplete.');
  const runId=await hash(new TextEncoder().encode([get('engine-receipt').sha256,get('execution').sha256,get('project').sha256].join(':')));if(bundle.runId!==runId)fail('Run identity does not match its source records.');
  const record={schema:'one-studio.native-engine-received/v1',experiment:'native-engine',title:'Window, curtain and paper · received native experiment',run_id:runId,
    scope:'Original Blender cloth and Cycles driven by one prescribed window-linked field. Matched native geometry is compared with its exact zero-force control. This is a one-way native field, not CFD, measured air speed or live browser physics.',
    evidence_kind:'received-native-window-evidence',engine:'Blender cloth and Cycles',engine_version:receipt.engine.version,host:runtime.host,device:'CPU',
    sources:{files:[...byRole.values()].map(({data,base64,...f})=>f),engine_receipt:receipt,execution,runtime,matched_comparison:comparison,numerical_sanity:sanity},
    result:{project_sha256:get('project').sha256,measurements_sha256:get('measurements').sha256,cloth_frames_sha256:get('cloth-frames').sha256,frames:240,sampled_geometry_frames:geometry.frames.length,wall_seconds:execution.wallSeconds,peak_resident_kib:execution.childMaxResidentKiB,
      renders,matched_displacement:comparisonReplay,total_recorded_displacement:sanity.observed,receiver_recomputed_sanity:replayedSanity,field_strength_native_units:physics.strength_native_units,rigid_body_wind_weight:0,native_replay:receipt.native_replay},
    qualification:{operational_evidence_received:true,matched_geometry_comparison_replayed:true,engine_invoked_by_this_browser:false,independent_sah_measurement:false,target_device_experienced:false,physical_accuracy_qualified:false,visual_acceptance:false,cfd:false,measured_wind_speed:false,two_way_fluid_coupling:false},
    byte_verification:'Every received output matches the producer receipt. Matched displacement is recomputed from the exact native zero/driven vertex arrays. Producer collision and edge diagnostics remain numerical sanity, not physical material validation.',dispatch_authorized:false};
  return {bundle,record,byRole,windowExperiment:true,renders,measurements:rows};
}
async function attachOIDN(result){
  const get=r=>result.byRole.get(r);for(const role of oidnRoles)if(!get(role))fail('Incomplete OIDN comparison: missing '+role+'.');
  const source=sourceJSON(get('oidn-source').data),extraction=sourceJSON(get('oidn-extraction').data),records=[],frames=[];
  if(source.repository!=='RenderKit/oidn'||source.conclusion!=='success'||source.artifact_name!=='build-cpu-ubuntu-2204'||extraction.schema!=='stackthat.native-dependency.receiving/v1'||extraction.systemInstall!==false||!extraction.identity?.includes(source.revision)||!Array.isArray(extraction.files))fail('OIDN original CPU artifact provenance is incomplete.');
  const operator=get('oidn-operator');
  for(let i=0;i<result.renders.length;i++){
    const raw=result.renders[i],input=get(raw.role),image=get('oidn-image-'+i),r=sourceJSON(get('oidn-record-'+i).data);
    if(r.schema!=='dream-machine.original-oidn-frame/v1'||r.frame!==raw.frame||r.tool?.name!=='Intel Open Image Denoise'||r.tool.version!=='2.5.2'||r.tool.repository!==source.repository||r.tool.revision!==source.revision||r.tool.workflowRun!==source.workflow_run_id||r.tool.artifactId!==source.artifact_id)fail('OIDN frame identity or original build provenance disagrees.');
    if(r.nativeSource?.receiptSha256!==get('engine-receipt').sha256||r.nativeSource.physicsProgramSha256!==get('operator').sha256||r.nativeSource.nativeSamples!==result.record.sources.engine_receipt.engine.samples||r.nativeSource.nativeDenoising!==false)fail('OIDN input is not bound to this exact frozen native run.');
    if(r.input?.sha256!==input.sha256||r.input.bytes!==input.bytes||r.output?.pngSha256!==image.sha256||r.output.pngBytes!==image.bytes||basename(r.output.pngPath)!==image.name||r.wrapperSha256!==operator.sha256)fail('OIDN source, output or operator fingerprint disagrees.');
    const [width,height]=pngSize(image.data);
    if(width!==raw.width||height!==raw.height||r.input.width!==width||r.input.height!==height||r.output.width!==width||r.output.height!==height)fail('OIDN dimensions differ from the original image.');
    const conversion=r.conversion,op=r.operation,command=op?.command;
    if(conversion?.inputPixelRoundtripExact!==true||conversion.alphaPreservedExactly!==true||conversion.colourOnly!==true||!Array.isArray(conversion.auxiliaryGuides)||conversion.auxiliaryGuides.length!==0||conversion.stage!=='display-referred LDR sRGB after native AgX display transform')fail('Only the recorded colour-only LDR conversion is admitted.');
    if(!Array.isArray(command)||!command.every(x=>typeof x==='string')||basename(command[0])!=='oidnDenoise'||arg(command,'--device')!=='cpu'||arg(command,'--filter')!=='RT'||arg(command,'--ldr')!==conversion.inputPfm||!command.includes('--srgb')||arg(command,'--quality')!=='high'||arg(command,'--output')!==r.output.floatPfmPath||command.includes('--hdr')||op.returnCode!==0||op.device!=='CPU'||op.filter!=='RT'||op.ldr!==true||op.srgb!==true||!finite(op.wallSeconds)||!finite(op.childMaxResidentKiB))fail('Successful original OIDN CPU LDR operation is required.');
    if(r.physicsChanged!==false||r.visualAcceptance!==false)fail('Image noise reduction cannot qualify or change the physical experiment.');
    const used=r.tool.loadedRuntimeFiles;
    if(!Array.isArray(used)||used.length<4||!used.some(f=>f.sha256===r.tool.executableSha256&&basename(f.path)==='oidnDenoise'))fail('Actual loaded OIDN runtime fingerprints are required.');
    for(const f of used){const match=extraction.files.find(x=>f.path===extraction.directory+'/'+x.path);if(!match||match.sha256!==f.sha256||match.bytes!==f.bytes)fail('Loaded OIDN component differs from its received original artifact.');}
    records.push(r);frames.push({frame:raw.frame,role:image.role,raw_sha256:input.sha256,png_sha256:image.sha256,width,height,record_sha256:get('oidn-record-'+i).sha256,wall_seconds:op.wallSeconds});
  }
  const postId=await hash(new TextEncoder().encode([...frames.map(f=>f.record_sha256),operator.sha256,get('oidn-source').sha256,get('oidn-extraction').sha256].join(':')));
  result.postprocess={schema:'one-studio.received-oidn-postprocess/v1',run_id:postId,tool:'Intel Open Image Denoise',version:'2.5.2',build_status:'Original upstream CPU CI candidate; not the published 2.5.1 release',stage:'Colour-only display-referred LDR sRGB after the original AgX transform',frames,producer_records:records,source_receiving:source,extraction_receipt:extraction,
    runtime_binary_bytes_included:false,runtime_reexecuted_by_browser:false,runtime_scope:'Loaded component hashes are bound to the producer and extraction records. Original runtime binaries and float PFM files are retained separately for reexecution; this browser package receives the PNG outputs and evidence.',
    physical_source_changed:false,visual_acceptance:false,clean_reference_error_measured:false};
  result.record.postprocess=structuredClone(result.postprocess);
  result.record.title+=' · OIDN comparison available';
  result.record.qualification.postprocess_runtime_reexecuted=false;result.record.qualification.postprocess_binary_bytes_received=false;
  result.postprocessMode='oidn';
}
function plotTrajectory(rows){
  const canvas=$n('native-trajectory'),c=canvas.getContext('2d'),w=canvas.width,h=canvas.height,left=60,right=w-25,top=20,bottom=h-45;
  const X=t=>left+(right-left)*t/2,Y=z=>bottom-(bottom-top)*z/1.1;
  c.fillStyle='#11161b';c.fillRect(0,0,w,h);c.font='14px system-ui';c.strokeStyle='#43515b';c.fillStyle='#c2cbd2';
  for(let i=0;i<=4;i++){let t=i/2;c.beginPath();c.moveTo(X(t),top);c.lineTo(X(t),bottom);c.stroke();c.fillText(t+' s',X(t)-10,h-18)}
  for(let i=0;i<=5;i++){let z=i/5;c.beginPath();c.moveTo(left,Y(z));c.lineTo(right,Y(z));c.stroke();c.fillText(z.toFixed(1)+' m',8,Y(z)+5)}
  c.lineWidth=3;c.strokeStyle='#87bdc5';c.beginPath();rows.forEach((r,i)=>{const x=X(r.time_s),y=Y(r.centre_z_m-.645);i?c.lineTo(x,y):c.moveTo(x,y)});c.stroke();
  c.strokeStyle='#d7b580';c.setLineDash([7,6]);c.beginPath();const end=Math.sqrt(2/9.80665);for(let i=0;i<=100;i++){const t=end*i/100,x=X(t),y=Y(1-.5*9.80665*t*t);i?c.lineTo(x,y):c.moveTo(x,y)}c.stroke();c.setLineDash([]);
}
function clearPreview(){++frameSerial;if(previewURL)URL.revokeObjectURL(previewURL);previewURL=null;received=null;$n('native-result').hidden=true;$n('native-record').disabled=true;}
async function windowFrame(result,frame){
  const enhanced=result.postprocess&&result.postprocessMode==='oidn',post=enhanced?result.postprocess.frames.find(f=>f.frame===frame.frame):null;
  const selection=++frameSerial,turn=serial,f=result.byRole.get(post?post.role:frame.role),url=URL.createObjectURL(new Blob([f.data],{type:'image/png'}));
  const image=$n('native-image');image.src=url;
  try{await image.decode();if(selection!==frameSerial||turn!==serial){URL.revokeObjectURL(url);return}if(image.naturalWidth!==frame.width||image.naturalHeight!==frame.height)fail('Decoded native window frame dimensions disagree.');if(previewURL)URL.revokeObjectURL(previewURL);previewURL=url;result.activeImage=f;result.record.result.selected_frame=frame.frame;
    result.record.result.selected_image_sha256=f.sha256;result.record.result.selected_variant=enhanced?'oidn-ldr-srgb':'raw-cycles';
    $n('native-caption').textContent=(enhanced?'Intel OIDN noise-reduced output of Cycles frame ':'Actual raw Cycles frame ')+frame.frame+' · window '+(frame.opening_fraction===0?'closed':frame.opening_fraction===1?'open':Math.round(frame.opening_fraction*100)+'% open')+'. Completed native output; the physical source remains unchanged.';
    for(const b of $n('native-frame-choices').querySelectorAll('button'))b.setAttribute('aria-pressed',String(Number(b.dataset.frame)===frame.frame));
    $n('native-raw').setAttribute('aria-pressed',String(!enhanced));$n('native-oidn').setAttribute('aria-pressed',String(Boolean(enhanced)));
    $n('native-detail').textContent=JSON.stringify(result.record,null,2);
  }catch(error){URL.revokeObjectURL(url);if(selection===frameSerial&&turn===serial){clearPreview();status('Held · '+error.message,'held')}}
}
async function receive(bundle){
  const turn=++serial;clearPreview();status('Checking every original file and the recorded native run…');
  try{
    const result=await verify(bundle);if(turn!==serial)return false;
    const windowed=Boolean(result.windowExperiment),output=result.byRole.get('image'),image=$n('native-image');
    if(output){previewURL=URL.createObjectURL(new Blob([output.data],{type:'image/png'}));image.src=previewURL;await image.decode();if(turn!==serial)return false;if(image.naturalWidth!==result.record.result.width||image.naturalHeight!==result.record.result.height)fail('Decoded image dimensions disagree with the receipt.');}
    received=result;$n('native-result').hidden=false;$n('native-record').disabled=journal.some(r=>r.run_id===result.record.run_id);
    const e=result.record, r=e.result, physics=Boolean(result.trajectory),facts=windowed?[['Blender '+e.engine_version,'Original cloth and Cycles'],[r.wall_seconds.toFixed(3)+' s','Recorded process wall time'],[(r.matched_displacement['Native curtain'].peak_max_difference_m*100).toFixed(2)+' cm','Peak curtain difference from zero-force control'],[(r.matched_displacement['Native loose paper'].peak_max_difference_m*1000).toFixed(2)+' mm','Peak paper difference from zero-force control']]:physics?[['Blender '+e.engine_version,'Original Bullet solver'],[r.wall_seconds.toFixed(3)+' s','Recorded process wall time'],[r.measured.contact_time_s.toFixed(6)+' s','First near-surface contact sample'],[(r.measured.contact_time_relative_error*100).toFixed(3)+'%','Contact time error against reference']]:[['Blender '+e.engine_version,'Cycles renderer'],['Linux · CPU','Actual process environment'],[r.width+' × '+r.height,'Received image pixels'],[r.wall_seconds.toFixed(3)+' s','Recorded process wall time']];
    image.closest('figure').hidden=physics;$n('native-trajectory-figure').hidden=!physics;$n('native-measure').hidden=physics;if(physics)plotTrajectory(result.trajectory);
    $n('native-frame-choices').hidden=!windowed;$n('native-frame-choices').replaceChildren();
    $n('native-postprocess-choices').hidden=!result.postprocess;$n('native-postprocess-note').hidden=!result.postprocess;
    if(result.postprocess)$n('native-postprocess-note').textContent='Optional original Intel OIDN CPU noise reduction · CI build 2.5.2. It processes the recorded display-colour image without invented normal or albedo guides. It can change fine detail; this does not establish physical or visual accuracy. Raw Cycles files remain available. Runtime binaries stay in the separate received dependency package.';
    $n('native-facts').replaceChildren(...facts.map(([value,label])=>{const d=mk('div');d.append(mk('strong',value),mk('span',label));return d}));
    $n('native-caption').textContent=output?'The actual '+output.name+' produced by this run. The original engineering geometry is retained.':'';
    $n('native-boundary').textContent=windowed?'One window-controlled native force field drives the original cloth solver for the curtain and paper. The figures compare sampled native positions with the exact zero-force control. The brass gravity reference is excluded from this field. This is one-way forcing, not CFD or measured wind speed. The project has unbaked caches: reopen by recomputing consecutive frames, as its receipt explains. Mac/DGX, independent SAH and physical material qualification remain unverified.':physics?'The original rigid-body solver produced these '+r.sample_count+' samples. All four declared comparisons '+(r.reference_passed?'pass':'do not pass')+' when replayed here. The impact-speed estimate is gravity-extrapolated from precontact samples. This one specimen does not qualify the whole room, real materials, your Mac/DGX or independent SAH.':'This run operated the real Cycles renderer on a Linux CPU. The browser is receiving its completed result. Your Mac/DGX, physical behavior and final visual quality still need their own tests.';
    $n('native-detail').textContent=JSON.stringify(e,null,2);
    if(windowed){for(const frame of result.renders){const label=(frame.frame===1?'Closed start':frame.opening_fraction===1?'Open window':'Closed again')+' · frame '+frame.frame;const b=btn(label,()=>windowFrame(result,frame));b.dataset.frame=frame.frame;$n('native-frame-choices').append(b)}await windowFrame(result,result.renders.find(f=>f.frame===120));if(turn!==serial||!received)return false;}
    status('Received · '+result.byRole.size+' original files verified. The native project and '+(physics?'recorded trajectory':'rendered image')+' are available below.','received');return true;
  }catch(error){if(turn===serial){clearPreview();status('Held · '+error.message,'held')}return false}
}
// Keep the original ledger, original export handler and original record structure.
// Only its display adapter is extended for this new received-evidence type.
const originalRenderJournal=renderJournal;
renderJournal=function(){
  if(!journal.some(r=>r.experiment==='native-engine'))return originalRenderJournal();
  const g=$('journal');g.replaceChildren();
  for(const [i,r]of journal.entries()){
    const title=r.experiment==='native-engine'?r.title:labDefs[r.experiment]?.title||r.experiment;
    const card=mk('div',undefined,'panel');card.append(mk('h3',`${i+1} · ${title}`),mk('p',r.scope+' · '+r.recorded_at),btn('Inspect record',()=>openDetail(title,r)));g.append(card);
  }
};
$n('native-included').onclick=()=>receive(JSON.parse($n('native-included-bundle').textContent));
if($n('native-gravity-bundle')){$n('native-gravity').hidden=false;$n('native-gravity').onclick=()=>receive(JSON.parse($n('native-gravity-bundle').textContent));}
if($n('native-window-bundle')){$n('native-window').hidden=false;$n('native-window').onclick=()=>receive(JSON.parse($n('native-window-bundle').textContent));}
for(const [id,mode]of [['native-raw','raw'],['native-oidn','oidn']])$n(id).onclick=()=>{if(!received?.postprocess)return;received.postprocessMode=mode;windowFrame(received,received.renders.find(f=>f.frame===received.record.result.selected_frame))};
$n('native-compare-pixels').onclick=async()=>{if(!received?.postprocess)return;try{const frame=received.renders.find(f=>f.frame===received.record.result.selected_frame),post=received.postprocess.frames.find(f=>f.frame===frame.frame),raw=received.byRole.get(frame.role),clean=received.byRole.get(post.role);imageA=await decodeImage(new File([raw.data],raw.name,{type:'image/png'}),$('img-a'));imageB=await decodeImage(new File([clean.data],clean.name,{type:'image/png'}),$('img-b'));selectLab('pixels');tab('lab')}catch(error){status('Held · '+error.message,'held')}};
$n('native-file').onchange=async()=>{const f=$n('native-file').files[0];if(!f)return;if(f.size>maxBytes*1.4){++serial;clearPreview();return status('Held · Evidence file exceeds the receiving limit.','held')}try{await receive(JSON.parse(await f.text()))}catch(error){++serial;clearPreview();status('Held · '+error.message,'held')}};
$n('native-record').onclick=()=>{if(!received)return;const r=received.record;if(journal.some(x=>x.run_id===r.run_id)){status('This exact run is already in the session ledger.','received');return}journal.push({...structuredClone(r),recorded_at:new Date().toISOString()});renderJournal();$n('native-record').disabled=true;status('Recorded in the original ONE Studio evidence ledger. Export JSON keeps the complete receipt.','received')};
$n('native-measure').onclick=async()=>{if(!received||!received.activeImage&&!received.byRole.has('image'))return;try{const f=received.activeImage||received.byRole.get('image');imageA=await decodeImage(new File([f.data],f.name,{type:'image/png'}),$('img-a'));imageB=null;$('img-b').hidden=true;selectLab('pixels');tab('lab')}catch(error){status('Held · '+error.message,'held')}};
$n('native-project').onclick=()=>{if(!received)return;const f=received.byRole.get('project');download(f.name,f.data,'application/octet-stream')};
$n('native-export').onclick=()=>{if(received)download('ONE-Studio-'+(received.windowExperiment?'Window':received.trajectory?'Gravity':'Cycles')+'-evidence.json',JSON.stringify(received.bundle),'application/json')};
const nav=$n('home-nav')||$n('nav');nav.append(btn('Engine results',()=>{tab('evidence');$n('native-engine-receiver').scrollIntoView({block:'start'})}));
window.NativeEngineReceiver=Object.freeze({verify,receive,inspect:()=>received?structuredClone(received.record):null});
})();
