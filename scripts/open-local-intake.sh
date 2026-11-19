#!/usr/bin/env bash
# Start the real local proposeTHAT intake console; automatically opens browser.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
cd "$ROOT"
if ! command -v python3 >/dev/null; then
  echo "Python 3 is required to run the local proposeTHAT application." >&2
  exit 2
fi
exec python3 "$ROOT/apps/local_dashboard.py" "$@"
