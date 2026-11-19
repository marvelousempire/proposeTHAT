.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check/test — verify metadata and refusal' 'make status — HOLD' 'make go/start — refuses hosted/cloud route' 'make stop — no process'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: source metadata only; local private browser not proven'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); assert m["local_first_required"] and not m["hosted_agents_permitted"] and not m["cloudflare_workers_permitted"] and not m["private_content_egress_permitted"]; assert not m["installed"] and not m["tested"] and not m["network_egress_proven_blocked"]; print("PASS: Cloudflare browser/agents remain prohibited")'
status:
	@python3 -c 'import json; m=json.load(open("manifest.json")); print(m["id"],m["status"],"installed",m["installed"],"local-egress-safe",m["network_egress_proven_blocked"])'
go start:
	@echo 'HOLD: Cloudflare Workers/Browser Run forbidden; isolated offline local runtime and egress proof missing'
	@exit 2
stop:
	@echo 'No experiment-owned process'
