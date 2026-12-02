#!/usr/bin/env python3
"""Explicit local proposeTHAT -> Market Compass intake with owner readback."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from routing.trading_intake import route  # noqa: E402

ALLOWED_HOSTS = {"127.0.0.1", "localhost", "::1", "market-compass.localhost"}


def local_base(raw: str) -> str:
    parsed = urlsplit(raw)
    if (parsed.scheme != "http" or parsed.hostname not in ALLOWED_HOSTS
            or parsed.username or parsed.password or parsed.path not in {"", "/"}
            or parsed.query or parsed.fragment):
        raise ValueError("Intake target must be a plain HTTP loopback Market Compass address.")
    return raw.rstrip("/")


def prepare(description: str, subject: str, goal: str, *, mode: str | None = None,
            source_url: str | None = None, source_revision: str | None = None) -> dict:
    classification = route(description)
    chosen = mode or classification.get("mode")
    if classification.get("route") != "market-compass" and not mode:
        raise ValueError("Cannot assume market/trading intent; classify or supply an explicit mode.")
    if chosen not in {"owner-improvement", "outside-trading-source"}:
        raise ValueError("Unknown Market Compass research mode.")
    if not subject.strip() or not goal.strip():
        raise ValueError("Provide a subject and a research goal.")
    return {
        "mode": chosen,
        "subject": subject.strip(),
        "goal": goal.strip(),
        "source_url": source_url or None,
        "source_revision": source_revision or None,
    }


def deliver(payload: dict, base_url: str, *, opener=urlopen) -> dict:
    """Send a single approved request; verify the owner stored exactly this source."""
    base = local_base(base_url)
    encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    post = Request(base + "/api/proposethat/intakes", data=encoded,
                   headers={"Content-Type": "application/json"}, method="POST")
    with opener(post, timeout=8) as response:
        receipt = json.load(response)
    record_id = receipt.get("id", "")
    if not isinstance(record_id, str) or not record_id.startswith("mcpt-"):
        raise ValueError("Owner did not return a valid intake ID.")
    readback = Request(base + "/api/proposethat/intakes/" + record_id, method="GET")
    with opener(readback, timeout=8) as response:
        saved = json.load(response)
    if (saved.get("id") != record_id or saved.get("request") != payload
            or saved.get("authority", {}).get("trade_execution") is not False
            or saved.get("authority", {}).get("score_influence") is not False
            or saved.get("research_completed") is not False):
        raise ValueError("Owner readback or research-only safety boundary failed.")
    return saved


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--description", required=True, help="Exact request to classify")
    parser.add_argument("--subject", required=True, help="Market Compass or outside source")
    parser.add_argument("--goal", required=True, help="Measurable research request")
    parser.add_argument("--mode", choices=["owner-improvement", "outside-trading-source"])
    parser.add_argument("--source-url")
    parser.add_argument("--source-revision")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("--dry-run", action="store_true", help="Print local packet without sending")
    args = parser.parse_args(argv)
    try:
        payload = prepare(args.description, args.subject, args.goal, mode=args.mode,
                          source_url=args.source_url, source_revision=args.source_revision)
        local_base(args.base_url)
        if args.dry_run:
            print(json.dumps({"not_sent": True, "payload": payload}, indent=2))
            return 0
        receipt = deliver(payload, args.base_url)
        print(json.dumps({
            "result": "saved-and-independently-read-back",
            "id": receipt["id"],
            "mode": receipt["mode"],
            "research_completed": receipt["research_completed"],
            "owner": receipt["owner"],
            "trade_execution": False,
            "score_influence": False,
        }, indent=2))
        return 0
    except (ValueError, HTTPError, URLError, OSError) as exc:
        print("HOLD: Market Compass did not verify the private intake: " + str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
