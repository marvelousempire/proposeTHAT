.PHONY: witness referee
witness:
	bash run.sh
referee:
	@test -n "$(PINEAL_KERNEL_DIR)" -a -n "$(OUTPUT)" || { echo 'HOLD: PINEAL_KERNEL_DIR and synthetic OUTPUT required'; exit 1; }
	python3 referee.py "$(PINEAL_KERNEL_DIR)" "$(OUTPUT)"
