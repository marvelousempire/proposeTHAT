#!/usr/bin/env bash
# Source-only acceptance: no installations, scans, privilege changes or service restarts.
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
echo "=== proposeTHAT / Private Open-Source Security ==="
echo "Git revision: $(git rev-parse --short HEAD)"
if [[ -n "$(git status --porcelain)" ]]; then
  echo "HOLD: dirty working tree. Preserve existing work; do not overwrite."
  git status --short
  exit 3
fi
echo "=== Five candidate source list and safety state ==="
python3 - <<'PY'
import json
from pathlib import Path
p=Path("experiments/private-open-source-security-stack")
m=json.loads((p/"manifest.json").read_text())
c=json.loads((p/"recommendations.json").read_text())["recommendations"]
assert len(c)==10 and not m["installed"] and not m["tested"]
assert all(x["evidence_state"]=="unverified" and x["adoption_receipt"] is None for x in c)
for x in c[:5]: print(x["id"],x["title"])
print("PASS: approved research candidates in source; no deployment claim")
PY
make -C experiments/private-open-source-security-stack test
make inventory-check
make test
python3 engine/validate_research.py records/private-open-source-security-stack.v2.json
echo "PASS: source checks complete; no agents installed or machines altered."
echo "NEXT: independently authorized disposable Linux lab and security/restore tests."
