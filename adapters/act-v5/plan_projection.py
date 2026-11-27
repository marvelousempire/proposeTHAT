#!/usr/bin/env python3
"""Read-only ACT V5 projection planner. NO installation, launching, or port allocation."""
import argparse
import json
from pathlib import Path

KINDS = {"document", "image", "video", "audio", "web", "interactive", "game", "camera", "data", "unknown"}
MODES = ("bone-fast-look", "full-grand-canvas")
STATUS = ("verified", "unknown", "failed")

def plan(subject, seats, receivers):
    """All facts must be caller-provided owner observations, never inferred from a repo name."""
    if not isinstance(subject, dict) or not isinstance(seats, list) or not isinstance(receivers, list):
        raise ValueError("expected subject object, seats list, receivers list")
    name = subject.get("id")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("subject.id required")
    kind = subject.get("kind", "unknown")
    if kind not in KINDS:
        raise ValueError("unsupported subject.kind")
    output = {"schema":"proposethat.projection-plan/v1", "subject_id":name,
              "question":"Show this in Grand Canvas?", "choices":[], "status":"hold", "effect":"none"}
    source_ok = subject.get("source_verified") is True
    artifact_ok = subject.get("output_verified") is True
    if not source_ok or not artifact_ok:
        output["reason"] = "Source and actual output must both be verified before projection."
        return output

    requested = subject.get("required_capabilities", [])
    if not isinstance(requested, list) or not all(isinstance(x,str) for x in requested):
        raise ValueError("required_capabilities must be strings")
    eligible = []
    for seat in seats:
        if not isinstance(seat,dict):
            continue
        if (seat.get("status") == "verified" and seat.get("health") == "verified"
                and seat.get("observation_fresh") is True and seat.get("authorized") is True
                and set(requested).issubset(set(seat.get("capabilities", [])))):
            eligible.append(seat)
    eligible.sort(key=lambda x:(x.get("priority",1000),x.get("id","")))
    if not eligible:
        output["reason"] = "No owner-verified, fresh, permitted hardware and stack match."
        return output
    seat = eligible[0]
    output["seat"] = seat["id"]
    for mode in MODES:
        matching = [r for r in receivers if isinstance(r,dict) and
            r.get("mode") == mode and r.get("status") == "verified" and
            r.get("health") == "verified" and r.get("observation_fresh") is True and
            kind in r.get("kinds",[]) and r.get("owner_revision") and
            r.get("controls_authorized") is True]
        if not matching:
            output["choices"].append({"mode":mode,"available":False,"reason":"No verified compatible receiver."})
        else:
            matching.sort(key=lambda x:x["id"])
            picked = matching[0]
            output["choices"].append({"mode":mode,"available":True,
                "receiver_id":picked["id"],"read_only":True})
    if any(c["available"] for c in output["choices"]):
        output["status"]="ready-for-user-choice"
        output["reason"]="Presentation qualification only; no installation, execution or Canvas receiving."
    else:
        output["reason"]="Hardware qualifies but no verified ACT V5 receiver for this media type."
    return output

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",required=True,type=Path,help="Owner-evidence fixture JSON")
    args=p.parse_args()
    packet=json.loads(args.input.read_text())
    print(json.dumps(plan(packet["subject"],packet["seats"],packet["receivers"]),indent=2))

if __name__=="__main__":
    main()
