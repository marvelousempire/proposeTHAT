.DEFAULT_GOAL := help
.PHONY: help check test go start stop status
help:
	@echo 'check / test = local research-file validation; start/go refuse unapproved execution'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@python3 -m json.tool ../../records/gods-eye-view.v2.json >/dev/null
test: check
	@python3 ../../engine/validate_research.py ../../records/gods-eye-view.v2.json
status:
	@echo 'God's Eye View: HOLD; installed=false; runtime_tested=false'
go: start
start:
	@echo 'HOLD: not approved for installation or launch'
	@exit 2
stop:
	@echo 'No experiment-owned process has been started'
