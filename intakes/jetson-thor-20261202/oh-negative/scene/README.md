# Produce a grounded scene observation

Identity: `jetson-thor.scene`. Prepared source contract only. Owners: SenseTHAT / CameraTHAT / Eye.

Input: Approved evidence frame and qualified model.

Output: Source-linked scene answer and unknowns.

Result to prove: Compare reduced/full input and missed-event rate.

Refusal: Unsupported prompt or lost evidence. Recovery: Revert to full qualified input.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
