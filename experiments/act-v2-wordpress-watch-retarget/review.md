# Research review

- Date: 2026-11-23 (America/New_York)
- Source: ClusterThat measurements on 2026-11-23 (owner-approved close-out, boss message t48u)
- Why Guide: The routine commits straight to github.com/marvelousempire/act-v2 main; the Gitea push mirror from averygoodman/act-v2 then reverts GitHub main on its next sync, so each day's run is dropped from GitHub.
- Declaration of intent: Find the routine, record exactly where it lives and what to change, and keep Gitea current until it is retargeted.
- Existing stackTHAT matches: Gitea push mirrors, Spark nas-egress-via-dgx.service, boss/clusterthat receipts/github-push-mirrors-20261123/
- Super Rick / Scrappy-Doo / Queen Yeah Right / Ace Roundup: pending (no quality review requested this filing)
- Decision: HOLD — routine not found on any host ClusterThat can edit; documented gap
- Actual install/test: not performed

Evidence of the routine (GitHub API, 2026-11-23):
- Commits by `marvelousempire` with committer `40687021+marvelousempire@users.noreply.github.com`, unsigned, touching only `docs/doctrine/WORDPRESS-DEVELOPMENT-WATCH.md`. That pattern is a GitHub API (contents endpoint) write, not a git push from a host.
- Daily times (UTC): 11-12 14:28, 11-13 14:24, 11-15 14:25, 11-16 14:19, 11-20 14:32, 11-21 14:24, 11-22 14:24, 11-23 14:33 and 14:34 (about 9:20 to 9:35 AM ET).
- The doc says: "Runs daily at 09:00 America/New_York. Name: wordpress-development-watch. Each run searches the web..." So it is an AI agent routine with web search and a GitHub connector.

Where it is NOT (searched 2026-11-23): FiveMac crontab and LaunchAgents/LaunchDaemons, `~/.hermes`, `~/.codex`, `~/.claude`, `~/.config`, `~/agent-tools`; Spark crontab and systemd units/timers; act-v2 GitHub Actions (only "ACT V3 prototype contract guard" and "Concept Face Contract Gate").

What to change, in whichever agent owns `wordpress-development-watch`: write to Gitea `averygoodman/act-v2` (`https://gitmore.app`, branch `main`, same path) instead of `marvelousempire/act-v2` on GitHub. GitHub then receives it through the existing push mirror.

Until then: today's two commits (d51e75a4, bdae11c7) were fast-forwarded into Gitea main (3a9b9fd -> bdae11c) and act-v2 refdiff is clean. Tomorrow's run will diverge again.
