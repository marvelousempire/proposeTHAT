"""Create missing per-experiment environment files without running or downloading anything."""
import argparse, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parents[1]

def create(root, slug, write=False):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{1,63}',slug): raise ValueError('invalid experiment ID')
    folder=root/'experiments'/slug
    m=json.loads((folder/'manifest.json').read_text())
    if m.get('id')!=slug: raise ValueError('manifest identity mismatch')
    revision=m.get('upstream',{}).get('revision')
    plan={'schema':'proposethat.container-plan/v1','experiment':slug,'source_revision':revision,'provider_candidates':['apple','docker'],'base_image':None,'network':'none','memory_mb':None,'cpu':None,'host_mounts':[],'public_ports':[],'state':'hold','blockers':['owner chooses OCI or qualified native boundary','audit source and dependencies','qualify provider and offline builder','write candidate-specific recipe and functional test']}
    runtime={'schema':'proposethat.runtime/v1','id':slug,'revision':revision,'base_image':None,'cpu':None,'memory_mb':None,'network':'none','smoke':[],'expected_stdout':None}
    target=folder/'container'; results={}
    if target.is_symlink(): raise ValueError('container path is a symlink')
    for name,data in [('plan.json',plan),('runtime.json',runtime)]:
        path=target/name
        if path.exists() or path.is_symlink(): results[name]='preserved'; continue
        results[name]='created' if write else 'would-create'
        if write:
            target.mkdir(exist_ok=True)
            with path.open('x') as f: json.dump(data,f,indent=2); f.write('\n')
    return results

def main():
    p=argparse.ArgumentParser(); p.add_argument('experiment'); p.add_argument('--write',action='store_true'); a=p.parse_args(); print(json.dumps(create(ROOT,a.experiment,a.write),indent=2))
if __name__=='__main__': main()
