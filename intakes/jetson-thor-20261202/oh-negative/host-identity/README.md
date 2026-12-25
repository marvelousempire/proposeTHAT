# Qualify actual host identity

Identity: `jetson-thor.host-identity`. Prepared source contract only. Owners: Yousir Juan / stackTHAT.

Input: Current owner probe; device identity and reservations.

Output: Verified hardware/firmware identity or explicit unknown.

Result to prove: Match physical identity, source revision and owner proof.

Refusal: Missing/changed host or source. Recovery: Refresh existing owner; do not guess.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
