.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check/test — static provenance and manifest checks' 'make status — show evidence status' 'make go/start — HOLD until one qualified isolated build' 'make stop — no active experiment process'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: source records only — no Adobe replacement tested'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); assert len(m["applications"])==7; assert all(not x["installed"] and not x["tested"] for x in m["applications"]); assert m["installed"] is False; print("PASS: seven source identities retained and runtime claims held")'
status:
	@python3 -c 'import json; m=json.load(open("manifest.json")); print(m["id"],m["status"],"installed",m["installed"],"tested",m["tested"])'
go start:
	@echo 'HOLD: each upstream needs source/license pin, Mac/graphics preflight and isolated owner review'
	@exit 2
stop:
	@echo 'No experiment-owned process registered; no shared services stopped'
