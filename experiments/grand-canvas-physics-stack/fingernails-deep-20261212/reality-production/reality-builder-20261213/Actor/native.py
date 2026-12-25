"""Blender 4.3 operator. Read validated parameters only. Output editable native geometry."""
import bpy as b, math, sys, json, pathlib
from mathutils import Vector
path,mode,quality=sys.argv[sys.argv.index('--')+1:]
out=pathlib.Path(path); d=json.loads((out/'scene.json').read_text()); quick=quality=='quick'
def emit(name,value):(out/name).write_text(json.dumps(value,indent=2))
def aim(obj):obj.rotation_euler=(Vector(d['target'])-obj.location).to_track_quat('-Z','Y').to_euler()
def finish():
    b.ops.wm.open_mainfile(filepath=str(out/'project.blend'),load_ui=False)
    sc=b.context.scene
    emit('inspect.json',dict(blender=b.app.version_string,engine=sc.render.engine,meshes=sorted(o.name for o in sc.objects if o.type=='MESH'),modifiers={o.name:[m.type for m in o.modifiers] for o in sc.objects if o.modifiers},resolution=[sc.render.resolution_x,sc.render.resolution_y],samples=sc.cycles.samples))
def material(key,m):
    mat=b.data.materials.new(key);mat.use_nodes=True;nodes=mat.node_tree.nodes;link=mat.node_tree.links.new
    bs=nodes['Principled BSDF'];rgb=m['rgb']
    for name,val in [('Base Color',(*rgb,1)),('Roughness',m['roughness']),('Metallic',m['metallic']),('Sheen Weight',m.get('sheen',0))]:bs.inputs[name].default_value=val
    if m.get('glow'):
        bs.inputs['Emission Color'].default_value=(*rgb,1)
        bs.inputs['Emission Strength'].default_value=m['glow']
    if m.get('sheen'):bs.inputs['Sheen Tint'].default_value=(*[v**.45 for v in rgb],1)
    if m.get('grain'):
        n=nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=4;n.inputs['Detail'].default_value=6
        t=nodes.new('ShaderNodeTexCoord');a=nodes.new('ShaderNodeVectorMath');a.operation='MULTIPLY';a.inputs[1].default_value=(1,18,24) if 'wood' in key else (4,4,4)
        link(t.outputs['Object'],a.inputs[0]);link(a.outputs[0],n.inputs['Vector'])
        ramp=nodes.new('ShaderNodeValToRGB');amt=m['grain']
        for i,f in enumerate([1-amt,1+amt]):
            r=ramp.color_ramp.elements[i];r.color=(*[min(1,x*f) for x in rgb],1);r.position=[.28,.72][i]
        link(n.outputs['Fac'],ramp.inputs[0]);link(ramp.outputs[0],bs.inputs['Base Color'])
        bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.25;bump.inputs['Distance'].default_value=.002*amt
        link(n.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
    return mat
def make(o):
    s=o['shape'];size=o['size'];M=b.ops.mesh
    if s=='sphere':M.primitive_uv_sphere_add(segments=80,ring_count=48)
    elif s=='cone':M.primitive_cone_add(vertices=160,radius1=size[0]/2,radius2=o['top']/2,depth=size[2],end_fill_type='NOTHING')
    elif s=='box':M.primitive_cube_add()
    elif s=='ring':M.primitive_torus_add(major_radius=1,minor_radius=o.get('tube',.024),major_segments=128,minor_segments=20)
    elif s=='cylinder':M.primitive_cylinder_add(vertices=96)
    else:M.primitive_grid_add(x_subdivisions=24 if quick else 42,y_subdivisions=24 if quick else 42,size=2)
    obj=b.context.object;obj.name=o['name'];obj.dimensions=size;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
    obj.location=o['at'];obj.rotation_euler=[math.radians(t) for t in o.get('rotation',[0]*3)];obj.data.materials.append(mats[o['material']])
    if s in ('ring','cloth','sphere'):b.ops.object.shade_smooth()
    if s=='cone':
        b.ops.object.shade_smooth()
        wall=obj.modifiers.new('Spun shell','SOLIDIFY');wall.thickness=o['thickness'];wall.offset=-1
        bevel=obj.modifiers.new('Rolled edge','BEVEL');bevel.width=.28*o['thickness'];bevel.segments=3
    if s in ('box','cylinder'):
        bevel=obj.modifiers.new('Edge light','BEVEL');bevel.width=o.get('rim',.003);bevel.segments=5;bevel.harden_normals=True
        obj.modifiers.new('Surface normals','WEIGHTED_NORMAL')
    role=o.get('role')
    if role in ('support','fall'):
        b.ops.rigidbody.object_add();r=obj.rigid_body;r.type='ACTIVE' if role=='fall' else 'PASSIVE'
        r.collision_shape={'sphere':'SPHERE','box':'BOX','cylinder':'CYLINDER'}[s];r.friction=.42;r.restitution=o.get('bounce',.34)
        r.use_margin=True;r.collision_margin=.001
        if role=='fall':r.mass=o['mass_kg']
        if role=='support' and has_cloth:
            obj.modifiers.new('Cloth contact','COLLISION');obj.collision.thickness_outer=.006
    if s=='cloth':
        cloth=obj.modifiers.new('Woven sheet','CLOTH');c=cloth.settings
        c.quality=6;c.mass=o['gsm']*.001*size[0]*size[1]/len(obj.data.vertices);c.bending_model='ANGULAR';c.bending_stiffness=.14;c.tension_stiffness=28;c.compression_stiffness=24;c.shear_stiffness=12;c.air_damping=.0001;c.tension_damping=.5;c.compression_damping=.5;c.shear_damping=.5;c.bending_damping=.001
        cc=cloth.collision_settings;cc.use_collision=True;cc.distance_min=.005;cc.use_self_collision=True;cc.self_distance_min=.006;cc.collision_quality=4
        cloth.point_cache.frame_end=d['frames']
        sub=obj.modifiers.new('Continuous fabric','SUBSURF');sub.levels=1;sub.render_levels=1
        obj.modifiers.new('Hem','SOLIDIFY').thickness=size[2]
    return obj
if mode=='inspect':finish()
else:
    b.ops.wm.read_factory_settings(use_empty=True);sc=b.context.scene;sc.unit_settings.system='METRIC';sc.gravity=(0,0,-9.81)
    sc.render.fps=30;sc.frame_end=d['frames'];sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=8 if quick else 48;sc.cycles.use_denoising=False
    sc.render.resolution_x,sc.render.resolution_y=(512,384) if quick else (1152,864);sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG'
    sc.world=b.data.worlds.new('Soft ambient');sc.world.color=(.085,.091,.11);sc.view_settings.view_transform='AgX'
    mats={k:material(k,v) for k,v in d['materials'].items()};has_cloth=any(o['shape']=='cloth' for o in d['objects'])
    objects=[(o,make(o)) for o in d['objects']]
    if sc.rigidbody_world:sc.rigidbody_world.substeps_per_frame=12;sc.rigidbody_world.solver_iterations=18
    for light in d['lights']:
        b.ops.object.light_add(type='AREA',location=light['at']);l=b.context.object;l.data.energy=light['watts'];l.data.shape='DISK';l.data.size=light['size'];l.data.color=light['color'];aim(l)
    b.ops.object.camera_add(location=d['camera']);sc.camera=b.context.object;sc.camera.data.lens=d.get('lens',50);aim(sc.camera)
    sc.frame_set(1);sc.render.filepath='//frame.png';b.ops.wm.save_as_mainfile(filepath=str(out/'project.blend'))
    rows=[]
    for frame in range(1,d['frames']+1):
        sc.frame_set(frame);dg=b.context.evaluated_depsgraph_get();row={'frame':frame,'seconds':(frame-1)/sc.render.fps}
        for o,obj in objects:
            ev=obj.evaluated_get(dg)
            if o['shape']=='cloth':
                pts=[ev.matrix_world @ v.co for v in ev.data.vertices];zs=[p.z for p in pts];row[obj.name]={'min_z':min(zs),'max_z':max(zs),'vertex_count':len(zs)}
            elif o.get('role')=='fall':row[obj.name]=list(ev.matrix_world.translation)
        rows.append(row)
        if frame==d['shot']:
            sc.render.filepath=str(out/'frame.png');b.ops.render.render(write_still=True)
            b.ops.object.select_all(action='DESELECT')
            for o,obj in objects:obj.select_set(True)
            b.ops.export_scene.gltf(filepath=str(out/'model.glb'),export_format='GLB',use_selection=True,export_apply=True,export_animations=False,export_materials='EXPORT')
    emit('trajectory.json',rows)
