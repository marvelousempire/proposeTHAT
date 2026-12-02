# Normalize an observation

Identity: `home-assistant.observation-normalize`. Prepared contract; runtime is unverified.

Owners: CCKTHAT, Pineal. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

Known, stale, unavailable and malformed fixtures retain distinct states and exact source identity.

## Refusal and recovery

Missing identity, incompatible units or unknown source time holds the observation instead of inventing a value.

Retain the source evidence and request a corrected fresh reading from its owner.

Source composition never grants the authority to execute this capability.
