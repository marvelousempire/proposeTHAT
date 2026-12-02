# Check permission for one command

Identity: `home-assistant.command-authorize`. Prepared contract; runtime is unverified.

Owners: Approval Engine, Automata. The exact input, output, settings and owner boundaries
are in [slice.json](slice.json). [The parent](../README.md) assembles this slice.

## Result to prove

A denied synthetic request causes zero service invocations; an admitted request preserves its exact scope.

## Refusal and recovery

A missing, expired, wrong-principal or wrong-device grant refuses before the device service is called.

Preserve the request as unexecuted and return it to the existing approval owner.

Source composition never grants the authority to execute this capability.
