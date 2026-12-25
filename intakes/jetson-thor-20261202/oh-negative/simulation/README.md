# Evaluate prediction in an approved simulation

Identity: `jetson-thor.simulation`. Prepared source contract only. Owners: Automata / Eye.

Input: Owned simulation state, candidate prediction.

Output: Predicted state and error, explicitly simulated.

Result to prove: Compare held-out prediction error and refusal; no real action.

Refusal: Actual device action, unapproved scenario or uncertain state. Recovery: Stop simulation only.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
