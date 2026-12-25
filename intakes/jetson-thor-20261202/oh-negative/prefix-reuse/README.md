# Validate exact reusable conversational state

Identity: `jetson-thor.prefix-reuse`. Prepared source contract only. Owners: Pineal / ClusterTHAT / Hermes.

Input: Token sequence, model and scope-bound cache reference.

Output: Match/recompute decision and measured receipt.

Result to prove: Cold/warm matched/mismatched prefix and privacy tests.

Refusal: Changed prefix, scope mismatch or uncertain cache. Recovery: Recompute only authorized work; no cross-scope sharing.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
