#!/usr/bin/env bash
# proposeTHAT canonical local acceptance: no installs, no model calls, no network changes.
set -euo pipefail
umask 077

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
cd "$ROOT"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "HOLD: not inside an accepted git checkout" >&2
  exit 2
fi
if [[ -n "$(git status --porcelain)" ]]; then
  echo "HOLD: uncommitted or untracked source; preserve it before testing" >&2
  git status --short >&2
  exit 2
fi

REV="$(git rev-parse HEAD)"
ORIGIN="$(git remote get-url origin 2>/dev/null || printf 'UNSET')"
case "$ORIGIN" in
  *gitmore*|*gitea*|*git.jailynmarvin*|*git.localhost*)
    AUTHORITY="canonical-candidate-verify-with-owner"
    ;;
  *)
    AUTHORITY="unknown-or-github-mirror"
    ;;
esac
DEST="$HOME/.proposethat/private/acceptance"
mkdir -p "$DEST"
chmod 700 "$HOME/.proposethat" "$HOME/.proposethat/private" "$DEST"
RUN="$(date -u +%Y%m%dT%H%M%SZ)"
LOG="$DEST/$RUN.log"
JSON="$DEST/$RUN.json"

{
  echo "proposeTHAT local acceptance"
  echo "Observed UTC: $RUN"
  echo "Revision: $REV"
  echo "Authority status: $AUTHORITY"
  echo "Four read-only test commands follow. No production services modified."
  make inventory-check
  make acceptance
  make test
  make audit-experiments
} >"$LOG" 2>&1 || {
  status=$?
  printf 'FAIL: local acceptance command exited %s. Log: %s\n' "$status" "$LOG" >&2
  exit "$status"
}

python3 - "$REV" "$AUTHORITY" "$LOG" "$JSON" <<'PY'
import hashlib, json, pathlib, sys
rev, authority, log, output = sys.argv[1:]
root = pathlib.Path.cwd()
experiments=json.loads((root/"inventory/experiments.json").read_text())
children=json.loads((root/"inventory/recommendations.json").read_text())
logfile=pathlib.Path(log)
receipt={
  "schema":"proposethat.local-index-acceptance/v1",
  "revision":rev, "authority":authority,
  "source_only":True,
  "test_commands":["make inventory-check","make acceptance","make test","make audit-experiments"],
  "all_commands_exit_zero":True,
  "experiment_count":experiments["count"],
  "recommendation_count":children["count"],
  "log_sha256":hashlib.sha256(logfile.read_bytes()).hexdigest(),
  "readme_sha256":hashlib.sha256((root/"README.md").read_bytes()).hexdigest(),
  "index_sha256":hashlib.sha256((root/"inventory/recommendations.json").read_bytes()).hexdigest(),
  "disclaimer":"Source tests only. Does not prove a Gitea accepted release, installed ACT V5, or remote GitHub Actions CI."
}
pathlib.Path(output).write_text(json.dumps(receipt,indent=2)+"\n")
PY
printf 'PASS: source tests passed on this machine. Local receipt: %s\n' "$JSON"
if [[ "$AUTHORITY" != canonical-candidate-verify-with-owner ]]; then
  printf 'WARNING: checkout authority is not verified canonical Gitea. Do not promote this to release acceptance.\n' >&2
fi
