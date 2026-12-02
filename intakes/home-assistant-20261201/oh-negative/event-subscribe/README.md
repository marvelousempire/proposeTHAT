# Receive a state event

Identity: `home-assistant.event-subscribe`. Prepared contract; runtime is unverified.

Owners: Home Assistant, Automata. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

Disconnect, duplicate and out-of-order fixtures preserve uncertainty; no event is counted as a confirmed physical action.

## Refusal and recovery

Events outside the allowlist, an obsolete connection or an overflowing queue are refused or marked incomplete.

Start a new connection generation and reread current state before accepting subsequent events.

Source composition never grants the authority to execute this capability.
