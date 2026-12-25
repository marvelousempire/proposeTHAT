"""Operate Blender's original cloth and rigid-body engines in the recovered room.

This is a prescribed, one-way Blender force-field experiment. It is not CFD,
measured outdoor wind, or a validated room-air model. Reuse the exact room .blend.
"""
import argparse
import hashlib
import json
import math
import os
import platform
import sys
import time
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

argsv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
p = argparse.ArgumentParser()
p.add_argument('--out', required=True)
p.add_argument('--wind-strength', type=float, default=20)
p.add_argument('--samples', type=int, default=128)
p.add_argument('--width', type=int, default=1152)
p.add_argument('--render-frames', default='1,120,240')
p.add_argument('--quality', type=int, default=12)
p.add_argument('--frames', type=int, default=240)
p.add_argument('--no-render', action='store_true')
a = p.parse_args(argsv)
assert 24 <= a.frames <= 240, 'Use 24 to 240 consecutive simulation frames.'
assert a.wind_strength >= 0 and math.isfinite(a.wind_strength), 'Use a finite nonnegative field strength.'
out = Path(a.out).resolve()
assert not out.exists() or not any(out.iterdir()), 'Preserve earlier experiment outputs; choose a new directory.'
out.mkdir(parents=True, exist_ok=True)
started = time.perf_counter()
source = Path(bpy.data.filepath).resolve()
sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()
scene = bpy.context.scene
assert source.name == 'Personal-Reality-Room.blend', 'Use the recovered source room.'
original = {o.name: {'matrix': list(v for row in o.matrix_world for v in row),
                     'mesh_vertices': len(o.data.vertices) if o.type == 'MESH' else None}
            for o in scene.objects}
source_sha = sha(source)
program_sha = sha(__file__)
(out/'commission-window.source.py').write_bytes(Path(__file__).read_bytes())
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1.0
scene.gravity = (0, 0, -9.80665)
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, a.frames
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = a.samples
scene.cycles.use_denoising = False
scene.cycles.seed = 732
scene.cycles.use_animated_seed = False
scene.cycles.max_bounces = 10
scene.cycles.transmission_bounces = 8
scene.render.threads_mode = 'FIXED'
scene.render.threads = 4
scene.render.resolution_x = a.width
scene.render.resolution_y = round(a.width * 720 / 1152)
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = -0.8

def material(name, colour, roughness, transmission=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*colour, 1)
    bsdf.inputs['Roughness'].default_value = roughness
    bsdf.inputs['Transmission Weight'].default_value = transmission
    bsdf.inputs['IOR'].default_value = 1.52
    return m

glass = material('Window clear glass — declared IOR 1.52', (0.94, 0.98, 1), .015, 1)
fabric = bpy.data.materials['Unbleached linen'].copy()
fabric.name = 'Curtain linen — authored, uncalibrated material'
paper_mat = bpy.data.materials['Cotton paper']
black = bpy.data.materials['Blackened steel']

def box(name, loc, size, mat, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(mat)
    if parent:
        o.parent = parent
        o.location = loc
    b = o.modifiers.new('Manufactured edge', 'BEVEL')
    b.width = .004
    b.segments = 3
    o.modifiers.new('Face normals', 'WEIGHTED_NORMAL')
    return o

controller = bpy.data.objects.new('Window state — one owner', None)
scene.collection.objects.link(controller)
controller['opening_fraction'] = 0.0
controller['field_id'] = 'room-window-prescribed-field-001'
controller['field_model'] = 'Blender WIND; one-way artistic force; not metres per second or CFD'
controller['wind_strength'] = a.wind_strength
controller['qualification'] = 'Operational native experiment; physical qualification pending'
controller.id_properties_ui('opening_fraction').update(min=0.0,max=1.0,
    description='One window opening drives the hinge and shared native wind field.')
controller.id_properties_ui('wind_strength').update(min=0.0,max=100.0,
    description='Blender native force-field units. This is not metres per second.')
controller['replay'] = 'Unbaked native cloth. Recompute every frame from 1 in order; direct timeline jumps are not qualified.'
for frame, fraction in ((1, 0), (24, 0), (48, 1), (144, 1), (168, 0), (240, 0)):
    controller['opening_fraction'] = fraction
    controller.keyframe_insert(data_path='["opening_fraction"]', frame=frame)
for fc in controller.animation_data.action.fcurves:
    for k in fc.keyframe_points:
        k.interpolation = 'LINEAR'

hinge = bpy.data.objects.new('Window hinge', None)
scene.collection.objects.link(hinge)
hinge.location = (-3.66, -1.115, 1.378)
driver = hinge.driver_add('rotation_euler', 2).driver
v = driver.variables.new(); v.name = 'opening'; v.targets[0].id = controller
v.targets[0].data_path = '["opening_fraction"]'
driver.expression = '-1.0471975511965976 * opening'
box('Operable glass pane', (0, .535, .722), (.006, 1.01, 1.385), glass, hinge)
for yy in (0, 1.07):
    box('Window leaf stile', (0, yy, .722), (.052, .045, 1.49), black, hinge)
for zz in (0, 1.444):
    box('Window leaf rail', (0, .535, zz), (.052, 1.10, .045), black, hinge)
# Other panes remain closed and transmit light. Opening does not move the sun.
for lo, hi in ((-2.255, -1.185), (.035, 1.115), (1.185, 2.255)):
    box('Fixed upper glazing', (-3.721, (lo+hi)/2, 2.107), (.006, hi-lo, 1.478), glass)
for lo, hi in ((-2.255, -1.185), (-1.115, -.035), (.035, 1.115), (1.185, 2.255)):
    box('Fixed lower glazing', (-3.721, (lo+hi)/2, .892), (.006, hi-lo, .817), glass)

bpy.ops.object.effector_add(type='WIND', location=(-4.0, -.55, 1.8))
wind = bpy.context.object
wind.name = 'Shared window field — curtain and paper'
wind.rotation_euler = (0, math.pi/2, 0)
wind.field.shape = 'PLANE'
wind.field.noise = 0
wind['field_id'] = controller['field_id']
d = wind.driver_add('field.strength').driver
v = d.variables.new(); v.name = 'opening'; v.targets[0].id = controller
v.targets[0].data_path = '["opening_fraction"]'
v = d.variables.new(); v.name = 'strength'; v.targets[0].id = controller
v.targets[0].data_path = '["wind_strength"]'
d.expression = 'strength*opening'

def cloth(name, nx, ny, vertex, mass_kg, mat, pin_top=False, bending=.1):
    vertices = [vertex(i/nx, j/ny) for j in range(ny+1) for i in range(nx+1)]
    faces = [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i)
             for j in range(ny) for i in range(nx)]
    mesh = bpy.data.meshes.new(name+' source mesh')
    mesh.from_pydata(vertices, [], faces); mesh.update()
    o = bpy.data.objects.new(name, mesh); scene.collection.objects.link(o)
    o.data.materials.append(mat)
    for f in mesh.polygons: f.use_smooth = True
    mod = o.modifiers.new('Blender original cloth solver', 'CLOTH')
    s = mod.settings
    s.quality = a.quality
    # Blender RNA explicitly describes this as the mass of EACH vertex.
    s.mass = mass_kg / len(vertices)
    s.tension_stiffness = 40
    s.compression_stiffness = 40
    s.shear_stiffness = 20
    s.bending_stiffness = bending
    s.air_damping = 1.0
    # The earlier 8/2 damping generated energy at these small vertex masses,
    # including a rising curtain with zero wind. Native-solver isolation tests
    # reproduce that failure. These lower declared coefficients are numerically
    # checked below; they are not calibrated linen or paper constants.
    s.tension_damping = .05
    s.compression_damping = .05
    s.shear_damping = .05
    s.bending_damping = .01
    if pin_top:
        group = o.vertex_groups.new(name='Original top attachments')
        group.add([ny*(nx+1)+i for i in range(nx+1)], 1, 'REPLACE')
        s.vertex_group_mass = group.name
        s.pin_stiffness = 1.0
    mod.collision_settings.use_collision = True
    mod.collision_settings.distance_min = .004
    mod.collision_settings.collision_quality = 4
    mod.collision_settings.use_self_collision = pin_top
    mod.collision_settings.self_distance_min = .004
    mod.point_cache.frame_start = 1
    mod.point_cache.frame_end = a.frames
    o['mass_kg'] = mass_kg
    o['mass_source'] = 'declared experiment value; not measured from a real specimen'
    o['field_id'] = controller['field_id']
    o['material_calibration'] = 'unqualified stiffness and damping'
    o['actual_vertex_mass_kg'] = s.mass
    return o

curtain = cloth('Native curtain', 20, 36,
    lambda u,v: (-3.28+.055*math.cos(u*math.pi*12), -1.28+1.55*u, .49+2.32*v),
    .45, fabric, True, .08)
paper = cloth('Native loose paper', 12, 18,
    lambda u,v: (-.27+.21*u, -1.13+.297*v, .553+.018*u*u),
    .005, paper_mat, False, .35)
box('Curtain top rail', (-3.28, -.505, 2.84), (.055, 1.70, .055), black)
colliders = []
for name in ('Travertine top', 'Sill cap', 'Back wall', 'Right wall'):
    o = bpy.data.objects[name]
    o.modifiers.new('Blender cloth contact', 'COLLISION')
    o.collision.thickness_outer = .004
    colliders.append(o)
floor = box('Cloth floor collider', (0, 0, -.034), (8, 12, .04), paper_mat)
floor.hide_render = True
floor.modifiers.new('Blender cloth contact', 'COLLISION')
floor.collision.thickness_outer = .004
colliders.append(floor)

scene.rigidbody_world.point_cache.frame_end = a.frames
scene.rigidbody_world.substeps_per_frame = 10
scene.rigidbody_world.solver_iterations = 40
# This native field is commissioned only for curtain and paper. Its arbitrary
# strength is not an aerodynamic force on the separate brass gravity reference.
# Blender otherwise applies global WIND to that rigid body and pushes it off
# its original table, so the boundary must be explicit rather than accidental.
scene.rigidbody_world.effector_weights.wind = 0.0
scene.frame_set(1)
deps = bpy.context.evaluated_depsgraph_get()
contact_surfaces = []
for obj in colliders:
    evaluated = obj.evaluated_get(deps)
    mesh = evaluated.to_mesh()
    tree = BVHTree.FromPolygons([evaluated.matrix_world @ v.co for v in mesh.vertices],
                               [tuple(f.vertices) for f in mesh.polygons])
    contact_surfaces.append((obj.name, tree))
    evaluated.to_mesh_clear()
rest = {}
for obj in (curtain, paper):
    coords = [obj.matrix_world @ v.co for v in obj.data.vertices]
    edges = [(int(e.vertices[0]), int(e.vertices[1])) for e in obj.data.edges]
    rest[obj.name] = {'coords': coords, 'edges': edges,
                      'lengths': [(coords[i]-coords[j]).length for i,j in edges],
                      'pins': list(range(36*21,37*21)) if obj == curtain else []}
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Window-Commissioning.blend'), compress=True)
sim_start = time.perf_counter()
rows = []
motion = {'schema': 'dream-machine.native-cloth-evidence/v1', 'fps': 24,
          'field_id': controller['field_id'], 'objects': {}, 'frames': []}
for obj in (curtain, paper):
    motion['objects'][obj.name] = {
        'faces': [list(f.vertices) for f in obj.data.polygons],
        'vertex_count': len(obj.data.vertices), 'mass_kg': obj['mass_kg'],
        'actual_vertex_mass_kg': obj['actual_vertex_mass_kg']}
previous = {}
for frame in range(1, a.frames+1):
    scene.frame_set(frame)
    deps = bpy.context.evaluated_depsgraph_get()
    row = {'frame':frame, 'time_s':(frame-1)/24,
           'opening_fraction':float(controller['opening_fraction']),
           'field_strength':float(wind.field.strength),
           'hinge_rad':float(hinge.rotation_euler.z)}
    saved = {'frame':frame, 'objects':{}}
    for obj in (curtain, paper):
        evaluated = obj.evaluated_get(deps)
        coords = [evaluated.matrix_world @ v.co for v in evaluated.data.vertices]
        assert len(coords) == len(obj.data.vertices), 'Unexpected simulation topology'
        assert all(math.isfinite(c) for v in coords for c in v), 'Nonfinite simulation'
        r = rest[obj.name]
        maximum = max((v-r['coords'][i]).length for i,v in enumerate(coords))
        ratios = [(coords[i]-coords[j]).length/length
                  for (i,j),length in zip(r['edges'],r['lengths'])]
        penetration, nearest = 0.0, math.inf
        for coord in coords:
            for _, tree in contact_surfaces:
                hit, normal, _, distance = tree.find_nearest(coord)
                if hit is not None:
                    signed = distance if (coord-hit).dot(normal) >= 0 else -distance
                    nearest = min(nearest, signed)
                    penetration = max(penetration, -signed)
        speed = max(((v-previous[obj.name][i]).length*24 for i,v in enumerate(coords)),default=0) if obj.name in previous else 0
        row[obj.name] = {'max_displacement_m':maximum,
                         'centre_m':[sum(v[k] for v in coords)/len(coords) for k in range(3)],
                         'minimum_z_m':min(v.z for v in coords),
                         'maximum_z_m':max(v.z for v in coords),
                         'edge_length_ratio_min':min(ratios),
                         'edge_length_ratio_max':max(ratios),
                         'max_pin_displacement_m':max(((coords[i]-r['coords'][i]).length for i in r['pins']),default=0),
                         'max_vertex_speed_m_s':speed,
                         'nearest_collider_signed_distance_m':nearest,
                         'max_collider_penetration_m':penetration}
        previous[obj.name] = [v.copy() for v in coords]
        if frame % 3 == 1 or frame == a.frames:
            saved['objects'][obj.name] = [[round(c,6) for c in v] for v in coords]
    brass_position = bpy.data.objects['Hollow brass drop object'].evaluated_get(deps).matrix_world.translation
    row['brass_height_m'] = float(brass_position.z)
    row['brass_centre_m'] = list(brass_position)
    rows.append(row)
    if saved['objects']: motion['frames'].append(saved)
    if frame % 24 == 0:
        print('NATIVE_SIMULATION', frame, json.dumps(row), flush=True)
sim_seconds = time.perf_counter()-sim_start
(out/'measurements.json').write_text(json.dumps(rows, indent=2)+'\n')
(out/'native-cloth-frames.json').write_text(json.dumps(motion, separators=(',',':'))+'\n')
# Numerical checks reject the original finite-but-collapsed result. These are
# declared commissioning tolerances, not measured material or wind validation.
checks = {
    'curtain_pins_under_10_micrometres': max(r['Native curtain']['max_pin_displacement_m'] for r in rows) < .00001,
    'edges_within_five_percent_of_rest': all(.95 <= r[name]['edge_length_ratio_min'] and r[name]['edge_length_ratio_max'] <= 1.05
        for r in rows for name in ('Native curtain','Native loose paper')),
    'collider_vertex_penetration_under_one_mm': max(r[name]['max_collider_penetration_m']
        for r in rows for name in ('Native curtain','Native loose paper')) < .001,
    'closed_start_curtain_drift_under_two_mm': max(r['Native curtain']['max_displacement_m']
        for r in rows if r['frame'] <= 24) < .002,
    'curtain_bottom_stays_below_one_metre': max(r['Native curtain']['minimum_z_m'] for r in rows) < 1.0,
    'independent_brass_reference_stays_on_table': all(math.dist(r['brass_centre_m'],(.31,-.73,.645)) < .001
        for r in rows if r['frame'] >= 24),
}
if a.wind_strength == 0:
    checks['whole_zero_wind_curtain_drift_under_two_mm'] = max(r['Native curtain']['max_displacement_m'] for r in rows) < .002
sanity = {'state':'PASS' if all(checks.values()) else 'HOLD', 'checks':checks,
          'scope':'Finite native simulation, rest-edge preservation, fixed attachments and vertex/collider sanity only; not physical accuracy or material qualification',
          'observed':{name:{
              'max_displacement_m':max(r[name]['max_displacement_m'] for r in rows),
              'min_edge_ratio':min(r[name]['edge_length_ratio_min'] for r in rows),
              'max_edge_ratio':max(r[name]['edge_length_ratio_max'] for r in rows),
              'max_pin_displacement_m':max(r[name]['max_pin_displacement_m'] for r in rows),
              'max_collider_penetration_m':max(r[name]['max_collider_penetration_m'] for r in rows),
              'final_displacement_m':rows[-1][name]['max_displacement_m']}
              for name in ('Native curtain','Native loose paper')}}
(out/'numerical-sanity.json').write_text(json.dumps(sanity,indent=2)+'\n')
# Preserve the original architecture and camera matrices exactly.
current = {o.name:o for o in scene.objects}
preserved = []
for name, before in original.items():
    o = current[name]
    matrix = list(v for row in o.matrix_world for v in row)
    if name == 'Hollow brass drop object':
        continue  # Its native rigid body moves; its source object is retained.
    assert max(abs(x-y) for x,y in zip(matrix,before['matrix'])) < 1e-6, name+' moved'
    if o.type == 'MESH': assert len(o.data.vertices) == before['mesh_vertices'], name+' topology changed'
    preserved.append(name)
rendered = []
if not a.no_render and sanity['state'] == 'PASS':
    for frame in [int(s) for s in a.render_frames.split(',') if s]:
        scene.frame_set(frame)
        output = out/f'window-{frame:03d}.png'
        scene.render.filepath = str(output)
        stamp = time.perf_counter()
        bpy.ops.render.render(write_still=True)
        rendered.append({'frame':frame, 'file':output.name, 'sha256':sha(output),
                         'seconds':time.perf_counter()-stamp})
scene.frame_set(1)
bpy.ops.object.select_all(action='DESELECT')
controller.select_set(True)
bpy.context.view_layer.objects.active = controller
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Window-Commissioning.blend'), compress=True)
receipt = {
    'schema':'dream-machine.native-window-run/v1',
    'engine':{'name':'Blender', 'version':bpy.app.version_string,
              'renderer':'Cycles', 'device':'CPU', 'threads':4,
              'samples':a.samples, 'denoising':False, 'cloth':'Blender original cloth modifier',
              'rigid_body':'Blender original rigid-body world'},
    'source':{'file':source.name, 'sha256':source_sha},
    'program':{'file':Path(__file__).name, 'sha256':program_sha},
    'host':{'system':platform.system(), 'machine':platform.machine()},
    'scope':'Prescribed one-way window-linked force field, native cloth/contact, native rigid-body, native Cycles',
    'native_replay':{'cache':'unbaked','rule':'Recompute consecutive frames 1 through 240 before rendering. Direct arbitrary-frame scrubbing is not qualified.',
                     'window_owner':controller.name,'opening_property':'opening_fraction','field_strength_property':'wind_strength'},
    'not_claimed':['CFD','measured wind speed','two-way fabric/air coupling','qualified material constants',
                   'acoustics','humidity','temperature','Avery dynamics','Mac or DGX execution','founder acceptance'],
    'maximum_qualification_level':2,
    'performance_measured':True,
    'numerical_sanity':sanity,
    'preserved_source_objects':len(preserved),
    'physics':{'gravity_m_s2':9.80665, 'fps':24, 'frames':a.frames, 'quality':a.quality,
               'field_id':controller['field_id'], 'strength_native_units':a.wind_strength,
               'curtain_mass_kg':.45, 'paper_mass_kg':.005,
               'tension_damping':.05,'compression_damping':.05,'shear_damping':.05,'bending_damping':.01,
               'shared_field_receivers':['Native curtain','Native loose paper'],
               'rigid_body_wind_weight':float(scene.rigidbody_world.effector_weights.wind),
               'brass_reference':'Original independent rigid-body gravity/contact reference. Excluded from this uncalibrated cloth wind field; no claim of aerodynamic coupling.',
               'contact_metric':'Signed nearest distance to original evaluated collider triangle surfaces; negative means inside. No continuous collision or convergence proof.',
               'mass_basis':'Declared experiment inputs, not measured specimens'},
    'timing':{'simulation_seconds':sim_seconds, 'total_seconds':time.perf_counter()-started},
    'renders':rendered,
    'outputs':{name:sha(out/name) for name in ('measurements.json','native-cloth-frames.json','Window-Commissioning.blend','commission-window.source.py','numerical-sanity.json')}
}
(out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('COMMISSIONING_FINISHED',json.dumps(receipt),flush=True)
if sanity['state'] != 'PASS':
    raise RuntimeError('Numerical sanity held this run; retain the evidence and do not render or promote it.')
