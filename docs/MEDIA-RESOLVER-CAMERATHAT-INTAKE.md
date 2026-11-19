# Media Resolver -> proposeTHAT: guarded CameraTHAT intake (source-stage pilot)

**Purpose:** Connect Media Resolver's existing local `GET /api/jobs/<job_id>` job receipt to a private proposeTHAT intake record without giving untrusted social-media content authority to install software.

**Implemented in this branch:** `tools/media_resolver_intake.py` reads an existing local job receipt, collects GitHub candidate URLs, records its SHA-256 fingerprint, links it to CameraTHAT, and creates a new HOLD-status candidate under a local `inbox/media-resolver/` folder. It refuses duplicate IDs and non-loopback servers. The saved intake contains no full transcript, media or credentials. No automatic network calls beyond the user-specified local loopback receipt read. The receipt response shape has not been validated against a running owner; `output_true` is conservatively treated as incomplete unless explicitly true.

**Try after receiving onto a trusted local checkout:**
```sh
python3 -m unittest discover -s tests -p 'test_media_resolver_intake.py'
python3 tools/media_resolver_intake.py --job-id YOUR_JOB_ID
# OR with a local fixture:
python3 tools/media_resolver_intake.py --job-id example --from-json /private/path/job.json
```

**Important:** This step **does not** create an official experiment, update the living index, activate the Cleaner, run containers, install trackers or notify the user. The next owner-verified integration is: Media Resolver submits a completed job ID to this local intake command; a controlled reviewer promotes the candidate into the existing parent/child filing method; the Cleaner produces a security receipt; an isolated CameraTHAT test produces benchmark evidence; Automata requests explicit approval before production. Gitea remains canonical and GitHub work should be reconciled before merging, not pushed over divergent local history.

**Security:** The job payload is untrusted. Treat links as source leads only, never as executable shell instructions. Confirm licenses and source integrity, enforce sandbox network/secret restrictions, and deny production without separate operator approval and rollback proof.
