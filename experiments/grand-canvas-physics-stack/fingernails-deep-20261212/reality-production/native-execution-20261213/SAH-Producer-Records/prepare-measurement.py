"""Prepare actual native-run timing for SAH's existing benchmark contract.

This creates a schema-validated producer record. It does not install, invoke,
or impersonate the SAH runtime, and one sample does not rank engines.
"""
from pathlib import Path
import argparse, hashlib, json
from jsonschema import Draft202012Validator, FormatChecker

p=argparse.ArgumentParser()
p.add_argument('--execution',type=Path,required=True)
p.add_argument('--runtime',type=Path,required=True)
p.add_argument('--receipt',type=Path,required=True)
p.add_argument('--schema',type=Path,required=True)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args()
if a.out.exists(): raise SystemExit('Use a new output path.')
digest=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
e=json.loads(a.execution.read_text()); r=json.loads(a.runtime.read_text())
assert e['returnCode']==0, 'Failed process is not a successful benchmark.'
record={
 'schema':'systems-activity-health.benchmark-run/v1',
 'id':'native-engine-'+digest(a.execution)[:16],
 'target_id':'observed-linux-x86_64-cpu',
 'plan_id':'BOOM-9E30C8DD9E11',
 'method':'Actual completed process elapsed time from perf_counter; recorded exact command and artifact hashes. Single observation, not a comparative benchmark.',
 'workload_digest':'sha256:'+hashlib.sha256(json.dumps(e['command'],separators=(',',':')).encode()).hexdigest(),
 'environment_digest':'sha256:'+digest(a.runtime),
 'hardware':'; '.join(d['name']+' ('+d['type']+')' for d in r['devices']),
 'software':'Blender '+r['blender']+'; original native engine',
 'mode':'bounded-approved', 'warm_state':'not-applicable',
 'started_at':e['startedAt'], 'ended_at':e['finishedAt'],
 'samples':[e['wallSeconds']], 'metric':'process_wall_time', 'unit':'s',
 'source':a.execution.name+' sha256:'+digest(a.execution),
 'privacy':'private', 'comparable_to':None,
 'comparison_notes':'Received as a producer record only. SAH runtime uncommissioned here; no Mac/DGX, visual or physics acceptance, engine ranking, statistical distribution, or performance winner follows.',
 'result_digest':'sha256:'+digest(a.receipt)
}
Draft202012Validator(json.loads(a.schema.read_text()),format_checker=FormatChecker()).validate(record)
a.out.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'schema_valid':True,'runtime_ingested':False,'out':a.out.name,'sha256':digest(a.out)}))
