# Map one device into the existing register

Identity: `home-assistant.device-register`. Prepared contract; runtime is unverified.

Owners: CCKTHAT, TableTHAT, Family. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

Folder, table and instrument views refer to the same device and preserve selection, draft and permissions.

## Refusal and recovery

Missing owner or conflicting identity refuses; a visible duplicate must not create a second authoritative device.

Preserve the old record and pending edits until the owning register resolves the conflict.

Source composition never grants the authority to execute this capability.
