"""Measure original Blender/Bullet gravity and contact against a predeclared vacuum drop.

Run on the retained source room, not on a rendered image. The material/contact
model is a declared experiment; this does not qualify the physical room as a whole.
"""
import argparse
import hashlib
import json
import math
import platform
import sys
import time
from pathlib import Path
import bpy

p = argparse.ArgumentParser()
p.add_argument('--out', required=True)
p.add_argument('--fps', type=int, default=240)
a = p.parse_args(sys.argv[sys.argv.index('--')+1:])
out = Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
source = Path(bpy.data.filepath)
scene = bpy.context.scene
g = 9.80665; height = 1.0; floor = .54; radius = .105
expected_time = math.sqrt(2*height/g)
expected_speed = math.sqrt(2*g*height)
criteria = {'drop_height_m':height, 'gravity_m_s2':g, 'expected_contact_s':expected_time,
            'expected_inbound_speed_m_s':expected_speed,
            'contact_time_relative_error_max':.01,
            'inbound_speed_relative_error_max':.01,
            'maximum_penetration_m':.002, 'settled_centre_error_m':.002,
            'purpose':'Vacuum rigid-body and planar-contact reference only',
            'excluded':['cloth','real air','acoustics','real material restitution','whole-room qualification']}
(out/'predeclared-reference.json').write_text(json.dumps(criteria,indent=2)+'\n')
scene.frame_start=1; scene.frame_end=a.fps*2+1
scene.render.fps=a.fps; scene.gravity=(0,0,-g)
scene.rigidbody_world.point_cache.frame_start=1
scene.rigidbody_world.point_cache.frame_end=scene.frame_end
scene.rigidbody_world.substeps_per_frame=5
scene.rigidbody_world.solver_iterations=40
ball=bpy.data.objects['Hollow brass drop object']
ball.location=(.31,-.73,floor+radius+height)
ball.rigid_body.linear_damping=0
ball.rigid_body.angular_damping=0
ball.rigid_body.mass=.42
ball.rigid_body.friction=.48
ball.rigid_body.restitution=.32
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Gravity-Reference.blend'),compress=True)
start=time.perf_counter(); rows=[]
for frame in range(1,scene.frame_end+1):
    scene.frame_set(frame)
    deps=bpy.context.evaluated_depsgraph_get()
    z=float(ball.evaluated_get(deps).matrix_world.translation.z)
    rows.append({'frame':frame,'time_s':(frame-1)/a.fps,'centre_z_m':z})
duration=time.perf_counter()-start
# Contact is the first near-table centre sample; the uncertainty is one frame.
contact=next(i for i,r in enumerate(rows) if r['centre_z_m']<=floor+radius+.0005)
# Use the last entirely precontact difference, referenced at its midpoint.
v=(rows[contact-1]['centre_z_m']-rows[contact-2]['centre_z_m'])*a.fps
mid=(rows[contact-1]['time_s']+rows[contact-2]['time_s'])/2
estimated_impact_speed=-v+g*(expected_time-mid)
time_error=abs(rows[contact]['time_s']-expected_time)/expected_time
speed_error=abs(estimated_impact_speed-expected_speed)/expected_speed
penetration=max(0,floor+radius-min(r['centre_z_m'] for r in rows))
settled_error=abs(rows[-1]['centre_z_m']-(floor+radius))
checks={'contact_time':time_error<=.01,'inbound_speed':speed_error<=.01,
        'penetration':penetration<=.002,'settled_centre':settled_error<=.002}
receipt={'schema':'dream-machine.native-gravity-reference/v1',
 'engine':'Blender '+bpy.app.version_string+' original rigid body (Bullet)',
 'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'host':{'system':platform.system(),'machine':platform.machine()},
 'reference':criteria, 'fps':a.fps,'substeps_per_frame':5,
 'measured':{'contact_time_s':rows[contact]['time_s'],'contact_time_uncertainty_s':1/a.fps,
             'precontact_speed_m_s':-v,'precontact_midpoint_s':mid,
             'gravity_extrapolated_inbound_speed_m_s':estimated_impact_speed,
             'contact_time_relative_error':time_error,'inbound_speed_relative_error':speed_error,
             'maximum_penetration_m':penetration,'settled_centre_error_m':settled_error,
             'simulation_seconds':duration},
 'checks':checks,'pass':all(checks.values()),
 'claim':'This specimen only; no real-material, visual, device, or whole-room qualification'}
(out/'trajectory.json').write_text(json.dumps(rows,indent=2)+'\n')
(out/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('GRAVITY_REFERENCE',json.dumps(receipt),flush=True)
if not all(checks.values()): raise RuntimeError('Reference criteria failed')
