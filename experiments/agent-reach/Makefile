.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check — validate records' 'make test — validate static review consistency' 'make status — print evidence status' 'make go — hold until owner-reviewed runtime' 'make stop — no shared processes touched'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: documented research records only'
test: check
	@python3 -c 'import json; d=json.load(open("manifest.json")); assert d["id"]=="agent-reach" and d["installed"] is False and d["door"] is None; print("PASS: source record does not assert installation")'
status:
	@python3 -c 'import json; d=json.load(open("manifest.json")); print(d["status"],"installed",d["installed"],"tested",d["tested"])'
go start:
	@echo 'HOLD: existing owner and machine qualification required; nothing started'
	@exit 2
stop:
	@echo 'No experiment-owned process to stop'
