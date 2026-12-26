#!/bin/bash
set -euo pipefail
umask 077
[[ $# == 0 && $(uname -s) == Linux ]] || { echo 'HOLD: isolated Linux synthetic witness only.' >&2; exit 2; }
base=$(cd "$(dirname "$0")" && pwd)
for name in node sha256sum unshare mount setpriv chroot ldd timeout; do command -v "$name" >/dev/null || { echo "HOLD: missing $name" >&2; exit 1; }; done
(cd "$base" && sha256sum -c SOURCE.SHA256)
run=$(mktemp -d "${TMPDIR:-/tmp}/pineal-index-witness.XXXXXX")
mkdir "$run/input" "$run/output"
cp "$base/input/"{node-storage.ts,index-witness.mjs,probe.mjs} "$run/input/"
export CF_LAB_HOST_SENTINEL=must-not-reach-sandbox
printf 'Evidence directory: %s\n' "$run"
bash "$base/isolate.sh" "$run" probe > "$run/output/probe.json"
cat "$run/output/probe.json"
bash "$base/isolate.sh" "$run" index > "$run/output/index.stdout.json"
cat "$run/output/index.stdout.json"
printf 'PASS: synthetic derived-index witness only.\n'
