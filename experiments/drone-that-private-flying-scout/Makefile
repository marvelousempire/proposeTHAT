.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@echo 'Drone That concept research: check/test/status; go/start intentionally HOLD'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
test: check
	@echo 'PASS: concept source JSON syntax; NO physical acceptance or live implementation'
status:
	@echo 'Concept merged in Imagine That; research proposed; hardware/flight UNVERIFIED'
go start:
	@echo 'HOLD: No approved physical drone or installed runtime in this experiment'
	@exit 2
stop:
	@echo 'No experiment-owned processes started; nothing to stop'
