#!/bin/bash
set -euo pipefail
umask 077
root="$(mktemp -d "${TMPDIR:-/tmp}/xray-mirror.XXXXXXXX")"
git clone --no-checkout https://github.com/Hashem-Al-Ghaili/xray-mirror "$root/source"
git -C "$root/source" checkout --detach ffc9ead78c09e2d63493645d001616285d968569
test "$(git -C "$root/source" rev-parse HEAD)" = ffc9ead78c09e2d63493645d001616285d968569
test -s "$root/source/index.html"
test -s "$root/source/LICENSE"
shasum -a 256 "$root/source/index.html" "$root/source/LICENSE" > "$root/source-checksums.txt"
printf 'Source prepared at %s\nHOLD: inspect scripts, network dependencies and licenses before opening HTML. No camera or server started.\n' "$root"
