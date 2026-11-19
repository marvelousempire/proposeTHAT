# Next acceptance gate — living research inventory
**Locked: November 19, 2026 · Status: SOURCE PREPARED / LIVE ACCEPTANCE PENDING**

## Actual target
A real new recommendation must move from one source child to the living README and both machine-readable indexes **without hand-editing a table**, preserving the entire original 19-parent / 66-child baseline. Record results in a local signed or source-pinned receipt and only then mark the generator accepted. Keep canonical Gitea first, GitHub mirror second.

### Owner roles
- **proposeTHAT:** existing research, child recommendation records, exact index generator and validation tests
- **SkillTHAT / AI Skills Library:** filing and completeness method
- **YouSirJuan / NetworkTHAT:** actual machine identity and safe local checkout proof
- **Nephew One (FUNCTION):** command execution only through existing authorised local build owner
- **Niece One (RESULT):** independent readback of output contents and evidence
- **Automata:** authorized action governance and return
- **GitThat / Gitea:** canonical commit, mirror reconciliation, and retained status
- **ACT V5:** read-only presenting only after actual accepted receiver proof

## Phase A — no-effects local proof (can be attempted now)
On an **existing accepted clean local** proposeTHAT checkout, preserve any uncommitted work before running:

```sh
git status --short
git rev-parse HEAD
make inventory-check
make acceptance
make test
make audit-experiments
```

**Important:** `make inventory-check` and `make test` must run on the actual current source (including all recently committed recommendation files). Failures are not to be hidden by turning tests off. If the canonical Gitea checkout is ahead or dirty, stop and reconcile; do not force GitHub on top of it.

Acceptance tests create **only temporary local copies** and:
1. Rebuild an index with one known parent and its recorded child recommendations.
2. Add one distinct new recommendation ID to the temporary source.
3. Confirm generated root README and child-index JSON change while parent count remains unchanged.
4. Confirm `--check` equivalent detects stale index output before regeneration.
5. Confirm after output generation the next pass is byte-for-byte stable.
6. Confirm missing recommendations/source review and duplicate IDs fail before publishing.
7. Confirm unverified recommendation cannot claim integration.

Do not use a production child or leave fixture entries in the committed inventory.

## Phase B — Gitea-first real edit/proof (after A passes)
1. Record source identity, clean main revision, actual Python version, and starting counts from `inventory/experiments.json` and `inventory/recommendations.json`.
2. With source-only authorization, create a **new approved genuine child recommendation** in its existing owner folder (not a test-only fake); preserve its intent, source review, exact owner candidates, Function/Result, privacy and a measurable next test.
3. Run `make inventory` to regenerate the README and both JSON indexes, then `make inventory-check` and `make test`.
4. Inspect the exact Git diff: only the intended source child, indexed rows, and explicit receipt/owner updates; no older child vanished, no status inflated. Verify the old 66 IDs remain intact; any count increase must equal new genuine records. No hosted enterprise inference or private data export.
5. Commit to the actual canonical Gitea branch through its normal approved owner flow; verify exact commit/readback; mirror to GitHub only after reconciling actual authorities. Never force divergent source histories.
6. Have Niece One or independent verifier read the resulting README rows and `inventory/recommendations.json` directly and preserve the same digest/ID in a dated source-private receipt.

## Phase C — GitHub Actions / automation
- Workflow: `.github/workflows/living-inventory.yml`; source writer `tools/build_inventory.py`, child validator `tools/recommendations_index.py`.
- **Observed block:** GitHub Actions runs on the prior November 19 revisions are marked failure, but the available run-job API returned **no step details** and archived logs were inaccessible (BlobNotFound). Do **not** assert a Python test failure or runner fault without evidence.
- First obtain a fresh run after the current commit; record the run URL, conclusion, exact commit SHA, and full job steps/logs **if accessible**. The local acceptance test is an independent fallback if hosted CI cannot give a usable proof; it does not automatically qualify GitHub Actions.
- If Gitea is the canonical source, any GitHub Actions auto-commit is mirror-side provisional and must not overwrite a newer canonical change. Owner may disable mirror-side writes until canonical reconciliation is independently shown.
- Block a release whenever generated indexes are stale, a parent misses children, or an integrated status lacks its own receipt.

## Final pass criteria
- Source: all **19 previously indexed experiment IDs** still present; all **66 previously indexed recommendation IDs** retained, plus only genuinely accepted additions.
- Structural: no orphan experiments, missing source links or duplicate child IDs.
- Consistency: exact root README parent/child tables match the two machine JSON indexes; second run produces no diff.
- Safety: no cloud/enterprise LLM calls, private prompt transmission, machine service restarts, model changes, file or NAS data movement.
- Truth: no simulated fixture reported as installed, tested, running or Grand Canvas received.
- Operation: run test logs, exact source commit and independent readback receipt recorded; Gitea/GitHub relationship reconciled.
- User-visible handoff: report exact verified pass/fail state, what remains blocked, and next owner action.

## At this source checkpoint
The index and recommendations **exist**, generator/check/tests are committed, and a new temporary-workspace regression test has been authored. We have **not yet obtained a successful full Python test log or fresh green GitHub Actions run** from the private runtime. Consequently the acceptance gate remains **OPEN**. This is explicit work, not an assumed release.


## Executable source-acceptance handoff — November 19 follow-up

**Genuine source acceptance trial on GitHub mirror:** source recommendations `lemo-opuscar-r01`, `r02`, and `r03` remain; a new bona fide proposal `lemo-opuscar-r04` (offline frame-by-frame Creative audition) is now in its parent `recommendations.json`, the machine child index, and the root README. Direct connector readback confirms **19 parent experiments and 67 recommendation children**; index entry title and next test match the parent child source, with exactly one visible `r04` row. This is **not** a runtime or canonical Gitea merge receipt.

**One-command guarded check for the accepted local source:**
```sh
make accept-local
```
The new `scripts/accept-local-inventory.sh` checks for uncommitted or untracked source and stops before running if present, captures its source revision, runs inventory-check, acceptance, full tests, and manifest checks, then writes a private local source-only receipt under `~/.proposethat/private/acceptance/`. It changes no global packages, model defaults, network settings, Git branch, production files or host services. It does **not** push Gitea or GitHub; operator/owner must inspect the receipt and reconcile canonical Gitea separately. A GitHub-only clone is explicitly marked unknown/mirror, never canonical acceptance.

**Known CI blocker:** GitHub Actions [run 44628206847](https://github.com/marvelousempire/proposeTHAT/actions/runs/44628206847) concluded failure; its available connected job record did not provide steps. [Dated source receipt](../receipts/living-inventory-source-change-2026-11-19.json) preserves the split verdict. Do not mark this acceptance gate closed until a real local pass plus canonical source and independent receiver readback.
