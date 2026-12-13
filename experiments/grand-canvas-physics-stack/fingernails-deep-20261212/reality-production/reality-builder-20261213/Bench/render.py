"""Run in Blender. Render a matte-to-gloss sweep with a second light kept aside."""
import bpy as b, json, pathlib, sys, math
from mathutils import Vector
P=pathlib.Path
out=P(sys.argv[-1]).resolve();out.mkdir(parents=True,exist_ok=False)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=32;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=256;s.render.resolution_percentage=100
s.world=b.data.worlds.new('black');s.world.color=(0,0,0)
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16';s.view_settings.view_transform='Raw';s.render.dither_intensity=0
spec=json.loads((P(__file__).resolve().parents[1]/'Actor/examples/lamp.json').read_text())['materials']['toasted-copper']
b.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=96,radius=.10)
obj=b.context.object;b.ops.object.shade_smooth()
mat=b.data.materials.new('toasted-copper');mat.use_nodes=True;obj.data.materials.append(mat)
bs=mat.node_tree.nodes['Principled BSDF']
bs.inputs['Base Color'].default_value=(*spec['rgb'],1);bs.inputs['Metallic'].default_value=spec['metallic']
def aim(o):o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(0,-.72,0));cam=b.context.object;s.camera=cam;cam.data.lens=110;cam.data.sensor_width=36;aim(cam)
b.ops.object.light_add(type='AREA');l=b.context.object;l.data.shape='DISK';l.data.size=.125;l.data.energy=.12
poses={'key':[-.28,-.38,.25],'check':[.35,-.26,.14]}
tests=[.17,.23,.29,.35,.41,.47,.53,.59]
for name,at in poses.items():
 l.location=at;aim(l)
 for i,r in enumerate(tests+[spec['roughness']]):
  label=str(round(r*100)) if i<len(tests) else 'reference'
  bs.inputs['Roughness'].default_value=r;s.cycles.seed=73 if label=='reference' else 5
  s.render.filepath=str(out/(name+'-'+label+'.png'));b.ops.render.render(write_still=True)
(out/'setup.json').write_text(json.dumps(dict(source='synthetic',light_centres_m=poses,sphere_radius_m=.1,camera=[0,-.72,0],focal_length_mm=110,sensor_mm=36,light_diameter_m=.125,light_power_blender=.12,encoding='Raw RGB PNG 16 bit, no display transform',resolution=[256,256],candidates=tests,material=spec,renderer=b.app.version_string,seed_reference=73,seed_sweep=5),indent=2))
