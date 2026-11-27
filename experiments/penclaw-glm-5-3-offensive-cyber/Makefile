.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check/test — validate research packet only' 'make status — display source hold' 'make go/start — refused while upstream access disabled' 'make stop — no processes'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: metadata integrity only; exact model unavailable'
test: check
	@python3 -c 'import json; x=json.load(open("manifest.json")); assert x["installed"] is False and x["tested"] is False and x["download_permitted"] is False; print("PASS: no false runtime or download permission")'
status:
	@python3 -c 'import json; x=json.load(open("manifest.json")); print(x["id"], x["status"], "installed", x["installed"])'
go start:
	@echo 'HOLD: upstream model access disabled; no downloads, runtimes or services touched'
	@exit 2
stop:
	@echo 'No experiment-owned service registered'
