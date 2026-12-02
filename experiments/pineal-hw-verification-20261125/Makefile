.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.PHONY: help check go start test status stop
help:
	@printf '%s\n' 'make check  - validate experiment records' 'make go     - start approved experiment' 'make start  - same as go' 'make test   - run real tests' 'make status - check experiment only' 'make stop   - stop experiment only'
check:
	@test -s README.md && test -s review.md && test -s manifest.json && test -s recommendations.json || { echo "HOLD: Required records missing"; exit 1; }
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@test -s raw/SHA256SUMS || { echo "HOLD: raw/SHA256SUMS missing"; exit 1; }
	@cd raw && shasum -a 256 -c SHA256SUMS
	@echo "Metadata valid; runtime not verified."
go: start
start:
	@test -x scripts/start.sh || { echo "HOLD: start adapter not connected"; exit 1; }
	@./scripts/start.sh
test:
	@test -x scripts/test.sh || { echo "HOLD: test adapter not connected"; exit 1; }
	@./scripts/test.sh
status:
	@test -x scripts/status.sh || { echo "HOLD: status adapter not connected"; exit 1; }
	@./scripts/status.sh
stop:
	@test -x scripts/stop.sh || { echo "HOLD: stop adapter not connected"; exit 1; }
	@./scripts/stop.sh
