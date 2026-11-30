#!/bin/bash
# Source receiving + bounded smoke only with pre-existing independently qualified owner approval.
set -euo pipefail
umask 077
here="$(cd "$(dirname "$0")" && pwd -P)"
root="$(cd "$here/../.." && pwd -P)"
private="$HOME/.proposethat/private/xray-mirror"
mode="${1:---prepare}"
case "$mode" in --prepare|--run) ;; *) echo "Usage: bash receive-demo.sh [--prepare|--run]" >&2; exit 2;; esac
if [[ -L "$private" ]]; then echo "HOLD: private directory is a symlink" >&2; exit 1; fi
mkdir -p "$private"
chmod 700 "$private"
python3 "$here/verify_demo.py"
context="$private/context"
if [[ ! -e "$context" ]]; then
  stage="$(mktemp -d "$private/stage.XXXXXXXX")"
  trap 'if [[ -n "${stage:-}" ]]; then rm -rf -- "$stage"; fi' EXIT
  cp "$here/container/Dockerfile" "$here/container/serve.py" "$stage/"
  cp -R "$here/container/site" "$stage/site"
  python3 - "$stage" "$context" <<'PY'
import os,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
if dst.exists() or dst.is_symlink(): raise SystemExit("HOLD: context already exists")
os.rename(src,dst)
PY
  stage=""
fi
if [[ ! -d "$context" || -L "$context" ]]; then echo "HOLD: invalid existing context" >&2; exit 1; fi
# Never overwrite an existing plan or approval. Verify existing staged context matches the source.
python3 - "$here/container" "$context" <<'PY'
import hashlib,pathlib,sys
a,b=map(pathlib.Path,sys.argv[1:])
def files(root, source):
    paths=[root/"Dockerfile",root/"serve.py",*(root/"site").rglob("*")]
    result={}
    for p in paths:
        if p.is_symlink(): raise SystemExit("HOLD: symlink in context")
        if p.is_file(): result[p.relative_to(root).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    if not source:
        extra={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() or p.is_symlink()}-set(result)
        if extra: raise SystemExit("HOLD: extra context files")
    return result
if files(a,True)!=files(b,False): raise SystemExit("HOLD: staged context differs; preserve it and review manually")
PY
plan="$private/runtime.json"
if [[ ! -e "$plan" && ! -L "$plan" ]]; then (set -o noclobber; cat "$here/container/runtime.json" > "$plan"); fi
if [[ ! -f "$plan" || -L "$plan" ]]; then echo "HOLD: invalid runtime plan" >&2; exit 1; fi
cmp -s "$here/container/runtime.json" "$plan" || { echo "HOLD: plan differs; preserve existing owner work and review" >&2; exit 1; }
runtime="$root/tools/experiment_runtime.py"
state="$private/state.json"
approval="$private/approval.json"
printf 'Private context: %s\n' "$context"
python3 "$runtime" hash --plan "$plan" --context "$context" --state "$state"
if [[ "$mode" == --prepare ]]; then
  printf 'SOURCE_STAGED; NO CONTAINER OR CAMERA EXECUTED. Owner must independently qualify provider, cached base and builder and supply private approval.json.\n'
  exit 0
fi
if [[ ! -f "$approval" || -L "$approval" ]]; then echo "HOLD: independent private approval.json is missing" >&2; exit 1; fi
python3 "$runtime" go --plan "$plan" --context "$context" --approval "$approval" --state "$state"
printf 'STATIC_SMOKE_ONLY; browser rendering and live camera acceptance remain separate.\n'
