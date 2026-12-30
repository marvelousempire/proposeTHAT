.DEFAULT_GOAL := check
.PHONY: check test status
check:
	python3 -m json.tool manifest.json >/dev/null
	python3 -m json.tool recommendations.json >/dev/null
	test -s receipts/qualification.json && test -s receipts/qualification-medium.json
test: check
	python3 -c 'import json; a=json.load(open("receipts/qualification.json"))["rows"]; b=json.load(open("receipts/qualification-medium.json"))["rows"]; assert len(a)==len(b)==33 and sum(x["exact"] for x in a+b)==13; print("PASS: held candidate receipt shape/count; not native acceptance")'
status:
	@echo 'Sandbox inference observed; mandatory quality gates failed; owner receiving HOLD.'
