"""Run only inside Blender; authorized existing digital human, never generated proxy."""
import bpy, sys, json, math, hashlib, pathlib, os
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
p=json.loads(pathlib.Path(args[0]).read_text())
out=pathlib.Path(args[1])
src=pathlib.Path(p['asset'])
assert p['schema']=='avery.real-human.source/v1' and p['owner_authorized'] is True
assert p['provenance'] in ('consented_scan','licensed_real_human_scan')
assert p.get('source_rights','').strip() and p['measured_height_m'] and 0.5<=float(p['measured_height_m'])<=2.7
assert src.is_absolute() and src.is_file() and src.suffix.lower()=='.glb'
assert hashlib.sha256(src.read_bytes()).hexdigest()==p['sha256']
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(src))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
assert meshes,'No mesh imported'
verts=sum(len(o.data.vertices) for o in meshes)
assert verts>=1000,'Insufficient source geometry'
assert any(o.data.materials for o in meshes),'No material on source'
coords=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
lo=Vector(tuple(min(v[i] for v in coords) for i in range(3)))
hi=Vector(tuple(max(v[i] for v in coords) for i in range(3)))
height=hi.z-lo.z; target=float(p['measured_height_m'])
assert abs(height-target)<=max(0.02,0.025*target),f'Scale mismatch: imported {height:.4f} m; declared {target:.4f} m. Repair in owner; never silently rescale.'
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=96;s.cycles.use_denoising=True
s.unit_settings.system='METRIC';s.render.resolution_x=1600;s.render.resolution_y=2000;s.render.resolution_percentage=100
s.world=bpy.data.worlds.new('Neutral studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.18,0.18,0.18,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=0.35
def point(o,t):o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler()
mid=(lo+hi)/2
for name,offset,power,size in [('Key',(2,-3,2),1000,2.0),('Fill',(-2,-2,1),450,2.0),('Rim',(1,2,2),800,1.5)]:
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.location=mid+Vector(offset);point(o,mid)
cam=bpy.data.cameras.new('Witness camera');o=bpy.data.objects.new('Witness camera',cam);s.collection.objects.link(o);s.camera=o;cam.type='ORTHO';cam.ortho_scale=max(height*1.2,(hi.x-lo.x)*1.4);o.location=mid+Vector((0,-4,0.15));point(o,mid)
s.render.image_settings.file_format='PNG';s.render.filepath=str(out/'full-body.png');bpy.ops.render.render(write_still=True)
cam.ortho_scale=height*0.33;head=Vector((mid.x,mid.y,hi.z-height*0.12));o.location=head+Vector((0,-3,0.05));point(o,head);s.render.filepath=str(out/'head.png');bpy.ops.render.render(write_still=True)
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=str(out/'witness.blend'))
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
receipt={'schema':'avery.real-human.render-witness/v1','source_sha256':p['sha256'],'height_m':height,'measured_reference_height_m':target,'mesh_count':len(meshes),'vertices':verts,'image_datablocks':len(bpy.data.images),'renderer':'Cycles CPU','blender_version':bpy.app.version_string,'artifacts':{f.name:sha(f) for f in (out/'full-body.png',out/'head.png',out/'witness.blend')},'acceptance':'PENDING independent realism review; no medical or biomechanical validity, license verification, GPU qualification or production certification claimed'}
(out/'render-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
