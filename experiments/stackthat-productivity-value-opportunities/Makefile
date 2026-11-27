SHELL := /bin/sh
.PHONY: help check test status go stop
help:
	@printf '%s\n' 'Read-only source case; use root make inventory and make test for full catalog.'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null

test: check
	@echo 'Source JSON parsed; no hardware or value experiment was run.'
status:
	@echo 'SOURCE-RESEARCH: 30 candidates, none commissioned, BankTHAT on HOLD'
go:
	@echo 'HOLD: no approved owner-specific execution plan'; exit 2
stop:
	@echo 'No experiment-owned processes launched by this source folder.'
