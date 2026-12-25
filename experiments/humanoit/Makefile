.DEFAULT_GOAL := help
.PHONY: help check test start go status stop
help:
	@echo 'check/test - source record audit; start/go - HOLD until approved sandbox, licenses and receiving'
check:
	@python3 ../../engine/validate_research.py ../../records/humanoit.v2.json
test: check
go: start
start:
	@echo 'HOLD: third-party execution not authorized or qualified'; exit 2
status:
	@echo 'source-reviewed-runtime-unverified; installed=false; runtime-tested=false'
stop:
	@echo 'No experiment-owned process started.'
