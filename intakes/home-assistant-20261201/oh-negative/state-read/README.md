# Read one device state

Identity: `home-assistant.state-read`. Prepared contract; runtime is unverified.

Owners: Home Assistant, Automata. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

One synthetic helper read matches an independently retrieved value; unavailable is never displayed as off.

## Refusal and recovery

Unknown entity, unavailable owner, denied access or stale observation returns an explicit unresolved result.

Reconnect through the existing adapter and obtain a fresh read; keep the last value visibly stale.

Source composition never grants the authority to execute this capability.
