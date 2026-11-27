.DEFAULT_GOAL := check
.PHONY: check test status
check:
	@python3 -m json.tool manifest.json >/dev/null
	@python3 -m json.tool recommendations.json >/dev/null
	@test -s REVIEW-2026-11-20.md && test -s review.md && test -s README.md
test: check
	@echo "Source records valid; physics runtime unverified"
status:
	@echo "research-only; installed=false; tested=false; no physics engine started"
