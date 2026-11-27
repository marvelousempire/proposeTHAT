#!/usr/bin/env bash
# CrowdStrike proposeTHAT receiving — source validation only; no security agents installed.
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
echo "=== proposeTHAT / CrowdStrike open-source research receiving ==="
echo "Repository: $ROOT"
echo "Git HEAD: $(git rev-parse --short HEAD)"
echo "Branch: $(git branch --show-current)"
echo "Git remotes (names only):"
git remote | sort
if [[ -n "$(git status --porcelain)" ]]; then
  echo "HOLD: uncommitted or untracked changes; no automatic reconciliation or overwrite."
  git status --short
  exit 3
fi
if [[ ! -s experiments/crowdstrike-falcon-local-security/manifest.json ||
      ! -s experiments/crowdstrike-falcon-local-security/recommendations.json ||
      ! -s records/crowdstrike-falcon-local-security.v2.json ]]; then
  echo "HOLD: CrowdStrike source packet is not in this checkout."
  exit 4
fi
python3 - <<'PY'
import json
from pathlib import Path
root=Path("experiments/crowdstrike-falcon-local-security")
m=json.loads((root/"manifest.json").read_text())
r=json.loads((root/"recommendations.json").read_text())
assert m["installed"] is False and m["tested"] is False, "Source claims deployed status"
assert len(r["recommendations"])==10
assert all(x["evidence_state"]=="unverified" and x["adoption_receipt"] is None for x in r["recommendations"])
print("PASS: complete 10-child local research packet, no fabricated deployment")
PY
echo "=== Experiment checks ==="
make -C experiments/crowdstrike-falcon-local-security test
echo "=== Living catalog checks ==="
make inventory-check
echo "=== Full source regression ==="
make test
echo "=== V2 research record check ==="
python3 engine/validate_research.py records/crowdstrike-falcon-local-security.v2.json
echo "=== Read-only receipt ==="
git status --short
echo "PASS: local source checks only. No Wazuh, Velociraptor or CrowdStrike installed."
echo "NEXT: independent isolated-host security pilot requires separate approval."
