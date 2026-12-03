.DEFAULT_GOAL := help
NODE ?= node
PYTHON ?= python3
SECONDS ?= 15
LIMIT ?= 20
.PHONY: help check test preview score-inspect score-sample score-watch score-handoff score-benchmark-fixture score-virtual
help:
	@printf '%s\n' 'make test — isolated source tests' 'make score-inspect — exact source closure and HOLD obligations' 'make preview — synthetic local fixture' 'make score-sample CONFIG=/absolute/private/config.json — admitted read only'
check:
	@$(NODE) -e 'if(Number(process.versions.node.split(".")[0])<22)process.exit(2)'
	@for f in runtime/*.mjs tests/*.mjs preview/*.mjs; do $(NODE) --check "$$f" || exit 1; done
	@$(PYTHON) tests/check_matrix.py
	@$(NODE) runtime/score.mjs inspect
test: check
	@$(NODE) --test tests/*.test.mjs
preview: check
	@$(NODE) tests/preview-server.mjs
score-inspect:
	@$(NODE) runtime/score.mjs inspect
score-sample score-watch score-handoff score-benchmark-fixture score-virtual:
	@test -n "$(CONFIG)" || { echo 'HOLD: set CONFIG to the approved private configuration'; exit 2; }
	@$(NODE) runtime/score.mjs $(patsubst score-%,%,$@) "$(CONFIG)" $(if $(filter score-watch,$@),"$(SECONDS)" "$(LIMIT)",$(if $(filter score-virtual,$@),"$(DESIRED)" "$(REQUEST)",))
