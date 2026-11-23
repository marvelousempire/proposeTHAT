# Research review

- Date: 2026-11-23 (America/New_York)
- Source: ClusterThat measurements on 2026-11-23 (owner-approved close-out, boss message t48u)
- Why Guide: Close out the remaining broken GitHub push mirrors without deleting GitHub-only work.
- Declaration of intent: Record why 8 broken push mirrors stay broken today, with the measured ref divergence, and what has to happen before each can be fixed.
- Existing stackTHAT matches: Gitea push mirrors, Spark nas-egress-via-dgx.service, boss/clusterthat receipts/github-push-mirrors-20261123/
- Super Rick / Scrappy-Doo / Queen Yeah Right / Ace Roundup: pending (no quality review requested this filing)
- Decision: HOLD — documented gap; no mirror recreated, no credential added, no sync run
- Actual install/test: not performed

Measured 2026-11-23 about 11:50 AM ET with `git ls-remote --heads --tags` on both sides (counts exclude peeled tags):

| Gitea repo | Gitea refs | GitHub refs | Gitea-only or different | GitHub-only or different | Mirror error | Why not fixed |
|---|---:|---:|---:|---:|---|---|
| averygoodman/dockyard | 3 | 3 | 2 | 2 | Unexpected error (git remote missing) | diverged; a working mirror would overwrite 2 GitHub refs; needs a GitHub credential to recreate |
| averygoodman/dustpan | 223 | 220 | 44 | 41 | Unexpected error (git remote missing) | diverged; same |
| averygoodman/historia | 38 | 8 | 38 | 8 | Unexpected error (git remote missing) | fully separate histories; same |
| averygoodman/sam3-readyplay | 6 | 6 | 5 | 5 | Unexpected error (git remote missing) | diverged; same |
| averygoodman/readyplay | 1 | 2 | 0 | 1 | Unexpected error | GitHub repo archived (read-only); GitHub has more |
| averygoodman/readyplay-marketing | 1 | 7 | 0 | 6 | Unexpected error | GitHub repo archived; GitHub has more |
| averygoodman/readyplay-tech-stack | 2 | 9 | 0 | 7 | Unexpected error | GitHub repo archived; GitHub has more |
| averygoodman/pockithub | 1 | 1 | 0 | 0 | could not read Username (no credential) | identical; only a GitHub credential is missing |

The ninth broken mirror, averygoodman/scene-skout, was removed (GitHub renamed it to scout-that, which already has its own healthy mirror from averygoodman/scout-that).

Gitea push mirrors force-update and prune. Fixing any diverged mirror before importing GitHub's refs into Gitea would delete GitHub-only work, as happened on 2026-11-23 (see boss/clusterthat receipts/github-push-mirrors-20261123/).
