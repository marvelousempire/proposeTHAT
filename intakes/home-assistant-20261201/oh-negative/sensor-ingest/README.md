# Receive an invention sensor reading

Identity: `home-assistant.sensor-ingest`. Prepared contract; runtime is unverified.

Owners: ESPHome or MQTT owner, Home Assistant, Pineal. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

Synthetic valid, missing and stale readings retain their meanings; the exact physical sensor needs a separate bench witness.

## Refusal and recovery

Unexpected devices, invalid units or stale samples stay unresolved; preparation never flashes firmware.

Reconnect through the admitted protocol owner and accept a new measured sample.

Source composition never grants the authority to execute this capability.
