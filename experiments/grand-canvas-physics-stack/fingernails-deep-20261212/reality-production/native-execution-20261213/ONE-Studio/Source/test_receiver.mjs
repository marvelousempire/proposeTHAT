import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const here=path.dirname(fileURLToPath(import.meta.url));
const delivery=path.basename(here)==='Source'?path.resolve(here,'..'):path.resolve(here,'../delivery');
const bundle=JSON.parse(readFileSync(path.join(delivery,'native-evidence.json'),'utf8'));
const sha=bytes=>createHash('sha256').update(bytes).digest('hex');
const dom=new Map();
const node=id=>{if(!dom.has(id))dom.set(id,{append(){},textContent:'',dataset:{}});return dom.get(id)};
const context={TextDecoder,TextEncoder,Uint8Array,DataView,URL,Blob,atob,btoa,structuredClone,console,
  document:{getElementById:node},digest:async b=>sha(b),renderJournal(){},journal:[],labDefs:{},
  mk(){return {append(){}}},btn(){return {}},window:{}};
vm.createContext(context);vm.runInContext(readFileSync(path.join(here,'receiver.js'),'utf8'),context);
const receiver=context.window.NativeEngineReceiver;
const checks=[];
async function test(name,run){await run();checks.push(name)}
function changedJSON(role,edit,source=bundle){const x=structuredClone(source),f=x.files.find(f=>f.role===role),j=JSON.parse(Buffer.from(f.base64,'base64'));edit(j);const b=Buffer.from(JSON.stringify(j));f.base64=b.toString('base64');f.bytes=b.length;f.sha256=sha(b);return x}
await test('actual bundle binds original asset, operator, project and image',async()=>{const x=await receiver.verify(bundle);assert.equal(x.record.result.width,1280);assert.equal(x.record.result.height,720);assert.equal(x.byRole.size,10);assert.equal(x.record.result.image_sha256,'78a308a9ef43bc291855e0c60a309ff8feeee7f1b76eca4ae0a06afd713e5cb5')});
await test('native process receiving does not claim target, physical, visual or independent SAH qualification',async()=>{const {record}=await receiver.verify(bundle);assert.deepEqual(JSON.parse(JSON.stringify(record.qualification)),{operational_evidence_received:true,engine_invoked_by_this_browser:false,independent_sah_measurement:false,target_device_experienced:false,physical_accuracy_qualified:false,visual_acceptance:false});assert.equal(record.dispatch_authorized,false)});
await test('missing original asset refused',async()=>{const x=structuredClone(bundle);x.files=x.files.filter(f=>f.role!=='asset');await assert.rejects(receiver.verify(x),/Missing original asset/)});
await test('corrupted output byte refused',async()=>{const x=structuredClone(bundle),f=x.files.find(f=>f.role==='image');const b=Buffer.from(f.base64,'base64');b[b.length-8]^=1;f.base64=b.toString('base64');await assert.rejects(receiver.verify(x),/fingerprint mismatch/)});
await test('replacement image with recalculated hash still refused by original engine receipt',async()=>{const x=structuredClone(bundle),f=x.files.find(f=>f.role==='image');const b=Buffer.from(f.base64,'base64');b[b.length-8]^=1;f.base64=b.toString('base64');f.sha256=sha(b);await assert.rejects(receiver.verify(x),/does not bind this exact image/)});
await test('unrelated native project refused',async()=>{await assert.rejects(receiver.verify(changedJSON('engine-receipt',j=>j.sceneSha256='0'.repeat(64))),/does not bind these exact inputs/)});
await test('GPU relabeling refused',async()=>{await assert.rejects(receiver.verify(changedJSON('engine-receipt',j=>j.device='CUDA')),/outside this receiver/)});
await test('claimed visual acceptance refused',async()=>{await assert.rejects(receiver.verify(changedJSON('engine-receipt',j=>j.visualAcceptance=true)),/cannot grant/)});
await test('claimed execution authority refused',async()=>{await assert.rejects(receiver.verify(changedJSON('engine-receipt',j=>j.dispatch_authorized=true)),/cannot grant/)});
await test('failed engine process refused',async()=>{await assert.rejects(receiver.verify(changedJSON('execution',j=>j.returnCode=1)),/successful matching native CPU process/)});
await test('different run settings refused',async()=>{await assert.rejects(receiver.verify(changedJSON('execution',j=>j.command[j.command.indexOf('--width')+1]='640')),/settings disagree/)});
await test('fabricated negative duration refused',async()=>{await assert.rejects(receiver.verify(changedJSON('execution',j=>j.wallSeconds=-1)),/measurements are incomplete/)});
await test('runtime version disagreement refused',async()=>{await assert.rejects(receiver.verify(changedJSON('runtime',j=>j.blender='0.0.0')),/recorded runtime/)});
await test('repeated file role refused',async()=>{const x=structuredClone(bundle);x.files.push(structuredClone(x.files[0]));await assert.rejects(receiver.verify(x),/repeated evidence role/)});
await test('run identity alteration refused',async()=>{const x=structuredClone(bundle);x.runId='0'.repeat(64);await assert.rejects(receiver.verify(x),/Run identity/)});
const gravity=JSON.parse(readFileSync(path.join(delivery,'gravity-evidence.json'),'utf8'));
await test('native gravity source and full trajectory receive into the same format',async()=>{const x=await receiver.verify(gravity);assert.equal(x.record.result.sample_count,481);assert.equal(x.byRole.size,9);assert.equal(x.record.result.reference_passed,true);assert.equal(x.record.result.measured.contact_time_s,109/240)});
await test('receiver independently recomputes every declared gravity comparison',async()=>{const {record}=await receiver.verify(gravity);assert.ok(Math.abs(record.result.receiver_recomputed.contact_time_relative_error-0.005681812712221009)<1e-12);assert.ok(Math.abs(record.result.receiver_recomputed.inbound_speed_relative_error-0.00092271694496011)<1e-12);assert.equal(record.result.receiver_recomputed.maximum_penetration_m,0);assert.equal(record.qualification.independent_sah_measurement,false);assert.equal(record.qualification.physical_accuracy_qualified,false)});
await test('gravity-derived impact speed remains explicitly distinguished',async()=>{const {record}=await receiver.verify(gravity);assert.match(record.result.speed_method,/Gravity-extrapolated/);assert.notEqual(record.result.measured.gravity_extrapolated_inbound_speed_m_s,record.result.measured.precontact_speed_m_s)});
await test('altered trajectory with updated file hash fails numerical replay',async()=>{const x=changedJSON('trajectory',rows=>{rows[109].centre_z_m=1.6},gravity);await assert.rejects(receiver.verify(x),/does not reproduce/)});
await test('looser physical acceptance criteria refused',async()=>{const x=changedJSON('reference',j=>j.contact_time_relative_error_max=1,gravity);await assert.rejects(receiver.verify(x),/Predeclared reference/)});
await test('false producer pass flag refused',async()=>{const x=changedJSON('engine-receipt',j=>j.pass=false,gravity);await assert.rejects(receiver.verify(x),/checks do not agree/)});
await test('physics from a different native source refused',async()=>{const x=changedJSON('engine-receipt',j=>j.source_sha256='0'.repeat(64),gravity);await assert.rejects(receiver.verify(x),/input and operator fingerprints/)});
await test('mismatched gravity process rate refused',async()=>{const x=changedJSON('execution',j=>j.command[j.command.indexOf('--fps')+1]='60',gravity);await assert.rejects(receiver.verify(x),/Matching native gravity execution/)});
const windowBundle=JSON.parse(readFileSync(path.join(delivery,'window-evidence.json'),'utf8'));
await test('actual native window source, simulation and three images receive through the same interface',async()=>{const x=await receiver.verify(windowBundle);assert.equal(x.record.evidence_kind,'received-native-window-evidence');assert.equal(x.record.result.frames,240);assert.equal(x.record.result.renders.length,3);assert.equal(x.record.result.sampled_geometry_frames,81)});
await test('matched curtain and paper displacement replay from actual zero/driven vertex arrays',async()=>{const {record}=await receiver.verify(windowBundle);assert.ok(Math.abs(record.result.matched_displacement['Native curtain'].peak_max_difference_m-.20518031767935235)<1e-8);assert.ok(Math.abs(record.result.matched_displacement['Native loose paper'].peak_max_difference_m-.00801144312842572)<1e-8);assert.equal(record.result.rigid_body_wind_weight,0)});
await test('all six declared native window sanity checks replay from recorded measurements',async()=>{const {record}=await receiver.verify(windowBundle);assert.equal(Object.keys(record.result.receiver_recomputed_sanity).length,6);assert.ok(Object.values(record.result.receiver_recomputed_sanity).every(Boolean))});
await test('native window does not claim CFD, measured wind, live browser physics or material qualification',async()=>{const {record}=await receiver.verify(windowBundle);for(const key of ['cfd','measured_wind_speed','two_way_fluid_coupling','engine_invoked_by_this_browser','physical_accuracy_qualified','independent_sah_measurement','target_device_experienced'])assert.equal(record.qualification[key],false)});
await test('missing original native frame refused',async()=>{const x=structuredClone(windowBundle);x.files=x.files.filter(f=>f.role!=='render-1');await assert.rejects(receiver.verify(x),/Missing original render-1/)});
await test('brass wind coupling cannot be relabeled independent',async()=>{const x=changedJSON('engine-receipt',j=>j.physics.rigid_body_wind_weight=1,windowBundle);await assert.rejects(receiver.verify(x),/independent brass/)});
await test('higher qualification claim refused',async()=>{const x=changedJSON('engine-receipt',j=>j.maximum_qualification_level=7,windowBundle);await assert.rejects(receiver.verify(x),/bounded native window/)});
await test('invented matched displacement refused after exact file hash recomputation',async()=>{const x=changedJSON('comparison',j=>j.matched_objects['Native curtain'].peak_max_difference_m+=.1,windowBundle);await assert.rejects(receiver.verify(x),/Matched peak displacement does not reproduce/)});
await test('a mismatched zero-force source is refused',async()=>{const x=changedJSON('comparison',j=>j.source_blend_sha256='0'.repeat(64),windowBundle);await assert.rejects(receiver.verify(x),/not for this source and operator/)});
await test('shared opening/field mismatch is caught beyond byte checks',async()=>{
  let x=changedJSON('measurements',rows=>rows[119].field_strength=0,windowBundle);const f=x.files.find(f=>f.role==='measurements');x=changedJSON('engine-receipt',j=>j.outputs[f.name]=f.sha256,x);await assert.rejects(receiver.verify(x),/Window position, field and native frame sequence/)
});
await test('closed-start instability is caught beyond byte and peak-summary checks',async()=>{
  let x=changedJSON('measurements',rows=>rows[2]['Native curtain'].max_displacement_m=.003,windowBundle);const f=x.files.find(f=>f.role==='measurements');x=changedJSON('engine-receipt',j=>j.outputs[f.name]=f.sha256,x);await assert.rejects(receiver.verify(x),/six declared numerical sanity checks/)
});
await test('original OIDN output is a separate bound postprocess on the unchanged native run',async()=>{const x=await receiver.verify(windowBundle);assert.equal(x.record.run_id,windowBundle.runId);assert.equal(x.postprocess.frames.length,3);assert.equal(x.postprocess.frames.find(f=>f.frame===120).png_sha256,'542eebfd18f9cd8ba0bc8997e13513b22f622112ede1ff3bc11039a84480d986');assert.equal(x.record.sources.engine_receipt.engine.denoising,false);assert.equal(x.postprocess.physical_source_changed,false)});
await test('OIDN CI runtime and float data remain explicitly external to browser receiving',async()=>{const {postprocess,record}=await receiver.verify(windowBundle);assert.equal(postprocess.version,'2.5.2');assert.equal(postprocess.runtime_binary_bytes_included,false);assert.equal(postprocess.runtime_reexecuted_by_browser,false);assert.equal(postprocess.visual_acceptance,false);assert.equal(postprocess.clean_reference_error_measured,false);assert.equal(record.qualification.physical_accuracy_qualified,false)});
await test('OIDN result tied to another native frame is refused',async()=>{const x=changedJSON('oidn-record-1',j=>j.input.sha256='0'.repeat(64),windowBundle);await assert.rejects(receiver.verify(x),/OIDN source, output or operator fingerprint/)});
await test('changed OIDN output is refused',async()=>{const x=structuredClone(windowBundle),f=x.files.find(f=>f.role==='oidn-image-1'),b=Buffer.from(f.base64,'base64');b[b.length-8]^=1;f.base64=b.toString('base64');f.sha256=sha(b);await assert.rejects(receiver.verify(x),/OIDN source, output or operator fingerprint/)});
await test('invented OIDN normal/albedo guides are refused',async()=>{const x=changedJSON('oidn-record-1',j=>j.conversion.auxiliaryGuides=['invented-normal'],windowBundle);await assert.rejects(receiver.verify(x),/colour-only LDR conversion/)});
await test('failed OIDN process is refused',async()=>{const x=changedJSON('oidn-record-1',j=>j.operation.returnCode=1,windowBundle);await assert.rejects(receiver.verify(x),/Successful original OIDN/)});
await test('OIDN physical or visual promotion is refused',async()=>{const x=changedJSON('oidn-record-1',j=>j.visualAcceptance=true,windowBundle);await assert.rejects(receiver.verify(x),/cannot qualify or change/)});
await test('changed observed OIDN binary fingerprint is refused',async()=>{const x=changedJSON('oidn-record-1',j=>j.tool.loadedRuntimeFiles[2].sha256='0'.repeat(64),windowBundle);await assert.rejects(receiver.verify(x),/component differs/)});
const receipt={schema:'one-studio.native-receiver-node-tests/v1',status:'PASS',checks,assertions:checks.length,bundle_sha256:sha(readFileSync(path.join(delivery,'native-evidence.json'))),receiver_sha256:sha(readFileSync(path.join(here,'receiver.js'))),scope:'Receiver validation and negative cases against actual engine files; not an engine execution or physical qualification.'};
writeFileSync(path.join(delivery,'node-test-receipt.json'),JSON.stringify(receipt,null,2)+'\n');
console.log(JSON.stringify({status:receipt.status,assertions:checks.length,checks},null,2));
