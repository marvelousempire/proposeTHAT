.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check - static metadata' 'make test - static refusal assertions' 'make status - show research state' 'make go - HOLD, no global skill install' 'make stop - no owned process'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: static research packet only'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); assert m["installed"] is False and m["tested"] is False and m["publisher_claims"]["skills"]==79; print("PASS: publisher counts remain unverified")'
status:
	@python3 -c 'import json; m=json.load(open("manifest.json")); print(m["id"], m["status"], "installed", m["installed"])'
go start:
	@echo 'HOLD: SkillTHAT deduplication and source/engine tests required'
	@exit 2
stop:
	@echo 'No experiment-owned process'
