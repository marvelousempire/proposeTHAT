#!/bin/bash
set -euo pipefail
umask 077
[[ $# == 0 ]] || { echo 'HOLD: synthetic witness accepts no caller inputs.' >&2; exit 2; }
[[ $(uname -s) == Linux ]] || { echo 'HOLD: this experiment requires an approved Linux sandbox host.' >&2; exit 1; }
base=$(cd "$(dirname "$0")" && pwd)
for name in node sha256sum unshare mount setpriv chroot ldd timeout; do command -v "$name" >/dev/null || { echo "HOLD: missing $name" >&2; exit 1; }; done
(cd "$base" && sha256sum -c SOURCE.SHA256)
run=$(mktemp -d "${TMPDIR:-/tmp}/cf-local-witness.XXXXXX")
mkdir "$run/input" "$run/output"
cp "$base/input/"{node-storage.ts,witness.mjs,probe.mjs} "$run/input/"
export CF_LAB_HOST_SENTINEL=must-not-reach-sandbox
printf 'Evidence directory: %s\n' "$run"
for phase in probe write reopen reopen; do
  label=$phase
  if [[ $phase == reopen && -f "$run/output/reopen.json" ]]; then label=reopen-repeat; fi
  bash "$base/isolate.sh" "$run" "$phase" > "$run/output/$label.json"
  cat "$run/output/$label.json"
done
sha256sum "$run/output/workspace.sqlite"
printf 'PASS: isolated donor witness only; no production receiving or cloud execution.\n'
