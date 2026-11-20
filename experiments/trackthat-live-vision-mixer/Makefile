.DEFAULT_GOAL := help
.PHONY: help check test start go status stop
help:
	@echo 'check/test - source audit; start/go - blocked without approved runtime'
check:
	@python3 ../../engine/validate_research.py ../../records/trackthat-live-vision-mixer.v2.json
test: check
go: start
start:
	@echo 'HOLD: not installed'; exit 2
status:
	@echo 'source-reviewed-runtime-unverified; installed=false'
stop:
	@echo 'No owned process started.'
