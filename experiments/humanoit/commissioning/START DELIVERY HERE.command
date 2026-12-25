#!/bin/bash
set -u
cd "$(dirname "$0")" || exit 1
umask 077
OUT="$(mktemp -d "$PWD/Delivery-XXXXXXXX")" || exit 1
echo "Evidence folder: $OUT"
command -v python3 >/dev/null || { echo 'HOLD: Python 3 missing'; exit 1; }
python3 tools/probe.py local-operator-host > "$OUT/local-inventory.json" || exit 1
echo "Local host inventory recorded."
read -r -p "Existing DGX SSH alias (Enter to skip; existing authenticated configuration only): " ALIAS
if [[ -n "$ALIAS" && "$ALIAS" =~ ^[A-Za-z0-9._-]+$ && "$ALIAS" != -* ]]; then
  if ! ssh -o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=yes "$ALIAS" python3 - dgx-operator-host < tools/probe.py > "$OUT/dgx-inventory.json" 2>"$OUT/dgx-error.log"; then
    printf '%s\n' 'DGX not verified; check dgx-error.log' | tee "$OUT/dgx-hold.txt"
  fi
else
  echo 'DGX not checked' > "$OUT/dgx-hold.txt"
fi
echo "Running recovered Foundry owner tools (no dispatch)..."
python3 tools/rehearse.py "$OUT/foundry" > "$OUT/foundry.log" 2>&1 || echo "Foundry HOLD; see foundry.log"
read -r -p "Absolute path to completed authorized asset passport (Enter to skip rendering): " PASSPORT
if [[ -n "$PASSPORT" ]]; then
  python3 tools/render_local.py "$PASSPORT" "$OUT/render" > "$OUT/render.log" 2>&1 || echo "Render HOLD; see render.log"
else
  echo "No authorized source provided; no render attempted." > "$OUT/render-hold.txt"
fi
echo "Evidence retained at: $OUT"
echo "No license purchase, installation, external upload or production certification performed."
