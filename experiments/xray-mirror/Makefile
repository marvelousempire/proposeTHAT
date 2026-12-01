.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.PHONY: help check go start test status stop
help:
	@printf '%s\n' 'make check  - validate experiment records' 'make go     - start approved experiment' 'make start  - same as go' 'make test   - run real tests' 'make status - check experiment only' 'make stop   - stop experiment only'
check:
	@test -s README.md && test -s review.md && test -s manifest.json && test -s recommendations.json || { echo "HOLD: Required records missing"; exit 1; }
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@echo "Metadata valid; runtime not verified."
go: runtime-go
start: runtime-start
test: runtime-test
status: runtime-status
stop: runtime-stop

# OCI path: use separately prepared private audited context and approval.
RUNTIME_PLAN ?= container/runtime.json
CONTEXT ?= container
APPROVAL ?= $(HOME)/.proposethat/private/$(notdir $(CURDIR))/approval.json
STATE ?= $(HOME)/.proposethat/private/$(notdir $(CURDIR))/state.json
RUNTIME = python3 ../../tools/experiment_runtime.py
RUNTIME_ARGS = --plan "$(RUNTIME_PLAN)" --context "$(CONTEXT)" --approval "$(APPROVAL)" --state "$(STATE)"
.PHONY: runtime-hash build runtime-go runtime-start runtime-test runtime-status runtime-stop
runtime-hash:
	@$(RUNTIME) hash $(RUNTIME_ARGS)
build:
	@$(RUNTIME) build $(RUNTIME_ARGS)
runtime-go:
	@$(RUNTIME) go $(RUNTIME_ARGS)
runtime-start:
	@$(RUNTIME) start $(RUNTIME_ARGS)
runtime-test:
	@$(RUNTIME) test $(RUNTIME_ARGS)
runtime-status:
	@$(RUNTIME) status $(RUNTIME_ARGS)
runtime-stop:
	@$(RUNTIME) stop $(RUNTIME_ARGS)

.PHONY: demo-source-check
demo-source-check:
	@python3 verify_demo.py
