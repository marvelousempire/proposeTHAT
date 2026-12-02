# Verify the reported result

Identity: `home-assistant.result-verify`. Prepared contract; runtime is unverified.

Owners: Home Assistant, Architecture of Truth, Automata. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

Acknowledged-but-unchanged, timeout and matching-readback fixtures produce different results; physical action claims need the declared physical witness.

## Refusal and recovery

A successful HTTP reply alone is unresolved; missing or contradictory readback cannot become confirmed.

Inspect the current state through the owner; do not blindly repeat an uncertain physical command.

Source composition never grants the authority to execute this capability.
