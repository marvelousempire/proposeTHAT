.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.PHONY: help check go start test status stop
help:
	@printf '%s\n' 'make check - validate experiment records' 'make test - actual fixed isolated terminal pilot (requires exact reviewed sources and runtime)' 'make go - same bounded pilot, never production service' 'make status - show recorded evidence, not live health' 'make stop - no persistent pilot service'
check:
	@for f in README.md review.md manifest.json recommendations.json receiving.md pilot/receipt.json pilot/source-pins.json microslices.json; do test -s "$$f"; done
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@python3 -m json.tool microslices.json >/dev/null
	@echo 'PASS: experiment metadata; actual runtime proof is separately recorded'
go: test
start: test
test:
	@bash pilot/run-isolated.sh
status:
	@python3 -m json.tool pilot/receipt.json
	@echo 'Historical bounded lab receipt only; physical deployment HOLD'
stop:
	@echo 'No persistent process is started by this experiment; do not stop unrelated owners.'
