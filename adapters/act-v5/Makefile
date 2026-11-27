.DEFAULT_GOAL := help
.PHONY: help check test status go start
help:
	@echo "make check / make test - run local selector tests"
	@echo "make status            - evaluate unverified Lemo fixture"
	@echo "make go / make start   - HOLD until approved ACT receiver is integrated"
check test:
	@python3 -m unittest discover -s tests -v
status:
	@python3 plan_projection.py --input fixtures/lemo-unverified.json
go start:
	@echo "HOLD: This is a read-only adapter planner, not an installed ACT V5 renderer."
	@exit 2
