#!/bin/sh
set -eu
base=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
# isolated network namespace; bwrap builds a private filesystem and drops caps
exec timeout -k 5 420 unshare -Urn -- bwrap --unshare-all --share-net --die-with-parent --cap-drop ALL --ro-bind /usr /usr --ro-bind /lib /lib --ro-bind-try /lib64 /lib64 --ro-bind /bin /bin --proc /proc --dev /dev --tmpfs /tmp --dir /work --ro-bind "$base/src/llama" /work/src --ro-bind "$base/tools/cmake/data" /work/cmake --ro-bind "$base/assets" /work/assets --bind "$base/build" /work/build --chdir /work/build --clearenv --setenv PATH /work/cmake/bin:/usr/bin:/bin --setenv HOME /tmp --setenv TMPDIR /tmp --setenv LC_ALL C /bin/sh -c 'ulimit -v 4200000; ulimit -f 1000000; ulimit -t 300; exec "$@"' sh "$@"
