.DEFAULT_GOAL := help
.PHONY: help check test status go start stop
help:
	@printf '%s\n' 'Avery Eye source catalog; no host effects' 'make check - verify local catalog JSON' 'make test - verify source files without running Blender or production' 'make status - print current evidence limits'
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@python3 -m json.tool ../../records/avery-eye-setting-to-actor.v2.json >/dev/null
	@python3 ../../engine/validate_research.py ../../records/avery-eye-setting-to-actor.v2.json
test: check
	@echo 'PASS: source catalog structure only; historical FiveMac model evidence is separately linked, not rerun'
status:
	@echo 'Research catalog: 21 child proposals; FiveMac synthetic Blender build verified; Stage browser/Comp Card/swarm/market demand HELD'
go start:
	@echo 'HOLD: no newly authorized machine effect or installed product from a proposeTHAT research folder'
	@exit 2
stop:
	@echo 'No experiment-owned processes started; nothing to stop'
