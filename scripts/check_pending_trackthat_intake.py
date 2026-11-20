#!/usr/bin/env python3
"""Validate staged TrackThat intake without falsely including it in generated indexes."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/"intakes/trackthat-live-mixer-20261119"

def check():
    manifest=json.loads((PATH/"manifest.json").read_text())
    data=json.loads((PATH/"recommendations.json").read_text())
    assert manifest["schema"]=="proposethat.pending-intake/v1"
    assert data["schema"]=="proposethat.pending-recommendations/v1"
    assert data["parent_id"]==manifest["id"]
    items=data["recommendations"]
    assert len(items)==12==manifest["catalog_count"]
    ids=[x["id"] for x in items]
    assert len(set(ids))==len(ids)
    for item in items:
        assert item["role"] and item["result"] and item["next_test"]
        assert item["receiving"]["function_owner"].startswith("Nephew")
        assert item["receiving"]["result_owner"].startswith("Niece")
        assert item["adoption_receipt"] is None
        assert item["source_ref"]=="intakes/trackthat-live-mixer-20261119/review.md"
    arc=[x for x in items if x["external_id"]=="arc-sort-0.1.1"]
    assert len(arc)==1 and arc[0]["version"]=="0.1.1" and arc[0]["identity_hold"] is False and arc[0]["upstream"]=="https://github.com/Athlitix/arcsort"
    assert manifest["status"]=="STAGING_MIGRATED_TO_EXPERIMENT_SOURCE" and manifest["not_experiment"] is True
    return {"state":"PASS_SOURCE_MIGRATED_PENDING_ACCEPTANCE","count":len(items),"indexed":False,"installed":False,"arc_sort":"SOURCE_IDENTIFIED_NOT_INSTALLED"}

if __name__=="__main__":
    print(json.dumps(check(),indent=2))
