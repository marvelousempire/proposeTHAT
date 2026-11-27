"""Read and validate every recommendation child in every proposeTHAT experiment.

No network effects, host probes, installations or AI provider calls.
"""
import json
from pathlib import Path

REQUIRED = ("id","title","role","result","owners","status","evidence_state","source_ref","why","next_test","receiving","adoption_receipt")
STATUS = {"proposed","research","test","verified","integrated","rejected","hold"}
EVIDENCE = {"unverified","verified","failed"}

def scan_recommendations(root, entries):
    found = []
    errors = []
    seen = set()
    parents = {entry["id"] for entry in entries}
    for parent in sorted(parents):
        path = root / "experiments" / parent / "recommendations.json"
        if not path.is_file():
            errors.append(parent + ": missing recommendations.json (no unfiled parent allowed)")
            continue
        try:
            packet = json.loads(path.read_text())
        except (OSError,ValueError) as exc:
            errors.append(parent + ": invalid recommendations JSON: " + str(exc))
            continue
        if packet.get("schema") != "proposethat.recommendations/v1" or packet.get("parent_id") != parent:
            errors.append(parent + ": recommendation schema/parent mismatch")
        children = packet.get("recommendations")
        if not isinstance(children,list) or len(children)==0:
            errors.append(parent + ": missing or empty recommendation children")
            continue
        for i, child in enumerate(children):
            if not isinstance(child,dict):
                errors.append(parent + ": recommendation not an object at index " + str(i))
                continue
            missing = [k for k in REQUIRED if k not in child]
            if missing:
                errors.append(parent + ": child " + str(i) + " missing " + ", ".join(missing))
                continue
            rid = child["id"]
            if not isinstance(rid,str) or not rid.startswith(parent + "-r") or rid in seen:
                errors.append(parent + ": child ID not unique or not parent-bound: " + str(rid))
            seen.add(rid)
            if child["status"] not in STATUS or child["evidence_state"] not in EVIDENCE:
                errors.append(str(rid) + ": invalid state")
            if not isinstance(child["owners"],list) or not child["owners"] or not all(isinstance(o,str) and o.strip() for o in child["owners"]):
                errors.append(str(rid) + ": requires explicit owner names")
            if not isinstance(child["receiving"],dict) or not child["receiving"].get("function_owner") or not child["receiving"].get("result_owner"):
                errors.append(str(rid) + ": missing FUNCTION/RESULT owners")
            if not all(isinstance(child[k],str) and child[k].strip() for k in ("title","role","result","source_ref","why","next_test")):
                errors.append(str(rid) + ": missing explanatory field")
            if child["status"] in ("verified","integrated"):
                if child["evidence_state"]!="verified" or not child["adoption_receipt"]:
                    errors.append(str(rid) + ": claims qualified result without verified receipt")
            if child["source_ref"].startswith("http"):
                errors.append(str(rid) + ": source_ref should be a local linked document")
            elif not (root / child["source_ref"]).is_file():
                errors.append(str(rid) + ": source_ref document missing")
            found.append({
                "id":rid,"parent_id":parent,"title":child["title"],
                "role":child["role"],"result":child["result"],
                "owners":child["owners"],"status":child["status"],
                "evidence_state":child["evidence_state"],
                "source_ref":child["source_ref"],
                "why":child["why"],"next_test":child["next_test"],
                "function_owner":child["receiving"]["function_owner"] if isinstance(child["receiving"],dict) else "",
                "result_owner":child["receiving"]["result_owner"] if isinstance(child["receiving"],dict) else "",
                "adoption_receipt":child["adoption_receipt"]
            })
    if errors: raise ValueError("\n".join(errors))
    return sorted(found,key=lambda x:(x["parent_id"],x["id"]))

def recommendations_table(children,prefix=""):
    lines=[
        "## Living capability and recommendation index",
        "",
        "**"+str(len(children))+" tracked recommendations** linked to **"+str(len({r["parent_id"] for r in children}))+" experiment folders**. Stages reflect linked evidence; source entries alone do not prove current runtime availability.",
        "",
        "Each child has its own original research link, intended THAT owners, FUNCTION/RESULT responsibility, status and next verification step. Full descriptions and source provenance are in the parent \x60recommendations.json\x60.",
        "",
        "| Parent experiment | Recommendation | Intended owners | State | Next proof |",
        "| --- | --- | --- | --- | --- |",
    ]
    def cell(s):return str(s).replace("|","\\|").replace("\n"," ")
    for child in children:
        parent=child["parent_id"]
        lines.append("| ["+cell(parent)+"]("+prefix+"experiments/"+parent+"/) | ["+cell(child["title"])+"]("+prefix+"experiments/"+parent+"/recommendations.json) · `"+child["id"]+"` | "+cell(", ".join(child["owners"]))+" | "+cell(child["status"].upper())+" / "+cell(child["evidence_state"])+" | "+cell(child["next_test"])+" |")
    lines.extend(["","[Machine-readable recommendations]("+prefix+"inventory/recommendations.json) · [Full discovery inventory]("+prefix+"inventory/experiments.json)","","Generated from all \x60experiments/*/recommendations.json\x60; do not manually edit index rows. A missing or unlinked child makes inventory verification fail."])
    return "\n".join(lines)+"\n"

def recommendations_payload(children):
    return json.dumps({"schema":"proposethat.recommendations-index/v1",
                       "source":"experiments/*/recommendations.json",
                       "count":len(children),
                       "experiment_count":len({r["parent_id"] for r in children}),
                       "entries":children},indent=2,ensure_ascii=False)+"\n"
