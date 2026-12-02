# Resolve a local home request

Identity: `home-assistant.voice-intent`. Prepared contract; runtime is unverified.

Owners: Hello, Nephew One, Pineal. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

Read, ambiguous and proposed-write utterances stay distinct; the model never receives the raw Home Assistant token.

## Refusal and recovery

Ambiguous intent or an unavailable local route requests clarification without fallback or device effects.

Retain the original request and offer the existing direct controls.

Source composition never grants the authority to execute this capability.
