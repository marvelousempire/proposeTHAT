# NVIDIA Open Computer Agent (NOCA) — approved laboratory experiment

Start here. This is the **existing computer-use pathway’s candidate supplier**, not a new planning engine, policy authority or daemon. See [intake #61](https://github.com/marvelousempire/proposeTHAT/issues/61), [Hermes CUA prior review](../hermes-cua-driver/review.md), [review](review.md), [ten independent recommendations](recommendations.json) and [actual terminal pilot receipt](pilot/receipt.json).

## Works in this laboratory

On 2026-12-21 the exact NVIDIA NOCA terminal controller at revision `532a0fc983640b6540d47e6d6e0007792c27620c` (25 verified upstream blobs) was exercised through its original FastAPI ASGI application. It launched real Bash in a fresh restricted Linux namespace, wrote/read an actual disposable file, ran an asynchronous operation, denied absent/wrong credentials, refused host paths and a write to a read-only mount, reported an actual timeout, recovered using a fresh shell and closed the fixture. 23 checks passed. No HTTPS port or model was used; this is actual terminal controller execution, not a mock and not full NOCA deployment. No packages were installed; existing runtime dependencies differ in version from the full upstream lock.

## Reproduce (lab only)

1. Review source and lock dependencies; use an authorized independently protected Linux test seat. The supplied runner is deliberately limited to the reviewed Linux runtime root, not a Mac/DGX installation script. Do not point it at a live account.
2. Stage the exact upstream subset from an owner-supplied already available Git checkout (no fetching, startup, or installer in this command): `python3 pilot/stage-reviewed.py /path/to/approved/NOCA /new/private/staged-controllers`.
3. `NOCA_REVIEWED_ROOT=/new/private/staged-controllers NOCA_TEST_PYTHON_ROOT=/opt/codex/runtimes/codex-primary-runtime/dependencies/python make test`.
4. Test outputs are independent evidence of file bytes and returned state. The launcher exits and discards the temporary namespace. No long-running NOCA process is intentionally created. Never run `make go` as a production startup.

## Not done / owner receiving

- Approval Engine signed single-use authorization and target scope enforcement, original Automata dispatch, Hermes CUA side-by-side benchmark, OpenShell, TLS listener, computer/browser controllers, local model endpoints, FiveMac/DGX physical and actual Oh Negative/ACT V5 integration are HOLD.
- Canonical Forge was not accessible: direct Git required authorization; browser gate denied an unrelated-domain redirect. Do not bypass; apply the reviewed source delta on an authorized clean Forge checkout, regenerate indexes and rerun checks. GitHub review branch is not canonical acceptance.
- Full ResearchTHAT/TWO/House council and canonical Prudence gates require actual independent owner receipts, not this preparer's own observations.

See [receiving order](receiving.md). No test fixture token is a production Approval Engine grant.
