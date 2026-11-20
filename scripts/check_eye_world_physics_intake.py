#!/usr/bin/env python3
"""Source-only audit: 20 whole-ecosystem physics candidates, zero invented installs."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
def verify():
    doc=json.loads((ROOT/"intakes/eye-world-physics-20261120/catalog.v1.json").read_text())
    if doc.get("schema")!="proposethat.eye-world-stack-intake/v1":raise ValueError("wrong intake")
    rows=doc.get("items")
    if not isinstance(rows,list) or len(rows)!=20 or doc.get("candidate_count")!=20:raise ValueError("20 candidates required")
    if doc.get("original_requirement_count")!=97:raise ValueError("founder coverage drift")
    if len({x.get("id") for x in rows})!=20:raise ValueError("IDs not unique")
    for i,r in enumerate(rows,1):
        if r.get("id")!=f"EYE-WORLD-R{i:02d}":raise ValueError("missing original order")
        for key in ("name","source_state","owner_repo","role","result","next_test","privacy_and_safety"):
            if not isinstance(r.get(key),str) or not r[key].strip():raise ValueError("missing field: "+key)
        if r.get("installed_verified") is not False or r.get("device_verified") is not False or r.get("adoption_receipt") is not None:
            raise ValueError("unearned proof")
        if r.get("source_path") and not r.get("source"):raise ValueError("missing source URL")
    rec=json.loads((ROOT/"inventory/recommendations.json").read_text())
    if any(x.get("parent_id","").startswith("eye-world-physics") for x in rec.get("entries",[])):
        raise ValueError("staged intake cannot be hand-inserted into generated inventory")
    return {"source_check":"PASS","staged_entries":20,"accepted_installations":0,
            "generated_inventory_edited":False,"real_solver_verified":False}
if __name__=="__main__":
    print(json.dumps(verify(),indent=2))
