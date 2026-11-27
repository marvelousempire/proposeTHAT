.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check/test — static review only' 'make status — show HOLD' 'make go/start — requires approved isolated test'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: reviewed source scaffold only'
test: check
	@python3 -c 'import json; x=json.load(open("manifest.json")); assert x["installed"] is False and x["tested"] is False and x["association"]["state"]=="unverified"; print("PASS: no claimed Adobe/REA connection")'
status:
	@python3 -c 'import json; x=json.load(open("manifest.json")); print(x["status"],"installed",x["installed"])'
go start:
	@echo 'HOLD: exact license, isolated environment and authorized test binary not qualified'
	@exit 2
stop:
	@echo 'No experiment-owned process'
