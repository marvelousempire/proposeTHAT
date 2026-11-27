.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.PHONY: help check go start test status stop
help:
	@printf '%s\n' 'make check  - validate research records' 'make test   - run source-evidence contract tests' 'make go     - NOT READY until installation is approved' 'make start  - NOT READY until installation is approved' 'make status - show actual supported stage' 'make stop   - no unrelated processes touched'
check:
	@python3 scripts/verify.py --check
test:
	@python3 scripts/verify.py --test
go: start
start:
	@echo "HOLD: Lemo-Opuscar is not installed or admitted here; no process started."
	@exit 2
status:
	@echo "research-source-reviewed-runtime-unverified; installed=false; render_tested=false"
stop:
	@echo "No experiment-owned process registered; nothing stopped."
