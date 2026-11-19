.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@echo 'check/test — research metadata only; status — print evidence; go/start — hold'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: source records, no runtime'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); assert m["local_first_required"] and not m["cloud_runtime_required"] and not m["external_model_required"]; assert not m["installed"] and not m["tested"]; print("PASS: no framework/hosted model installed")'
status:
	@python3 -c 'import json; m=json.load(open("manifest.json")); print(m["id"],m["status"],"installed",m["installed"])'
go start:
	@echo 'HOLD: select vetted source component and prove private isolated runtime before installation'
	@exit 2
stop:
	@echo 'No experiment-owned process'
