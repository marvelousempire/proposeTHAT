.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check/test - static research safeguards' 'make status - source status' 'make go/start - blocked until local runner qualified' 'make stop - no experiment-owned process'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: metadata checked; model not executed'
test: check
	@python3 -c 'import json; d=json.load(open("manifest.json")); assert d["local_only"] and not d["cloud_model_calls_allowed"] and not d["private_prompt_egress_allowed"] and not d["installed"] and not d["tested"]; print("PASS: local-only and source-stage hold")'
status:
	@python3 -c 'import json; d=json.load(open("manifest.json")); print(d["id"],d["status"],"installed",d["installed"])'
go start:
	@echo 'HOLD: no verified offline engine/toolchain or owner-approved experimental workload'
	@exit 2
stop:
	@echo 'No experiment-owned process'
