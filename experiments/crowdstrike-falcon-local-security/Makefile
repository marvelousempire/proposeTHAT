.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check - validate source packet' 'make test - confirm research-only status and 10 proposals' 'make status - print recorded state' 'make go - HOLD, no privileged installation'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: research source packet; not an installed system'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); r=json.load(open("recommendations.json")); assert m["installed"] is False and m["tested"] is False; assert len(r["recommendations"])==10; assert all(x["evidence_state"]=="unverified" for x in r["recommendations"]); print("PASS: no fabricated installation acceptance")'
status:
	@python3 -c 'import json; m=json.load(open("manifest.json")); print(m["id"],m["status"],"installed",m["installed"],"tested",m["tested"])'
go start:
	@echo 'HOLD: requires separate operator approval and isolated test host'
	@exit 2
stop:
	@echo 'No owned security service started by this research packet'
