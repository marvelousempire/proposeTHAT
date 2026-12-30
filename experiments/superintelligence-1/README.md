# Superintelligence 1 — edge reasoning qualification
**Status: actual producer sandbox inference completed; HOLD operational adoption.**

The model is a public research candidate, not a claim of superintelligence. Release v1.1.0, exact commit and artifact hashes in review.md and receipts/hf-metadata.json. All three GGUF files were hash verified and exercised: Q4 50,818,080 bytes, Q8 78,340,896 bytes, F16 146,640,864 bytes.

## One useful result
The model genuinely produces local answers, but does not satisfy this test's strict result contract. 11 hand-authored synthetic cases, three quantizations and two effort settings: 66 calls; exact-match scores off: 1/11 each; medium: Q4 4/11, Q8 3/11, F16 3/11. Total 13/66 exact matches. One medium run failed to deliver a visible answer. Wrong output is held, never used as action authorization.

Use existing Brain before-model/route.mjs, LedgerTHAT and existing ClassifyTHAT/Bootstrap owners first. The candidate cannot be admitted as an intent router, calculator, approval or automatic execution mechanism. Preserve as research-only; no change to default Hermes/Qwen or user data.

## Reproducible lab
lab/edge_runner.cpp and lab/qualify.py are a small, isolated qualification specimen; not a new runtime owner. lab/sandbox.sh requires Linux bwrap + an unshare-capable user/network namespace. See lab/BUILD.md. All input is synthetic; no tool calls, secrets, private context or service exposure. No model weights belong in Git.

## Receiving
Canonical Forge current head and existing owner runtime must be recovered on FiveMac before any integration or source promotion. Independent Council/Niece result readback, native receiving and Oh Negative/ACT V5 views are unverified. No cassette deployment is asserted. Full details: review.md.
