.PHONY: check test status start
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@python3 -m json.tool records/osint4all.v2.json >/dev/null
test: check
	@python3 -c 'import json; x=json.load(open("recommendations.json"))["recommendations"]; assert len(x)==7 and len(set(r["id"] for r in x))==7; print("PASS: seven distinct proposed children")'
status:
	@echo 'NOT INSTALLED'
start:
	@echo 'REFUSED: no verified runtime'; exit 1
