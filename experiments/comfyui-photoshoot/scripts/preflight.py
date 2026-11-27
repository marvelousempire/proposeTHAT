#!/usr/bin/env python3
"""Read-only host qualification for ComfyUI Photoshoot. No imports of untrusted app code."""
import argparse,json,platform,sys
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("--comfy-root",type=Path,help="Explicit existing ComfyUI checkout, no guessing")
a=p.parse_args()
facts={"schema":"proposethat.photoshoot-preflight/v1","host_os":platform.system(),"host_arch":platform.machine(),"python":platform.python_version(),"python_supported":sys.version_info>=(3,10),"comfy_root_given":bool(a.comfy_root),"comfy_root_exists":False,"comfy_checkout_signals":False,"photoshoot_present":False,"ready_for_install":False,"runtime_tested":False}
if a.comfy_root:
 r=a.comfy_root.expanduser().resolve()
 facts["comfy_root_exists"]=r.is_dir()
 facts["comfy_checkout_signals"]=(r/"custom_nodes").is_dir() and (r/"main.py").is_file()
 facts["photoshoot_present"]=(r/"custom_nodes"/"ComfyUI-Photoshoot"/"__init__.py").is_file()
 facts["ready_for_install"]=facts["python_supported"] and facts["comfy_checkout_signals"] and not facts["photoshoot_present"]
print(json.dumps(facts,indent=2))
if not facts["python_supported"] or not facts["comfy_checkout_signals"]:
 raise SystemExit(2)
