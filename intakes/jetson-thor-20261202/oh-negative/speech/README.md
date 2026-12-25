# Produce timestamped text from approved audio

Identity: `jetson-thor.speech`. Prepared source contract only. Owners: SaidTHAT.

Input: Owned audio fixture and exact recognizer.

Output: Partial/final text with timestamps, uncertainty.

Result to prove: Word error rate and first partial time.

Refusal: Unapproved audio or malformed input. Recovery: Stop only trial; retain no unauthorized recording.

See [slice.json](slice.json) and [parent](../README.md). No authority or runtime granted.
