#!/bin/bash
set -euo pipefail
umask 077
[[ $(uname -s) == Linux ]] || { echo 'HOLD: use an approved isolated Linux host; no automatic fallback.' >&2; exit 1; }
[[ $# == 2 ]] || exit 2
base=$1; phase=$2
case "$phase" in probe|write|reopen) ;; *) exit 2;; esac
[[ -d "$base/input" && -d "$base/output" ]] || exit 2
root=$(mktemp -d /tmp/cf-root.XXXXXX)
trap 'rm -rf "$root"' EXIT
node=$(command -v node)
setpriv=$(command -v setpriv)
timeout --kill-after=3s 30s unshare --user --map-root-user --mount --net --pid --fork --kill-child=SIGKILL bash -c '
set -euo pipefail
root=$1; base=$2; node=$3; setpriv=$4; phase=$5
mount --make-rprivate /
mount -t tmpfs -o size=160m tmpfs "$root"
mkdir -p "$root/bin" "$root/input" "$root/output" "$root/tmp"
cp "$node" "$root/bin/node"; cp "$setpriv" "$root/bin/setpriv"
for bin in "$node" "$setpriv"; do
  ldd "$bin" | awk '\''/=> \// {print $3} /^\s*\// {print $1} /\/lib64\/ld-linux/ {for(i=1;i<=NF;i++) if($i ~ /^\//)print $i}'\'' | sort -u | while read -r lib; do mkdir -p "$root$(dirname "$lib")"; cp -L "$lib" "$root$lib"; done
done
mount --bind "$base/input" "$root/input"; mount -o remount,bind,ro "$root/input"
mount --bind "$base/output" "$root/output"
ulimit -t 20 -f 32768 -n 128
args=(/input/witness.mjs "$phase")
if [[ $phase == probe ]]; then args=(/input/probe.mjs); fi
exec env -i PATH=/usr/sbin:/usr/bin:/sbin:/bin HOME=/tmp chroot "$root" /bin/setpriv --bounding-set=-all --no-new-privs /bin/node --experimental-strip-types "${args[@]}"
' _ "$root" "$base" "$node" "$setpriv" "$phase"
