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
    p.add_argument("--offline-qualified",action="store_true",help="Owner attests independently verified offline provider boundary")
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
    # Use only an already cached pinned image. Apple network none is supported from v0.6.0.
    command([exe,"image","inspect",a.image])
    if a.provider=="docker": cmd.insert(2,"--pull=never")
    else:
        # Apple run does not expose Docker\'s --pull=never. Use only a cached image
        # within a separately qualified offline provider boundary.
        if not a.offline_qualified: raise SystemExit("HOLD: qualify Apple provider offline before executing fixture")
    try:
        out=command(cmd,30)
        if out.strip()!="FIXTURE_OK": raise RuntimeError("unexpected fixture result")
        print(json.dumps({"state":"FIXTURE_PASSED_NOT_FULL_SANDBOX_PROOF","provider":a.provider,"image":a.image,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}))
    finally:
        subprocess.run(([exe,"rm","-f",name] if a.provider=="docker" else [exe,"delete","--force",name]),capture_output=True,timeout=15)
if __name__=="__main__": main()
