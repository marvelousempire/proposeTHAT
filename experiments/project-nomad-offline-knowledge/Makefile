.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check - verify research packet, no installation' 'make test - validate source statuses only' 'make status - show unverified state' 'make go - HOLD: no qualified host or effect authorization' 'make stop - no owned runtime started'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: static NOMAD research packet, no installed service'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); r=json.load(open("recommendations.json")); assert m["installed"] is False and m["tested"] is False and len(r["recommendations"])==14; assert all(x["evidence_state"]=="unverified" for x in r["recommendations"]); print("PASS: source and live effects distinct")'
status:
	@python3 -c 'import json; d=json.load(open("manifest.json")); print(d["id"], d["status"], "installed", d["installed"], "tested", d["tested"])'
go start:
	@echo 'HOLD: approved dedicated x86 host, privilege audit, pinned upstream and authorization required'
	@exit 2
stop:
	@echo 'No experiment-owned service was created; protected services untouched'
