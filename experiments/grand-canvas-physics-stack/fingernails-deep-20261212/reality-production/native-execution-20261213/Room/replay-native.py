"""Independently reopen a native .blend and replay every frame without the constructor."""
import bpy,json,sys,hashlib,math,time
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:];expected_dir=Path(args[0]);out=Path(args[1]);assert not out.exists();out.mkdir(parents=True)
scene=bpy.context.scene;start=time.perf_counter();motion=json.loads((expected_dir/'native-cloth-frames.json').read_text());expected={row['frame']:row for row in motion['frames']};rows=[]
controller=bpy.data.objects['Window state — one owner'];wind=bpy.data.objects['Shared window field — curtain and paper'];objects=[bpy.data.objects[n] for n in motion['objects']]
cache=[{'object':o.name,'is_baked':o.modifiers['Blender original cloth solver'].point_cache.is_baked,'use_disk_cache':o.modifiers['Blender original cloth solver'].point_cache.use_disk_cache,'before_clear':o.modifiers['Blender original cloth solver'].point_cache.info} for o in objects]
# Deliberately invalidate saved unbaked caches, then restore identical settings.
quality={o.name:o.modifiers['Blender original cloth solver'].settings.quality for o in objects}
for o in objects:o.modifiers['Blender original cloth solver'].settings.quality=quality[o.name]+1
scene.frame_set(1)
for o in objects:o.modifiers['Blender original cloth solver'].settings.quality=quality[o.name]
scene.frame_set(1)
for o,record in zip(objects,cache):
 record['after_clear']=o.modifiers['Blender original cloth solver'].point_cache.info
 record['quality_restored']=o.modifiers['Blender original cloth solver'].settings.quality
 assert record['after_clear'].startswith('0 frames'),record
 assert record['quality_restored']==quality[o.name]
max_difference=0;max_strength_error=0
for frame in range(1,241):
 scene.frame_set(frame);deps=bpy.context.evaluated_depsgraph_get()
 max_strength_error=max(max_strength_error,abs(float(wind.field.strength)-float(controller['opening_fraction'])*float(controller['wind_strength'])))
 for o in objects:
  actual=[o.evaluated_get(deps).matrix_world@v.co for v in o.evaluated_get(deps).data.vertices]
  assert all(math.isfinite(c) for p in actual for c in p)
  if frame in expected:
   saved=expected[frame]['objects'][o.name]
   assert len(actual)==len(saved)
   max_difference=max(max_difference,max(math.dist(list(v),r) for v,r in zip(actual,saved)))
 if frame in (1,24,120,144,168,240):
  row={'frame':frame,'opening_fraction':float(controller['opening_fraction']),'field_strength':float(wind.field.strength),'max_difference_so_far_m':max_difference};rows.append(row);print('REPLAY',json.dumps(row),flush=True)
result={'schema':'dream-machine.native-replay-check/v1','state':'PASS' if max_difference<.00001 and max_strength_error<.00001 else 'HOLD','source_blend':str(Path(bpy.data.filepath).resolve()),'source_blend_sha256':hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest(),'blender_version':bpy.app.version_string,'method':'New Blender process; original constructor not invoked; saved caches explicitly invalidated to zero frames and identical quality restored; consecutive frames 1..240 recomputed and compared with retained six-decimal exported vertices','frames_evaluated':240,'exported_frames_compared':len(expected),'cache':cache,'max_vertex_difference_m':max_difference,'max_shared_field_driver_error':max_strength_error,'tolerance_m':.00001,'elapsed_seconds':time.perf_counter()-start,'samples':rows,'arbitrary_frame_scrubbing_verified':False,'rigid_body_wind_weight':float(scene.rigidbody_world.effector_weights.wind),'physical_accuracy_qualified':False}
(out/'receipt.json').write_text(json.dumps(result,indent=2)+'\n');print('REPLAY_RESULT',json.dumps(result),flush=True)
assert result['state']=='PASS','Reopened native project does not reproduce retained engine output.'
