#!/usr/bin/env python3
"""Offline, non-mutating research record checks; NOT a video rendering test."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def validate():
    m = json.loads((ROOT / "manifest.json").read_text())
    assert m["schema"] == "proposethat.experiment/v1"
    assert m["id"] == "lemo-opuscar"
    assert m["upstream"]["repository"] == "lemomo-ai/lemo-opuscar"
    assert m["features"]["film_styles"] == 99
    assert m["installed"] is False and m["render_tested"] is True
    assert m["method_owner"] == "Compute That"
    assert len(m["upstream"]["revision"]) == 40
    assert m["door"] is None and m["port"] is None
    for path in ("README.md","review.md","Makefile"):
        assert (ROOT/path).is_file() and (ROOT/path).stat().st_size > 0
    return m
if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--check", action="store_true")
    p.add_argument("--test", action="store_true")
    a = p.parse_args()
    m = validate()
    print("PASS: research metadata and source attribution checks.")
    if a.test:
        review=(ROOT/"review.md").read_text()
        for label in ("Super Rick","Scrappy-Doo","Queen Yeah Right","Ace Roundup","Why Guide","Declaration of Intent"):
            assert label in review, f"missing required review: {label}"
        assert m["state"] == "offline-method-audition-tested-upstream-not-installed"
        receipt=json.loads((ROOT/m["proof"]).read_text())
        assert receipt["upstream_executed"] is False
        assert receipt["sandbox"] == {"private_read_denied": True, "network_denied": True}
        assert receipt["frames"] == 120 and receipt["fps"] == 24
        assert receipt["comparison"]["candidate_unique_decoded_frames"] > receipt["comparison"]["baseline_unique_decoded_frames"]
        print("PASS: dated method receipt and non-adoption safeguards; saved media verifies separately.")
