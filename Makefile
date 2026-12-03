.DEFAULT_GOAL := help
.PHONY: help video-intake video-intake-write check preparation-check test acceptance example cluster audit-experiments inventory inventory-check accept-local report
help:
	@printf '%s\n' 'make inventory       - regenerate README and catalog from all research folders' 'make inventory-check - fail if README, index or research folders are stale/incomplete' 'make check           - audit research records, living index and Oh Negative source preparation' 'make preparation-check - check Oh Negative preparation declarations; no runtime claim' 'make test            - run complete read-only source regression suite' 'make acceptance      - prove new recommendation updates both indexes in temporary workspace' 'make accept-local     - guarded real Mac source acceptance with private result receipt' 'make cluster         - compare measured and blocked cluster topology choices' 'make report          - create one static HTML proposal report, refuses overwrite' 'make video-intake    - dry run: read Media Resolver category folders (read-only), print counts' 'make video-intake-write - create/update intakes/video-study records and the README section'
inventory:
	@python3 tools/build_inventory.py --write
inventory-check:
	@python3 tools/build_inventory.py --check
preparation-check:
	@python3 tools/check_oh_negative_preparation.py
check: inventory-check preparation-check
	@for file in records/*.v2.json; do python3 engine/validate_research.py "$$file" || exit 1; done
test: inventory-check preparation-check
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

.PHONY: home-assistant-score-check home-assistant-test
home-assistant-score-check:
	@$(MAKE) -C intakes/home-assistant-20261201/assimilation check
home-assistant-test:
	@$(MAKE) -C intakes/home-assistant-20261201/assimilation test
