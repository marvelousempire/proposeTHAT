# Avery Eye — proposeTHAT catalog source acceptance, November 20 2026

## Deliverable and preserved work

The first Avery Eye catalog PR #9 diverged because a separate StackTHAT study merged to proposeTHAT main. The accepted baseline is **main with 22 parents / 119 children**, including the newer StackTHAT source with 30 child concepts. No overwrite, force push or manual deletion of the StackTHAT study is permitted.

This reviewed replacement branch adds exactly **one** parent `avery-eye-setting-to-actor` with exactly **21** proposal children. The derived source inventory is **23 parents / 140 children**, with all previous parent/child IDs retained.

## The exact source files

- `experiments/avery-eye-setting-to-actor/manifest.json` — original source/ownership/partial evidence
- `README.md` — complete human-readable catalog and 21 cards
- `review.md` — two-sided comparisons, qualified donor studies, public context and source limits
- `recommendations.json` — one child per distinct candidate, with owner and measurable next test
- `04-PRIORITY-AND-DEMAND.md` — ranked need/productivity/demand trials, not revenue claims
- `Makefile` — bounded source checks, no installed effects
- `records/avery-eye-setting-to-actor.v2.json` — all 13 sections and literal evidence categories
- `tests/test_avery_eye_catalog.py` — regression on counts, linkage, false-adoption refusals and index drift

**Only** the repository's existing `tools/build_inventory.py` defines the generated output. Derived indexes are `README.md`, `experiments/README.md`, `inventory/experiments.json`, `inventory/recommendations.json`.

## Verification already completed before Mac acceptance

- GitHub exact source fetched, 13-section v2 JSON shape checked against actual schema and no missing fields found.
- Parent/child identifiers, index counts, no-duplicate and unverified demand/installation flags checked in a read-only independent verification.
- The original main branch generated README sections were recomputed with the exact documented generator layout and matched **before** the new records were included; new 23/140 sections were then committed.
- The replacement PR is based on current main, not on conflicting PR #9.
- These read-only checks **do not** mean the Python repository test suite or Mac accepted checkout was executed.

## Required actual FiveMac source acceptance

Make a **fresh private checkout** of this exact branch. Do not touch an installed service or checkout with uncommitted work. From the checkout run:

```bash
make inventory-check
make acceptance
make test
make audit-experiments
make accept-local
```

The existing `scripts/accept-local-inventory.sh` writes a private receipt under `~/.proposethat/private/acceptance/` with the exact Git revision, source index hashes, counts and log digest. It is **read-only with regard to services and app installation**. Expect `23` and `140`; another main update requires fresh reconciliation and changed counts.

Before any canonical merge: verify the actual Gitea owner source and branch protections, no duplicated index edits, all tests passed on accepted local source, exact-head GitHub review and the receiving owner proof. GitHub is a mirror when an accepted Gitea primary is configured.

## Separate real adoption

The AI Skills Library companion is [PR #182](https://github.com/marvelousempire/ai-skills-library/pull/182); the canonical callable `proposethat-research-inventory` skill already exists on main and was not replaced by this review. A successful source acceptance does **not** mean Hermes/Nephew discovered or ran it, ACT V5 is installed or an Avery Eye 3D actor has been commissioned. Those have their own explicit test and protected approval owners.

## Status

**SOURCE CATALOG PREPARED. PYTHON LOCAL ACCEPTANCE, CANONICAL RECONCILIATION AND MERGE PENDING.** Every market size, revenue, time-saving and customer-demand claim remains unverified until an independent trial or interview.
