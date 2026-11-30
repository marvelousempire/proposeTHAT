#!/usr/bin/env python3
"""Bounded, networkless fixture runner. Never starts upstream code."""
import argparse, re, subprocess, shutil, json, datetime, uuid
def command(args, timeout=90):
    return subprocess.run(args, check=True, capture_output=True, text=True, timeout=timeout).stdout
def plan(provider, image, name):
    if not re.fullmatch(r"[a-zA-Z0-9./:_-]+@sha256:[a-f0-9]{64}", image):
        raise ValueError("Use an approved digest-pinned fixture image")
    if provider == "docker":
        return ["docker","run","--rm","--name",name,"--network","none","--read-only","--cap-drop","ALL","--security-opt","no-new-privileges","--memory","256m","--cpus","1","--pids-limit","64","--user","65534:65534",image,"/bin/sh","-c","test ! -e /root/.ssh && test ! -e /var/run/docker.sock && test ! -w / && echo FIXTURE_OK"]
    return ["container","run","--rm","--name",name,"--network","none","--read-only","--memory","256M","--cpus","1","--user","65534:65534",image,"/bin/sh","-c","test ! -e /root/.ssh && test ! -e /var/run/docker.sock && test ! -w / && echo FIXTURE_OK"]
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--provider",choices=["apple","docker"],required=True)
    p.add_argument("--image",required=True)
    p.add_argument("--execute",action="store_true")
    a=p.parse_args()
    name="proposethat-fixture-"+uuid.uuid4().hex[:12]
    cmd=plan(a.provider,a.image,name)
    if not a.execute:
        print(json.dumps({"state":"PLAN_ONLY","argv":cmd})); return
    exe=cmd[0]
    if not shutil.which(exe): raise SystemExit("HOLD: provider missing")
    helptext=command([exe,"run","--help"])
    for flag in ["--network","--read-only","--user","--memory","--cpus"]:
        if flag not in helptext: raise SystemExit("HOLD: provider flag unavailable: "+flag)
    # No implicit pulls. Apple network none semantics must be independently confirmed.
    if a.provider=="apple": raise SystemExit("HOLD: Apple no-network behavior must be proven for installed version; use approved provider-specific adapter")
    command([exe,"image","inspect",a.image])
    cmd.insert(2,"--pull=never")
    try:
        out=command(cmd,30)
        if out.strip()!="FIXTURE_OK": raise RuntimeError("unexpected fixture result")
        print(json.dumps({"state":"FIXTURE_PASSED_NOT_FULL_SANDBOX_PROOF","provider":a.provider,"image":a.image,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}))
    finally:
        subprocess.run([exe,"rm","-f",name],capture_output=True,timeout=15)
if __name__=="__main__": main()
