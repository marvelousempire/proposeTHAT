# Produce bounded geometry observations

Identity: `jetson-thor.geometry`. Prepared source contract only. Owners: CameraTHAT / DetectTHAT / TrackTHAT / Eye.

Input: Admitted ordered frame and calibrated mode.

Output: Detection/track/pose geometry and confidence, not identity.

Result to prove: Held-out labeled fixture; accuracy, continuity and latency.

Refusal: Unknown mode, invalid frame, stale epoch. Recovery: Reset trial state and retain receipt.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
