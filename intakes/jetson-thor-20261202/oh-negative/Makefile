.DEFAULT_GOAL := check
.PHONY: check compile
check:
	@python3 ../../../tests/test_jetson_thor_depth.py
compile: check
	@test -n "$(OH_NEGATIVE_BIN)" || { echo 'HOLD: qualified existing compiler missing'; exit 2; }
	@test -n "$(OUT)" || { echo 'HOLD: new private destination missing'; exit 2; }
	@"$(OH_NEGATIVE_BIN)" check-cartridge --source .
	@"$(OH_NEGATIVE_BIN)" compile-cartridge --source . --out "$(OUT)"
