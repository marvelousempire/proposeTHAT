.PHONY: help check go test status stop
help:
	@echo "AVERY Swarm catalog source only; no experiment runtime installed"
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
go test status stop:
	@echo "HOLD: live owner-approved runtime not installed; no side effects" >&2
	@exit 2
