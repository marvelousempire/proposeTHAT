# Decode one bounded approved frame stream

Identity: `jetson-thor.decode`. Prepared source contract only. Owners: CameraTHAT.

Input: Owned fixture and codec profile.

Output: Timestamped decoded frame or refusal; separate software/hardware receipts.

Result to prove: Same fixture bytes; full frame count and actual decode path.

Refusal: Unsupported codec, expired permission or stale source. Recovery: Close only trial and preserve fixture.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
