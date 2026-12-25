#!/usr/bin/env python3
"""Read-only, local inventory. No login, installation, licenses or secrets read."""
import shutil, subprocess, platform, json, pathlib, os, sys, datetime, importlib.metadata
from glob import glob
def run(args, timeout=12):
    try:
        x=subprocess.run(args, capture_output=True,text=True,timeout=timeout)
        return {'exit':x.returncode,'stdout':x.stdout.strip()[:3500],'stderr':x.stderr.strip()[:500]}
    except (OSError,subprocess.TimeoutExpired) as e: return {'error':type(e).__name__}
def check(names, patterns=(), version=None):
    hits=sorted(set([p for n in names if (p:=shutil.which(n))]+[p for pat in patterns for p in glob(os.path.expanduser(pat)) if pathlib.Path(p).exists()]))
    out={'paths':hits,'status':'found_unqualified' if hits else 'not_found_in_searched_locations'}
    if version and (p:=shutil.which(names[0])):
        result=run([p,*version]);out['version_probe']=result
        if result.get('exit')==0 and result.get('stdout'): out['status']='version_reported_not_qualified'
    return out
engines={
 'Go compiler':check(['go'],version=['version']),
 'Node.js':check(['node'],version=['--version']),
 'Blender':check(['blender'],['/Applications/Blender.app/Contents/MacOS/Blender','~/Applications/Blender.app/Contents/MacOS/Blender','/opt/blender*/blender'],['--version']),
 'Houdini FX':check(['houdini','hython'],['/Applications/Houdini*','~/Applications/Houdini*','/opt/hfs*']),
 'ZBrush':check(['zbrush'],['/Applications/Maxon ZBrush*','/Applications/ZBrush*']),
 'Faceform Wrap / ZWrap':check(['Wrap','wrap','ZWrap'],['/Applications/Faceform*','/Applications/Wrap*','/opt/Faceform*']),
 'Substance Painter':check(['Adobe Substance 3D Painter','substance-painter'],['/Applications/Adobe Substance 3D Painter*','/opt/Adobe/Adobe_Substance_3D_Painter*']),
 'Metashape':check(['metashape'],['/Applications/Metashape*','/opt/metashape*']),
 'Marvelous Designer':check(['MarvelousDesigner'],['/Applications/Marvelous Designer*']),
 'Unreal / MetaHuman':check(['UnrealEditor'],['/Users/Shared/Epic Games/UE_*','/Applications/Unreal*','/opt/UnrealEngine*']),
 'COLMAP':check(['colmap']),
 'OpenUSD':check(['usdchecker','usdview']),
 'NVIDIA GPU driver':check(['nvidia-smi'],version=['--query-gpu=name,driver_version,memory.total','--format=csv,noheader'])
}
packages={}
for name in ['torch','smplx','warp-lang','newton','libuipc','sam2','mediapipe','pxr','usd-core','mlx','vllm']:
    try: packages[name]={'version':importlib.metadata.version(name),'status':'distribution_metadata_only'}
    except importlib.metadata.PackageNotFoundError: packages[name]={'status':'not_in_this_python_environment'}
data={'schema':'avery.host.inventory/v1','timestamp':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':sys.argv[1] if len(sys.argv)>1 else 'local_unidentified','os':platform.platform(),'machine':platform.machine(),'python':sys.version.split()[0],'engines':engines,'python_distributions':packages,'scope':'PATH, selected application directories, current Python only; presence not licensing, compatibility, GPU capability or successful production.'}
if platform.system()=='Darwin': data['hardware']=run(['sysctl','-n','hw.model','hw.memsize']);data['os_version']=run(['sw_vers'])
elif platform.system()=='Linux': data['cpu']=run(['uname','-m']);data['memory']=run(['head','-1','/proc/meminfo'])
print(json.dumps(data,indent=2))
