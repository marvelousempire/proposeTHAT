.PHONY: check status
check:
	python3 -m json.tool CDRM.proposal.json >/dev/null
	python3 -c 'import csv,json; m=json.load(open("CDRM.proposal.json")); r=list(csv.DictReader(open("table.csv"))); assert [x["id"] for x in r]==[x["id"] for x in m["requirements"]]; assert len(set(x["id"] for x in r))==len(r); assert all(x["status"]=="HOLD" for x in r); assert m["status"]=="HOLD" and not m["installation"]'
	@echo 'Intake consistency only; no delivery acceptance.'
status:
	@echo 'HOLD: source pin, owner qualification, runtime, and delivery gate outstanding'
