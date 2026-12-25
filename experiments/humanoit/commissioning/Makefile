.PHONY: test inventory rehearse
test:
	python3 -B tools/test_receiving.py
	bash -n 'START DELIVERY HERE.command'
inventory:
	python3 tools/probe.py local
rehearse:
	python3 tools/rehearse.py "$$(mktemp -d)"
