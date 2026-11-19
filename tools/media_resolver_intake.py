#!/usr/bin/env python3
"""Guarded, local-only Media Resolver -> proposeTHAT candidate intake.

This prepares an untrusted research inbox record. It NEVER installs, executes,
clones or approves third-party code. No automatic publication or cloud fallback.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import urlparse
from urllib.request import Request, urlopen

GITHUB = re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_./#?=&%-]+)?")
MAX_BYTES = 2_000_000

def github_links(payload):
    """Extract public GitHub source candidates; never trust them as validated."""
    dumped = json.dumps(payload, ensure_ascii=False)
    return sorted(set(match.group(0).rstrip(".,);]") for match in GITHUB.finditer(dumped)))

def prepare(payload, job_id):
    if not isinstance(payload, dict):
        raise ValueError("Media Resolver response must be a JSON object")
    if not isinstance(job_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", job_id):
        raise ValueError("Invalid job ID")
    # A job response may have nested result data. Never infer completion
    # if an explicit output_true witness is absent.
    result = payload.get("result")
    evidence = result if isinstance(result, dict) else payload
    completed = evidence.get("output_true") is True or payload.get("output_true") is True
    source_hash = hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    return {
        "schema": "proposethat.media-resolver-intake/v1",
        "id": "media-resolver-" + job_id,
        "job_id": job_id,
        "source_sha256": source_hash,
        "source_system": "media-resolver",
        "stage": "HOLD",
        "reason": "Awaiting source identification, Cleaner security review, owner mapping and independent tests",
        "media_analysis_complete": completed,
        "candidate_repository_urls": github_links(payload),
        "requested_owner": "CameraTHAT",
        "required_gates": [
            "source-and-license-verification",
            "cleaner-osint-and-dependency-review",
            "isolated-no-secret-execution",
            "camera-that-audition-benchmark",
            "operator-and-board-approval",
            "production-recheck-and-rollback"
        ],
        "installed": False, "tested": False, "approved": False,
        "note": "Candidate links are untrusted extracted strings; not validated sources."
    }

def local_url(base_url, job_id):
    parsed = urlparse(base_url)
    if parsed.scheme != "http" or parsed.hostname not in ("127.0.0.1", "localhost") or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("Only an HTTP loopback Media Resolver endpoint is allowed")
    if parsed.path not in ("", "/"):
        raise ValueError("Base URL must not include a path")
    if parsed.port is None:
        raise ValueError("Explicit local port is required")
    return f"http://127.0.0.1:{parsed.port}/api/jobs/{job_id}"

def receive(args):
    if args.from_json:
        raw = Path(args.from_json).read_bytes()
    else:
        req = Request(local_url(args.base_url, args.job_id), headers={"Accept": "application/json"})
        with urlopen(req, timeout=8) as response:
            raw = response.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Media Resolver receipt exceeds the 2 MB intake limit")
    return json.loads(raw.decode("utf-8"))

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--job-id", required=True)
    p.add_argument("--from-json", help="Use an already-saved local Media Resolver job receipt")
    p.add_argument("--base-url", default="http://127.0.0.1:9001")
    p.add_argument("--out", default="inbox/media-resolver")
    args = p.parse_args(argv)
    try:
        payload = receive(args)
        candidate = prepare(payload, args.job_id)
        folder = Path(args.out)
        folder.mkdir(parents=True, exist_ok=True)
        output = folder / f"{candidate['id']}.json"
        # Never overwrite a prior intake: duplicate shares must be reviewed.
        with output.open("x", encoding="utf-8") as handle:
            json.dump(candidate, handle, ensure_ascii=False, indent=2, sort_keys=True)
            handle.write("\n")
        print(output)
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"INTAKE HOLD: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
