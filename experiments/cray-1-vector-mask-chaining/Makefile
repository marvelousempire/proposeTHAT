.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check — validate records' 'make test — validate static review consistency' 'make status — print evidence status' 'make go — hold until owner-reviewed runtime' 'make stop — no shared processes touched'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@python3 -m json.tool records/cray-1-vector-mask-chaining.v2.json >/dev/null
	@test -s README.md && test -s review.md && test -s Makefile
	@test -s records/cray-1-vector-mask-chaining.v2.json
	@python3 ../../engine/validate_research.py records/cray-1-vector-mask-chaining.v2.json
	@echo 'PASS: documented research records only'
test: check
	@python3 -c 'import json; d=json.load(open("manifest.json")); assert d["id"]=="cray-1-vector-mask-chaining" and d["installed"] is False and d["door"] is None; r=json.load(open("records/cray-1-vector-mask-chaining.v2.json")); assert r["schema"]=="proposethat.research-record/v2" and r["decision"]["state"]=="hold" and r["decision"]["human_acceptance"]=="pending" and r["performance"]["comparison_valid"] is False; print("PASS: source record does not assert installation, approval, or a valid performance comparison")'
status:
	@python3 -c 'import json; d=json.load(open("manifest.json")); r=json.load(open("records/cray-1-vector-mask-chaining.v2.json")); print(d["status"], "installed", d["installed"], "tested", d["tested"], "decision", r["decision"]["state"])'
go start:
	@echo 'HOLD: no code change is authorized; nothing started'
	@exit 2
stop:
	@echo 'No experiment-owned process to stop'
