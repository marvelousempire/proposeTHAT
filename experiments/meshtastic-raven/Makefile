.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'make check — validate research manifest' 'make test — verify safety holds only' 'make status — show source stage' 'make go/start — HOLD pending Raven physical authorization' 'make stop — no process registered'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@test -s README.md && test -s review.md
	@echo 'PASS: research metadata only'
test: check
	@python3 -c 'import json; x=json.load(open("manifest.json")); assert x["transmit_permitted"] is False and x["installed"] is False and x["radio_delivery_verified"] is False; print("PASS: no transmitter or installed-radio claim")'
status:
	@python3 -c 'import json; x=json.load(open("manifest.json")); print(x["id"],x["status"],"transmit_permitted",x["transmit_permitted"])'
go start:
	@echo 'HOLD: Raven owner hardware, legal, security and transmit gates not proven; did not send'
	@exit 2
stop:
	@echo 'No experiment-owned process; nothing stopped'
