#!/bin/bash
# Run from an owner-approved clean canonical proposeTHAT checkout. No upstream execution.
set -euo pipefail
umask 077
cd "$(git rev-parse --show-toplevel)"
test -f AGENTS.md && test -f tools/experiment_runtime.py
if [[ -n "$(git status --porcelain)" ]]; then
  echo "HOLD: use a clean checkout; preserve existing work" >&2; exit 1
fi
receipt_dir="$HOME/.proposethat/private/acceptance"
mkdir -p "$receipt_dir"
chmod 700 "$receipt_dir"
receipt="$(mktemp "$receipt_dir/container-first.XXXXXXXX")"
{
  printf 'source_commit=%s\n' "$(git rev-parse HEAD)"
  printf 'utc=%s\n' "$(date -u +%FT%TZ)"
  make runtime-tests
  make -C experiments/xray-mirror demo-source-check
  make delivery-audit
  make inventory
  make check
  make test
  printf 'SOURCE_CHECKS_PASS; generated catalog changes need owner review and commit.\n'
  printf 'NO_IMAGE_OR_CAMERA_TEST_PERFORMED\n'
  git status --short
} 2>&1 | tee "$receipt"
printf 'Private receipt: %s\n' "$receipt"
