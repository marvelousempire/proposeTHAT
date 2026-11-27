.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check/test — static research checks only' 'make status — show source HOLD' 'make go/start — intentionally refuse OS install'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: research metadata only; no host/OS operations'
test: check
	@python3 -c 'import json; x=json.load(open("manifest.json")); assert x["installed"] is False and x["tested"] is False; assert "disk" in x["related_install_source"]["install_effect"].lower(); print("PASS: destructive installer remains blocked")'
status:
	@python3 -c 'import json; x=json.load(open("manifest.json")); print(x["id"],x["status"],"installed",x["installed"])'
go start:
	@echo 'HOLD: Omarchy installer may overwrite disk and alter protected kernel/CUDA services; no action'
	@exit 2
stop:
	@echo 'No experiment-owned service to stop'
