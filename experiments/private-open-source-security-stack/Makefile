.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check - validate open-source proposal files' 'make test - validate 10 children and research-only state' 'make go - HOLD (no installation)'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: static open-source security research packet'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); r=json.load(open("recommendations.json")); assert not m["installed"] and not m["tested"] and len(r["recommendations"])==10 and all(c["evidence_state"]=="unverified" for c in r["recommendations"]); print("PASS: all 10 recommendations remain unverified until tested")'
status:
	@python3 -c 'import json; m=json.load(open("manifest.json")); print(m["id"], m["status"], "installed:",m["installed"],"tested:",m["tested"])'
go start:
	@echo 'HOLD: live security software installation requires separate approval, qualified isolated host and rollback proof'
	@exit 2
stop:
	@echo 'No pilot service created; no production changes'
