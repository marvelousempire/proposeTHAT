# Validate observation time and calibration

Identity: `jetson-thor.sensor-clock`. Prepared source contract only. Owners: Pineal / CameraTHAT.

Input: Typed observations and clock/calibration provenance.

Output: Time-aligned observation or stale/error state.

Result to prove: Inject missing/reordered samples; explicit refusal.

Refusal: Missing/reordered/stale sample. Recovery: Wait for fresh observation; never replay physical effect.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
