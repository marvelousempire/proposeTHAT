# Measure current resource posture

Identity: `jetson-thor.health`. Prepared source contract only. Owners: SAH.

Input: Approved read-only health and measurement references.

Output: Observed memory, watts, clocks, temperature and timestamps.

Result to prove: Native readback and independent sustained test.

Refusal: Missing/invalid probe or thermal/capacity hold. Recovery: Stop only trial; report missing observation.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
