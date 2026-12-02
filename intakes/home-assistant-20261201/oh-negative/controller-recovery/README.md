# Inspect controller health and recovery

Identity: `home-assistant.controller-recovery`. Prepared contract; runtime is unverified.

Owners: ClusterTHAT, NetworkTHAT, MonitorTHAT. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

Restart/offline fixtures preserve pending requests and shared services; the actual host owner proves restoration independently.

## Refusal and recovery

Unknown host state or unresolved controller custody prevents new placement or replay.

Use only the existing service owner, preserve state and resolve uncertain effects before resuming.

Source composition never grants the authority to execute this capability.
