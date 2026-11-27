#!/usr/bin/env bash
# Explicitly approved isolated install; does not restart ComfyUI or activate models.
set -euo pipefail
: "${COMFYUI_ROOT:?Set COMFYUI_ROOT to an exact existing ComfyUI checkout}"
: "${PHOTOSHOOT_PINNED_COMMIT:?Specify a full independently reviewed upstream commit hash}"
: "${PROPOSETHAT_INSTALL_APPROVED:?Set PROPOSETHAT_INSTALL_APPROVED=YES after owner approval}"
[[ "$PROPOSETHAT_INSTALL_APPROVED" == "YES" ]] || { echo "HOLD: approval required"; exit 2; }
[[ "$PHOTOSHOOT_PINNED_COMMIT" =~ ^[0-9a-f]{40}$ ]] || { echo "HOLD: full 40-character commit required"; exit 2; }
ROOT="$(cd "$COMFYUI_ROOT" && pwd -P)"
[[ -f "$ROOT/main.py" && -d "$ROOT/custom_nodes" ]] || { echo "HOLD: path not an existing verified ComfyUI checkout"; exit 2; }
TARGET="$ROOT/custom_nodes/ComfyUI-Photoshoot"
[[ ! -e "$TARGET" ]] || { echo "HOLD: destination exists, refusing overwrite"; exit 2; }
TMP="$(mktemp -d "$ROOT/custom_nodes/.photoshoot-intake.XXXXXXXX")"
cleanup(){ [[ -d "$TMP" ]] && rm -rf "$TMP"; }
trap cleanup EXIT
git clone --no-checkout https://github.com/ralksta/ComfyUI-Photoshoot.git "$TMP/repo"
git -C "$TMP/repo" fetch --no-tags origin "$PHOTOSHOOT_PINNED_COMMIT"
git -C "$TMP/repo" checkout --detach "$PHOTOSHOOT_PINNED_COMMIT"
[[ "$(git -C "$TMP/repo" rev-parse HEAD)" == "$PHOTOSHOOT_PINNED_COMMIT" ]] || { echo "HOLD: commit mismatch"; exit 2; }
mv "$TMP/repo" "$TARGET"
printf 'Source files installed at %s; ComfyUI NOT restarted, nodes and workflow NOT tested.\n' "$TARGET"
