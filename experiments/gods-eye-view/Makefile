.DEFAULT_GOAL := help
.PHONY: help check test go start stop status prepare
help:
	@echo 'prepare = receive pinned source; start/go = launch local owner; stop/status = lifecycle'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@python3 -m json.tool ../../records/gods-eye-view.v2.json >/dev/null
test: check
	@python3 ../../engine/validate_research.py ../../records/gods-eye-view.v2.json
prepare:
	@python3 owner.py prepare
status:
	@python3 owner.py status
go: start
start:
	@python3 owner.py launch
stop:
	@python3 owner.py stop
