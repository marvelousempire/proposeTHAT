# proposeTHAT — actual local Media Resolver intake (source candidate)

**This is a real loopback Python application, not a static visual mockup.** It runs a local HTTP server, opens the user's default browser, and makes real Media Resolver job requests through the owner loopback API. There is no npm install, outside AI API or hosted browser involved in the proposeTHAT layer.

## One-command use on an approved Mac

From the already-approved checked-out **feature branch**, run:

```sh
bash scripts/open-local-intake.sh
```

The script launches `apps/local_dashboard.py` and opens the actual local app automatically. To stop only this process press **Ctrl-C** in the Terminal where it is running.

For a *temporary isolated checkout* that does not replace the existing repo:

```sh
dir="$(mktemp -d)" && git clone --quiet --depth 1 --branch feature/media-resolver-guarded-intake-20261119 https://github.com/marvelousempire/proposeTHAT.git "$dir/proposeTHAT" && bash "$dir/proposeTHAT/scripts/open-local-intake.sh"
```

The GitHub repository is private; this requires the Mac's existing approved GitHub credentials. Do not insert personal-access tokens into a command or chat.

## What the real screen does

1. Opens a local browser UI on an operating-system-selected free loopback port, avoiding any guessed shared-service door.
2. Reads Media Resolver's real `GET /api/health` to show current reachability.
3. Accepts **one user-provided public HTTPS share link** and submits it to the existing `POST http://127.0.0.1:9001/api/jobs`.
4. Receives a real job ID, polls `GET /api/jobs/<id>` and follows a completed job's exact `result.resource.id` to `GET /api/library/<receipt-id>` when available.
5. Extracts potential GitHub source leads, shows status and saves minimal candidate details to `~/.proposethat/private/inbox/media-resolver/` with HOLD stage.
6. **Never** installs, executes, downloads a GitHub repository, modifies CameraTHAT, or claims the Cleaner/board approved anything.

If Media Resolver is offline or the job lacks complete evidence, the UI says so. A completed media job is not equivalent to `output_true`; an extracted GitHub link is not automatically a trusted upstream source.

## Security and technical boundaries

- Browser UI binds only `127.0.0.1` and checks exact Host / Origin on requests. No LAN listener.
- Owner requests go only to loopback, refuse external redirects and proxies and enforce 2MB response caps.
- User links must use public HTTPS; loopback/private hostnames and raw IP URLs are rejected. Media Resolver must still apply its own canonical-source URL restrictions, authentication and acquisition rules.
- The proposeTHAT app stores no raw transcripts, media, cookies, model prompts, API tokens or authentication secrets.
- Candidate source links are extracted strings requiring independent Cleaner verification.
- The app uses existing Media Resolver processing: its own inference routing, private-data egress posture and source rights must be validated by the actual owner. This source code **cannot prove** those host settings.
- The code has isolated loopback HTTP and refusal tests, but **neither GitHub source nor synthetic tests prove the app was installed, launched or connected on FiveMac**.

## Test and acceptance

```sh
python3 -m unittest discover -s tests -p 'test_media_resolver_intake.py' -v
python3 -m unittest discover -s tests -p 'test_local_dashboard.py' -v
```

First acceptance: observe the real UI, submit a safe owned public post, obtain a matched Media Resolver job and report, and inspect a newly saved HOLD candidate. If the same report contains no actual repository URL, present an empty source-lead list instead of inventing one.

## What is next after this working intake

Cleaner must operate as an existing-owner, authorized OSINT/dependency/security review, emitting explicit HOLD/FAIL/PASS receipts. After verified source and legal review, an isolated CameraTHAT audition worker may benchmark an authorized tracker and request board/operator approval. The ACT V5 audition display, notifications and production deployment **do not exist as qualified receiving components from this branch**.

Do not merge this GitHub branch over a divergent canonical Gitea checkout. Preserve the current working Hermes, Qwen, Media Resolver and CameraTHAT processes.
