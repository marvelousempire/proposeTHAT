.PHONY: test
test:
	@test -n "$(RUNTIME)" || { echo "Set RUNTIME to the packaged workstation runtime directory."; exit 2; }
	node boot.cjs "$(RUNTIME)"
