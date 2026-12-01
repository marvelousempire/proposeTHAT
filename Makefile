.DEFAULT_GOAL := help
.PHONY: help video-intake video-intake-write check test acceptance example cluster audit-experiments inventory inventory-check accept-local report
help:
	@printf '%s\n' 'make inventory       - regenerate README and catalog from all research folders' 'make inventory-check - fail if README, index or research folders are stale/incomplete' 'make check           - audit current Qwen reference and living index' 'make test            - run complete read-only source regression suite' 'make acceptance      - prove new recommendation updates both indexes in temporary workspace' 'make accept-local     - guarded real Mac source acceptance with private result receipt' 'make cluster         - compare measured and blocked cluster topology choices' 'make report          - create one static HTML proposal report, refuses overwrite' 'make video-intake    - dry run: read Media Resolver category folders (read-only), print counts' 'make video-intake-write - create/update intakes/video-study records and the README section'
inventory:
	@python3 tools/build_inventory.py --write
inventory-check:
	@python3 tools/build_inventory.py --check
check: inventory-check
	@for file in records/*.v2.json; do python3 engine/validate_research.py "$$file" || exit 1; done
test: inventory-check
	@python3 -m unittest discover -s tests -v
	@python3 -m unittest discover -s routing -v  # verifies market/trading intake modes
acceptance:
	@python3 -m unittest discover -s tests -p 'test_living_index_acceptance.py' -v
example: check
cluster:
	@python3 engine/validate_research.py records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json --cluster
audit-experiments: inventory-check
	@for file in experiments/*/manifest.json; do python3 -m json.tool "$$file" >/dev/null || exit 1; done
	@echo 'PASS: manifests and living inventory; NOT physical installation'
report: check
	@python3 -m engine.render_report records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json --output build/reports/qwen3-8-27b-ultimate-heretic-agi-neo.html

accept-local:
	@bash scripts/accept-local-inventory.sh

video-intake:
	@python3 tools/import_video_categories.py
video-intake-write:
	@python3 tools/import_video_categories.py --write

.PHONY: delivery-audit
delivery-audit:
	@python3 tools/delivery_gate.py

.PHONY: runtime-tests
runtime-tests:
	@python3 -m unittest discover -s tests -p 'test_experiment_runtime.py' -v
	@python3 -m unittest discover -s tests -p 'test_container_trial.py' -v
	@python3 -m unittest discover -s tests -p 'test_container_intake.py' -v
	@python3 -m unittest discover -s tests -p 'test_xray_demo.py' -v
	@$(MAKE) -C experiments/xray-mirror demo-source-check

.PHONY: container-intake
container-intake:
	@test -n "$(EXPERIMENT)" || { echo 'Set EXPERIMENT=<slug>'; exit 1; }
	@python3 tools/container_intake.py "$(EXPERIMENT)" --write
