.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
ROOT := $(abspath ../..)
OUTPUT ?= $(HOME)/.local/share/hermes-proposethat-watch/lemo-audition-20261129/installed-$(shell git rev-parse --short=12 HEAD)
.PHONY: help check go start test status stop
help:
	@printf '%s\n' 'check: source contracts' 'go: bounded offline Compute That audition; saved result re-verifies' 'test: refusal and evidence tests' 'status: actual saved result' 'stop: no resident process; preserve artifacts'
check:
	@python3 scripts/verify.py --check
test:
	@python3 scripts/verify.py --test
	@cd "$(ROOT)" && python3 -m unittest discover -s tests -p test_lemo_audition.py -v
go: start
start:
	@if [[ -f "$(OUTPUT)/receipt.json" ]]; then python3 scripts/audition.py "$(OUTPUT)" --verify; else python3 scripts/audition.py "$(OUTPUT)" --write; fi
status:
	@if [[ -f "$(OUTPUT)/receipt.json" ]]; then python3 scripts/audition.py "$(OUTPUT)" --verify; else printf '%s\n' 'No qualified result at the declared output; no process is started by status.'; fi
stop:
	@printf '%s\n' 'No resident process, service, model or port is created; all result artifacts retained.'
