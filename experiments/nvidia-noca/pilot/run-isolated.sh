#!/usr/bin/env bash
# Qualification harness for this Linux environment, not a deployed sandbox provider.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
: "${NOCA_REVIEWED_ROOT:?Set to the inspected, hash-matched controllers subset}"
: "${NOCA_TEST_PYTHON_ROOT:?Set to the inspected installed Python runtime root}"
source_dir=$(cd "$NOCA_REVIEWED_ROOT" && pwd)
runtime=$(cd "$NOCA_TEST_PYTHON_ROOT" && pwd -P)
[[ "$runtime" == /opt/codex/runtimes/codex-primary-runtime/dependencies/python ]] || { echo "HOLD: this harness is limited to the reviewed test-runtime root"; exit 1; }
# Only exact reviewed paths; include no symlinks, extra files or Python bytecode.
python3 "$here/verify-source.py" "$source_dir" "$here/source-pins.json"
root=$(mktemp -d)
trap 'rmdir "$root"' EXIT
export root runtime source_dir here
# PID namespace exit kills descendants; no loopback or external network paths needed for ASGI.
timeout --kill-after=2 30 unshare --user --map-root-user --mount --net --pid --fork --kill-child bash -euc '
 mount --make-rprivate /
 mount -t tmpfs -o size=32m,mode=0755,nosuid,nodev tmpfs "$root"
 mkdir -p "$root/usr" "$root$runtime" "$root/tmp" "$root/work" "$root/dev" "$root/proc" "$root/noca" "$root/probe"
 mount --bind /usr "$root/usr"; mount -o remount,bind,ro,nosuid,nodev "$root/usr"
 mount --bind "$runtime" "$root$runtime"; mount -o remount,bind,ro,nosuid,nodev "$root$runtime"
 mount --bind "$source_dir" "$root/noca"; mount -o remount,bind,ro,nosuid,nodev "$root/noca"
 touch "$root/probe/probe.py"; mount --bind "$here/probe.py" "$root/probe/probe.py"; mount -o remount,bind,ro,nosuid,nodev "$root/probe/probe.py"
 ln -s usr/bin "$root/bin"; ln -s usr/lib "$root/lib"; ln -s usr/lib64 "$root/lib64"
 touch "$root/dev/null"; mount --bind /dev/null "$root/dev/null"
 mount -t proc -o ro,nosuid,nodev,noexec proc "$root/proc"
 chmod 1777 "$root/tmp"
 ulimit -v 524288; ulimit -f 8192; ulimit -t 10; ulimit -n 128
 chroot "$root" /usr/bin/setpriv --no-new-privs --bounding-set=-all --inh-caps=-all --ambient-caps=-all /usr/bin/env -i PATH=/usr/bin:/bin HOME=/work TMPDIR=/tmp LANG=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/noca/terminal_controller:/noca TERMINAL_WORKING_DIRECTORY=/work "$runtime/bin/python3" /probe/probe.py
'
test -z "$(ls -A "$root")"
printf 'PASS: disposable namespace removed; no persistent controller process\n'
