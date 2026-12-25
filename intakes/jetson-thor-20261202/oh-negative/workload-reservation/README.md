# Qualify concurrent work placement

Identity: `jetson-thor.workload-reservation`. Prepared source contract only. Owners: ClusterTHAT.

Input: Owner capacity and admitted latency budget.

Output: Placement candidate or HOLD with evidence.

Result to prove: Compare mixed load and single workload without harming chat.

Refusal: Missing capacity, unavailable profile or stale receipt. Recovery: Return to qualified existing route.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
