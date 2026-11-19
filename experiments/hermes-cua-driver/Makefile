.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@echo 'check/test: research only; go/start: HOLD; stop: no effects'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: source packet metadata only'
test: check
	@python3 -c 'import json; m=json.load(open("manifest.json")); assert m["local_first_required"] and not m["cloud_inference_allowed"] and not m["private_data_egress_allowed"]; assert not m["installed"] and not m["tested"] and not m["default_service_changed"]; print("PASS: local-only research hold")'
status:
	@python3 -c 'import json; x=json.load(open("manifest.json")); print(x["id"],x["status"],"installed",x["installed"])'
go start:
	@echo 'HOLD: owner-approved isolated local-only runtime proof required'
	@exit 2
stop:
	@echo 'No experiment-owned process'
