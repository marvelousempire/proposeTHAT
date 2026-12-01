#!/usr/bin/env python3
"""Local, evidence-gated OCI lifecycle. No global runtime installation or remote dispatch."""
import argparse, fcntl, hashlib, json, os, pathlib, re, shutil, subprocess, tempfile, time, uuid

class Hold(RuntimeError): pass

def require(condition, reason):
    if not condition: raise Hold(reason)

def sha(data): return hashlib.sha256(data).hexdigest()
def read(path): return json.loads(path.read_text())
def digest_tree(root):
    rows=[]
    for p in sorted(root.rglob('*')):
        require(not p.is_symlink(), 'symlink in build context')
        require(p.is_file() or p.is_dir(), 'special file in build context')
        if p.is_file(): rows.append([p.relative_to(root).as_posix(),sha(p.read_bytes())])
    require(rows, 'empty context')
    return sha(json.dumps(rows,separators=(',',':')).encode())

def commands(provider, name, image, base, context, smoke, cpu, memory):
    require(provider in ('apple','docker'), 'unsupported provider')
    exe='container' if provider=='apple' else 'docker'
    common=['--name',name,'--network','none','--read-only','--user','65534:65534','--cpus',str(cpu),'--memory',str(memory)+'m']
    build=[exe,'build','--build-arg','BASE_IMAGE='+base,'--tag',image]
    if provider=='docker':
        build+=['--network','none','--pull=false']
        common+=['--pull=never','--cap-drop','ALL','--security-opt','no-new-privileges','--pids-limit','64']
    return {'build':build+[str(context)],'start':[exe,'run','-d']+common+[image],
            'status':[exe,'inspect',name], 'test':[exe,'exec','--user','65534:65534',name]+smoke,
            'stop':[exe,'stop',name], 'remove':[exe,'rm',name], 'image':[exe,'image','inspect',image]}

def call(argv, timeout=120):
    return subprocess.run(argv,check=True,capture_output=True,text=True,timeout=timeout).stdout

def save(path, data):
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    with os.fdopen(fd,'w') as f: json.dump(data,f,indent=2); f.write('\n')
    os.replace(tmp,path)

def validate(plan, approval, context):
    require(plan.get('schema')=='proposethat.runtime/v1','invalid plan schema')
    require(isinstance(plan.get('id'),str) and re.fullmatch(r'[a-z0-9][a-z0-9-]{1,63}',plan['id']), 'invalid experiment ID')
    require(isinstance(plan.get('revision'),str) and re.fullmatch(r'[0-9a-f]{40}',plan['revision']), 'source not pinned')
    require(isinstance(plan.get('base_image'),str) and re.fullmatch(r'[a-zA-Z0-9./:_-]+@sha256:[0-9a-f]{64}',plan['base_image']), 'base image not pinned')
    require(type(plan.get('cpu')) is int and 1<=plan['cpu']<=4,'invalid CPU budget')
    require(type(plan.get('memory_mb')) is int and 64<=plan['memory_mb']<=4096,'invalid memory budget')
    require(isinstance(plan.get('smoke'),list) and plan['smoke'] and all(isinstance(s,str) and s for s in plan['smoke']), 'missing smoke command')
    require(plan.get('network')=='none','only networkless runtime is supported')
    require(isinstance(plan.get('expected_stdout'),str) and plan['expected_stdout'], 'missing expected result')
    require(approval.get('plan_sha256')==sha(json.dumps(plan,sort_keys=True).encode()),'approval does not bind plan')
    require(approval.get('context_sha256')==digest_tree(context),'approval does not bind context')
    require(all(isinstance(approval.get(k),str) and approval[k].strip() for k in ('owner','sandbox_receipt','source_audit_receipt','offline_build_receipt','provider_version')), 'missing independent owner evidence references')
    require(approval.get('provider') in ('apple','docker'),'provider not approved')

def preflight(provider, approved_version):
    exe='container' if provider=='apple' else 'docker'
    require(shutil.which(exe),'provider not installed')
    require(not os.environ.get('DOCKER_HOST') and not os.environ.get('DOCKER_CONTEXT'),'explicit remote/alternate Docker endpoint not allowed')
    if provider=='docker':
        endpoint=call(['docker','context','inspect','--format','{{.Endpoints.docker.Host}}']).strip()
        require(endpoint.startswith('unix://'),'Docker context must be local Unix socket')
    version=call([exe,'--version']).strip()
    require(version==approved_version,'provider version changed; requalify')
    helptext=call([exe,'run','--help'])
    for flag in ('--network','--read-only','--user','--cpus','--memory'):
        require(flag in helptext,'missing runtime capability: '+flag)
    return exe

def main():
    p=argparse.ArgumentParser(); p.add_argument('action',choices=['hash','build','start','status','test','stop','go']); p.add_argument('--plan',type=pathlib.Path,required=True); p.add_argument('--context',type=pathlib.Path,required=True); p.add_argument('--approval',type=pathlib.Path); p.add_argument('--state',type=pathlib.Path,required=True); a=p.parse_args()
    plan=read(a.plan); context=a.context.resolve()
    if a.action=='hash':
        print(json.dumps({'plan_sha256':sha(json.dumps(plan,sort_keys=True).encode()),'context_sha256':digest_tree(context)})); return
    require(a.approval is not None,'private owner approval required')
    require(a.approval.is_file() and not a.approval.is_symlink() and a.approval.stat().st_mode & 0o077 == 0,'approval must be private (chmod 600)')
    approval=read(a.approval); validate(plan,approval,context); provider=approval['provider']; exe=preflight(provider,approval['provider_version'])
    a.state.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    require(not a.state.is_symlink() and not a.state.parent.is_symlink(),'state must not be a symlink')
    require(a.state.parent.stat().st_mode & 0o077 == 0,'state directory must be private')
    lockpath=a.state.with_suffix('.lock')
    fd=os.open(lockpath,os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW,0o600)
    lock=os.fdopen(fd,'w'); fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    if a.state.exists():
        state=read(a.state); require(state['plan_sha256']==approval['plan_sha256'] and state['context_sha256']==approval['context_sha256'] and state['provider']==provider,'state does not match approved inputs')
    else:
        require(a.action in ('build','go'),'no experiment state; build first')
        state={'name':'pt-'+plan['id']+'-'+uuid.uuid4().hex[:12],'plan_sha256':approval['plan_sha256'],'context_sha256':approval['context_sha256'],'provider':provider,'stage':'planned'}
        save(a.state,state)
    name=state['name']; require(re.fullmatch(r'pt-'+re.escape(plan['id'])+r'-[0-9a-f]{12}',name),'invalid owned container name')
    image='proposethat/'+name+':local'; cmds=commands(provider,name,image,plan['base_image'],context,plan['smoke'],plan['cpu'],plan['memory_mb'])
    def step(action):
        start=time.monotonic()
        if action=='build':
            require(state['stage'] in ('planned','built','stopped'),'stop experiment before rebuild')
            call([exe,'image','inspect',plan['base_image']]); call(cmds['build'],600); state['image_inspect_sha256']=sha(call(cmds['image']).encode()); state['stage']='built'; state.pop('smoke_receipt',None)
        elif action=='start':
            require(state['stage'] in ('built','stopped'),'build first or stop existing trial')
            require(state['image_inspect_sha256']==sha(call(cmds['image']).encode()),'image changed')
            state['stage']='starting'; save(a.state,state); call(cmds['start']); state['stage']='running'
        elif action=='test':
            require(state['stage'] in ('running','smoke-passed'),'start first')
            out=call(cmds['test'],30); require(out.strip()==plan.get('expected_stdout'),'smoke output mismatch'); state['stage']='smoke-passed'; state['smoke_receipt']={'stdout_sha256':sha(out.encode()),'utc_epoch':time.time()}
        elif action=='status':
            print(call(cmds['status']))  # private, actual provider inspection
        elif action=='stop':
            require(state['stage'] in ('starting','running','smoke-passed'),'no running owned trial recorded'); call(cmds['stop']); call(cmds['remove']); state['stage']='stopped'
        state['last_action']=action; state['elapsed_seconds']=round(time.monotonic()-start,3); state['utc_epoch']=time.time(); save(a.state,state)
    if a.action=='go':
        try:
            step('build'); step('start'); step('test')
        finally:
            if state['stage'] in ('starting','running','smoke-passed'): step('stop')
    else: step(a.action)
    print(json.dumps(state,indent=2))
if __name__=='__main__':
    try: main()
    except (Hold,OSError,ValueError,subprocess.SubprocessError) as e: raise SystemExit('HOLD: '+str(e))
