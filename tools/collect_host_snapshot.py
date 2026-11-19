#!/usr/bin/env python3
"""Local read-only machine snapshot for proposeTHAT. No SSH, sudo, downloads or effects.

The output is intended for PRIVATE local use. Never commit private machine snapshots.
"""
import argparse
import datetime as dt
import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

COMMANDS={
 "Darwin":{
  "mac_hardware":["system_profiler","SPHardwareDataType","-json"],
  "mac_memory":["sysctl","-n","hw.memsize"],
  "mac_disks":["df","-kP"]},
 "Linux":{
  "linux_memory":["free","-b"],
  "linux_disks":["lsblk","-J","-o","NAME,SIZE,TYPE,MOUNTPOINT,TRAN"],
  "nvidia":["nvidia-smi","--query-gpu=name,memory.total,memory.used,utilization.gpu,temperature.gpu","--format=csv,noheader,nounits"]}
}

def run_exact(argv):
    if not shutil.which(argv[0]):
        return {"state":"unavailable","command":argv[0]}
    try:
        p=subprocess.run(argv,capture_output=True,text=True,timeout=8,check=False)
        return {"state":"ok" if p.returncode==0 else "failed",
                "exit_code":p.returncode,
                # Never capture stderr, which may include machine-specific paths.
                "stdout":p.stdout[:30000] if p.returncode==0 else ""}
    except (OSError,subprocess.TimeoutExpired):
        return {"state":"failed","command":argv[0]}

def collect():
    osname=platform.system()
    snapshot={
      "schema":"proposethat.host-snapshot/v1",
      "observed_at":dt.datetime.now(dt.timezone.utc).isoformat(),
      "host_id":None, # Assigned by YouSirJuan / NetworkTHAT after authenticated identity check.
      "os":osname,
      "architecture":platform.machine(),
      "cpu_count":os.cpu_count(),
      "runtime_locations":{name:bool(shutil.which(name)) for name in
        ("python3","rustc","cargo","go","node","ffmpeg","llama-cli","llama-server","mlx_lm.server","nvidia-smi","nvcc")},
      "observations":{}
    }
    for key,argv in COMMANDS.get(osname,{}).items():
        snapshot["observations"][key]=run_exact(argv)
    return snapshot

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True,help="Local PRIVATE destination; refuse overwrite")
    a=p.parse_args()
    target=a.output.expanduser()
    if target.exists(): raise SystemExit("Refusing to overwrite prior snapshot")
    target.parent.mkdir(parents=True,exist_ok=True)
    # Restrictive permissions from creation; do not leak local hardware detail to Git.
    fd=os.open(str(target),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    try:
        with os.fdopen(fd,"w") as stream:
            json.dump(collect(),stream,indent=2)
            stream.write("\n")
    except Exception:
        target.unlink(missing_ok=True)
        raise
    print("Read-only snapshot stored privately:",target)
    print("No machine identity granted; owner validation and freshness check still required.")

if __name__=="__main__": main()
