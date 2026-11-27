.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check/test - static manifest verification only' 'make status - show unverified state' 'make go/start - HOLD until sandbox admission' 'make stop - no shared processes touched'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: research record; model not tested'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); assert m["installed"] is False and m["tested"] is False and m["production_default_changed"] is False; print("PASS: zero runtime claim")'
status:
	@python3 -c 'import json; m=json.load(open("manifest.json")); print(m["status"],"installed",m["installed"],"benchmark",m["quality_measured"])'
go start:
	@echo 'HOLD: needs pinned model hash, live inventory, owner-approved isolated runtime; did not download or launch'
	@exit 2
stop:
	@echo 'No experiment-owned process; no services stopped'
