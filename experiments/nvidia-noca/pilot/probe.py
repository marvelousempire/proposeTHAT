"""Exercise the exact upstream NOCA terminal ASGI app, with an actual Bash subprocess.
This is not the Approval Engine; all credentials are disposable fixture credentials.
Never use real user files or an active terminal session.
"""
import asyncio
import hashlib
import json
import os
from pathlib import Path
import secrets
import resource
import socket
import sys
import time
import httpx
import importlib.metadata

PIN = '532a0fc983640b6540d47e6d6e0007792c27620c'
ROOT = Path('/work')
checks = []

def require(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

async def main():
    # Check actual containment before importing the upstream application.
    require('host home and workspace absent', not Path('/workspace').exists() and not Path('/root').exists())
    status=Path('/proc/self/status').read_text()
    require('no effective capabilities and no new privileges', 'CapEff:\t0000000000000000' in status and 'NoNewPrivs:\t1' in status)
    require('fresh PID namespace', os.getpid()==1)
    require('memory CPU and file limits', resource.getrlimit(resource.RLIMIT_AS)[0]==536870912 and resource.getrlimit(resource.RLIMIT_CPU)[0]==10 and resource.getrlimit(resource.RLIMIT_FSIZE)[0]==8388608)
    require('bounded temporary filesystem', os.statvfs('/work').f_blocks*os.statvfs('/work').f_frsize <= 33554432)
    try:
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
            sock.settimeout(.1); sock.connect(('192.0.2.1',80))
    except OSError: checks.append('external network unavailable')
    else: raise AssertionError('network isolation failed')
    import main as noca
    from core.lifespan import get_terminal_service
    token = secrets.token_hex(32)
    os.umask(0o077)
    (ROOT/'test-token').write_text('sha256:'+hashlib.sha256(token.encode()).hexdigest())
    os.environ['NOCA_SERVICE_AUTH_TOKEN_FILE'] = str(ROOT/'test-token')
    os.environ['NOCA_SERVICE_CREDENTIAL_FORMAT'] = 'sha256-v1'
    os.environ['NOCA_SERVICE_AUTH_PUBLIC_DOCS'] = 'false'
    fixture = ROOT/'result.txt'
    async with noca.app.router.lifespan_context(noca.app):
        transport = httpx.ASGITransport(app=noca.app)
        async with httpx.AsyncClient(transport=transport,base_url='http://fixture.invalid') as client:
            auth = {'Authorization':'Bearer '+token}
            require('unauthenticated rejected', (await client.get('/health')).status_code == 401)
            require('wrong credential rejected', (await client.get('/health',headers={'Authorization':'Bearer incorrect'})).status_code == 403)
            require('docs protected', (await client.get('/docs')).status_code == 401)
            h=await client.get('/health',headers=auth)
            require('real application health', h.status_code==200 and h.json()['status']=='healthy')
            # A fixed command, not user/model-provided Bash. Check actual effect independently.
            start=time.perf_counter()
            r=await client.post('/command/execute',headers=auth,json={'command':"printf '%s\\n' 'NOCA-SANDBOX-OK' > /work/result.txt; printf '%s' 'written'",'timeout':3,'working_directory':'/work'})
            elapsed_ms=round((time.perf_counter()-start)*1000,2)
            require('real bash command returned',r.status_code==200 and r.json()['success'] and r.json()['return_code']==0 and r.json()['output']=='written')
            require('actual file effect independently read',fixture.read_bytes()==b'NOCA-SANDBOX-OK\n')
            r=await client.post('/file/read',headers=auth,json={'path':str(fixture),'encoding':'utf-8'})
            require('real upstream file read',r.status_code==200 and r.json()['output']=='NOCA-SANDBOX-OK\n')
            r=await client.post('/file/write',headers=auth,json={'path':str(fixture),'content':'NOCA-SECOND-OK\n','encoding':'utf-8'})
            require('upstream file write',r.status_code==200 and r.json()['success'] and fixture.read_bytes()==b'NOCA-SECOND-OK\n')
            r=await client.post('/file/read',headers=auth,json={'path':'/workspace/host-fixture.txt'})
            require('host workspace inaccessible',r.status_code==404)
            r=await client.post('/file/write',headers=auth,json={'path':'/usr/NOCA-WRITE-REFUSED','content':'not allowed'})
            require('host runtime read-only',r.status_code==400)
            r=await client.post('/command/execute',headers=auth,json={'command':'false','timeout':3})
            require('real nonzero shell result',r.status_code==200 and not r.json()['success'] and r.json()['return_code']==1)
            r=await client.post('/command/execute-async',headers=auth,json={'command':"printf '%s' 'async-ok'",'timeout':3})
            require('async accepted',r.status_code==200 and bool(r.json()['operation_id']))
            op=r.json()['operation_id']
            for _ in range(40):
                r=await client.get('/operation/'+op,headers=auth)
                if r.json()['status'] in ('completed','failed','cancelled'):break
                await asyncio.sleep(.05)
            require('async result observed',r.json()['status']=='completed' and r.json()['result']['output']=='async-ok')
            # Deliberate fixed timeout: no external side effect; read state and then issue a distinct command.
            r=await client.post('/command/execute',headers=auth,json={'command':'sleep 0.5','timeout':0.1})
            require('timeout returned failure',r.status_code==200 and not r.json()['success'] and 'timed out' in r.json()['error'])
            require('prior file unchanged after timeout',fixture.read_bytes()==b'NOCA-SECOND-OK\n')
            r=await client.post('/command/execute',headers=auth,json={'command':"printf '%s' 'recovered'",'timeout':3})
            require('new shell returns distinct result',r.status_code==200 and r.json()['success'] and r.json()['output']=='recovered')
            # No repeat after uncertain effect. Close the one shell owned by this fixture.
            get_terminal_service()._close_session()
            require('fixture shell closed',get_terminal_service()._process is None)
    print(json.dumps({'scope':'upstream terminal ASGI and real sandbox Bash/file actions; no HTTPS socket, OpenShell, desktop, browser, model, or production Approval Engine','revision':PIN,'checks':checks,'passed':len(checks),'fixed_command_ms_single_observation':elapsed_ms,'dependencies':{x:importlib.metadata.version(x) for x in ['fastapi','pydantic','httpx','uvicorn']},'python':sys.version.split()[0]},sort_keys=True))

if __name__=='__main__':asyncio.run(main())
