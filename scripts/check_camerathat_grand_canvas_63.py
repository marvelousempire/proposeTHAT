#!/usr/bin/env python3
"""Source-stage audit of 63 individually tracked CameraTHAT/Grand Canvas requirements."""
import argparse
import json
from pathlib import Path

REL=Path("intakes/camerathat-grand-canvas-63-20261120/feature-catalog.v1.json")
ROOT=Path(__file__).resolve().parents[1]

def check(root=ROOT):
    d=json.loads((root/REL).read_text(encoding="utf-8"))
    if d.get("schema")!="proposethat.full-tool-intake/v1": raise ValueError("wrong intake schema")
    rows=d.get("entries")
    if not isinstance(rows,list) or len(rows)!=63: raise ValueError("63 source tools required")
    ids=[x.get("source_tool_id") for x in rows]
    if len(set(ids))!=63 or any(not x for x in ids): raise ValueError("missing or duplicate tool")
    required={"id","source_tool_id","label","original_order","source_state","role","result",
      "controls_target","acceptance","current_state","next_test","positive_example",
      "negative_example","privacy","adoption_receipt"}
    steps={"source_verified","installed","loaded","runtime_action_tested","output_layer_tested",
      "grand_canvas_received","real_input_verified","independent_receipt"}
    for i,row in enumerate(rows,1):
        if not required.issubset(row):raise ValueError(f"missing catalog fields in {i}")
        if row["original_order"]!=i:raise ValueError(f"reordered instrument {i}")
        if row["id"]!="camera-tool-"+row["source_tool_id"]:raise ValueError("unstable ID")
        a=row["acceptance"]
        if set(a)!=steps:raise ValueError("incomplete acceptance schema")
        if a["independent_receipt"] is not None or any(a[k] is not False for k in steps-{"independent_receipt"}):
            raise ValueError("unearned working claim")
        if not row["positive_example"].startswith("PASS") or not row["negative_example"].startswith("FAIL"):
            raise ValueError("missing PASS/FAIL examples")
        if row["adoption_receipt"] is not None:raise ValueError("unearned adoption")
    if d.get("status")!="SOURCE_CATALOG_COMPLETE_NOT_INSTALLED":
        raise ValueError("source stage cannot mean installed")
    return {"status":"PASS_SOURCE_ONLY","tool_rows":63,"installed_verified":False,
      "grand_canvas_verified":False,"official_generated_index_updated":False}

if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("--root",type=Path,default=ROOT)
    opts=arg.parse_args()
    print(json.dumps(check(opts.root),indent=2))
