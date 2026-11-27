.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check — validate manifest/files' 'make test — validate research stub only' 'make status — show verified stage' 'make go — HOLD until approved runtime adapter' 'make stop — no shared processes touched'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md && test -s Makefile
	@echo 'PASS: research records present; no runtime proof'
test: check
	@python3 -c 'import json; x=json.load(open("manifest.json")); assert x["schema"]=="proposethat.experiment/v1"; assert x["installed"] is False and x["tested"] is False and x["door"] is None; print("PASS: false-installation claims prohibited")'
status:
	@python3 -c 'import json; x=json.load(open("manifest.json")); print(x["id"],x["status"],"installed",x["installed"],"tested",x["tested"])'
go start:
	@echo 'HOLD: no owner-approved installation or runtime adapter; no process started'
	@exit 2
stop:
	@echo 'No experiment-owned process registered; no services stopped'
