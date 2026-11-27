.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check — verify research packet' 'make test — static safeguards only' 'make status — display evidence status' 'make go — HOLD until approved adapter' 'make stop — no shared process touched'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: research packet only; RAG-Anything not run'
test: check
	@python3 -c 'import json; d=json.load(open("manifest.json")); assert d["installed"] is False and d["tested"] is False and d["door"] is None; print("PASS: source and runtime proof separate")'
status:
	@python3 -c 'import json; d=json.load(open("manifest.json")); print(d["id"], d["status"], "installed", d["installed"], "tested", d["tested"])'
go start:
	@echo 'HOLD: hardware not qualified and isolated installation owner not yet connected'
	@exit 2
stop:
	@echo 'No experiment-owned service registered; no changes'
