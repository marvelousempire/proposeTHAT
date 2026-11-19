.DEFAULT_GOAL := help
.PHONY: help check test example cluster audit-experiments
help:
	@printf '%s\n' 'make check            - audit Qwen reference record' 'make test             - run research engine regression tests' 'make example          - print source-held reference verdict' 'make cluster          - compare five topologies with evidence states' 'make audit-experiments - validate indexed experiment packets'
check:
	@python3 engine/validate_research.py records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json
test:
	@python3 -m unittest discover -s tests -v
example: check
cluster:
	@python3 engine/validate_research.py records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json --cluster
audit-experiments:
	@for file in experiments/*/manifest.json; do python3 -m json.tool "$$file" >/dev/null || exit 1; done
	@echo 'PASS: JSON parse of experiment manifests, not runtime installation'

.PHONY: report
report:
	@python3 -m engine.render_report records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json --output build/reports/qwen3-8-27b-ultimate-heretic-agi-neo.html
