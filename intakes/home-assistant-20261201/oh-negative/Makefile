.DEFAULT_GOAL := check
.PHONY: check compile
check:
	@python3 ../../../tools/check_oh_negative_preparation.py --packet .
compile: check
	@test -n "$(OH_NEGATIVE_BIN)" || { echo 'Set OH_NEGATIVE_BIN to the source-qualified existing owner binary'; exit 2; }
	@test -n "$(OUT)" || { echo 'Set OUT to a fresh private output directory'; exit 2; }
	@"$(OH_NEGATIVE_BIN)" check-cartridge --source .
	@"$(OH_NEGATIVE_BIN)" compile-cartridge --source . --out "$(OUT)"
