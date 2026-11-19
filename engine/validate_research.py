#!/usr/bin/env python3
"""proposeTHAT v2: deterministic structural and semantic audit; no host/network effects."""
import argparse
import datetime as dt
import json
from pathlib import Path

try:
    from engine.schema_check import validate_shape
except ModuleNotFoundError:
    from schema_check import validate_shape

REQUIRED = ("identity","function_result","ecosystem","uniqueness","hardware","stack",
            "cluster","performance","risk_privacy","experiment","decision","presentation","receipts")
PROOFS = ("source","installed","running","tested","benchmarked","production_changed")
KINDS = {"model","software","skill","security","design","data","hardware","document","strategy","other"}
STATUS = {"verified","unknown","failed"}
ALLOWED_STATES = {"hold","research","test","adopt","adapt","reuse","reject"}
REQUIRED_STRATEGIES = {"single","parallel","pipeline","distributed-model"}

def audit(record):
    errors=validate_shape(record)
    if errors:
        return errors  # Never perform semantic checks on malformed nested fields.
    if not isinstance(record,dict):
        return ["record must be an object"]
    if record.get("schema") != "proposethat.research-record/v2":
        errors.append("schema must be proposethat.research-record/v2")
    for section in REQUIRED:
        if not isinstance(record.get(section),dict):
            errors.append("missing required object section: "+section)
    if errors:
        return errors
    ident=record["identity"]
    for field in ("id","kind","source","reviewed_at","upstream_revision","license","prior_reviews"):
        if field not in ident: errors.append("identity missing "+field)
    if ident.get("kind") not in KINDS: errors.append("unsupported identity.kind")
    for key in ("role","expected_result","acceptance"):
        if not record["function_result"].get(key): errors.append("function_result missing "+key)
    for side in ("external_advantages","our_advantages"):
        if not isinstance(record["uniqueness"].get(side),list):
            errors.append("uniqueness."+side+" must be an array")
    if not record["ecosystem"].get("owners_compared"):
        errors.append("ecosystem owners_compared required")
    hw=record["hardware"]
    if not hw.get("authority") or not hw.get("machines"):
        errors.append("hardware must name its owner and machine candidates")
    for machine in hw.get("machines",[]):
        if machine.get("health") not in ("verified","stale","unknown","failed"):
            errors.append("machine health must be an evidence state")
        if not isinstance(machine.get("configured_runtime"),list):
            errors.append("machine configured_runtime must be a list")
        if "runtime_evidence" not in machine:
            errors.append("machine runtime_evidence required")
    cluster=record["cluster"]
    strategies=cluster.get("strategies",[])
    kinds={s.get("kind") for s in strategies}
    missing=REQUIRED_STRATEGIES-kinds
    if missing:
        errors.append("cluster strategy comparison missing: "+", ".join(sorted(missing)))
    worker_ids={m.get("id") for m in hw.get("machines",[])}
    for s in strategies:
        if not set(s.get("workers",[])).issubset(worker_ids):
            errors.append("cluster strategy "+str(s.get("id"))+" references unknown worker")
        if s.get("kind")=="distributed-model" and s.get("state")=="qualified":
            if s.get("evidence",{}).get("state")!="verified":
                errors.append("distributed model requires independently verified execution proof")
        if s.get("state")=="qualified" and s.get("evidence",{}).get("state")!="verified":
            errors.append("qualified cluster strategy needs evidence")
    selected=cluster.get("selected_strategy")
    eligible=[s.get("id") for s in strategies if s.get("state")=="qualified" and s.get("evidence",{}).get("state")=="verified"]
    if selected is not None and selected not in eligible:
        errors.append("selected cluster strategy is not qualified by verified evidence")
    receipt=record["receipts"]
    for name in PROOFS:
        proof=receipt.get(name)
        if not isinstance(proof,dict):
            errors.append("missing proof: "+name);continue
        if proof.get("state") not in STATUS:
            errors.append("invalid proof state: "+name)
        if proof.get("state")=="verified" and (not proof.get("reference") or not proof.get("observed_at")):
            errors.append("verified proof requires reference and observed_at: "+name)
    if receipt.get("running",{}).get("state")=="verified" and receipt.get("installed",{}).get("state")!="verified":
        errors.append("running claim requires installed proof")
    if receipt.get("benchmarked",{}).get("state")=="verified" and receipt.get("tested",{}).get("state")!="verified":
        errors.append("benchmarked claim requires tested proof")
    if record["experiment"].get("setup_state") in ("installed","verified-running") and receipt.get("installed",{}).get("state")!="verified":
        errors.append("installed experiment setup requires installed proof")
    if record["experiment"].get("test_state")=="passed" and receipt.get("tested",{}).get("state")!="verified":
        errors.append("passed test requires tested proof")
    perf=record["performance"]
    if perf.get("comparison_valid"):
        if receipt.get("benchmarked",{}).get("state")!="verified":
            errors.append("valid comparison requires benchmark proof")
        for side in ("baseline","candidate"):
            m=perf.get(side,{})
            if not all(m.get(k) is not None for k in ("value","unit","workload","source","observed_at")):
                errors.append("comparison requires fully measured "+side)
        b=perf.get("baseline",{}); c=perf.get("candidate",{})
        if b.get("unit")!=c.get("unit") or b.get("workload")!=c.get("workload"):
            errors.append("different units or workloads are not comparable")
    dec=record["decision"]
    if dec.get("state") not in ALLOWED_STATES:
        errors.append("invalid decision state")
    if dec.get("state") in ("adopt","adapt","reuse") and (receipt.get("tested",{}).get("state")!="verified" or dec.get("human_acceptance")!="accepted"):
        errors.append("adoption must have verified tests and explicit acceptance")
    if record["presentation"].get("stage_verified") and not record["presentation"].get("receiver_verified"):
        errors.append("verified stage requires verified receiver")
    if record["presentation"].get("stage_verified") and receipt.get("running",{}).get("state")!="verified":
        errors.append("stage verified requires running proof")
    if record["risk_privacy"].get("protect_running_services") is not True:
        errors.append("protect_running_services must be true")
    # Source metadata is insufficient to authorize hosted services or private data egress.
    if dec.get("state") in ("adopt","adapt","reuse"):
        local=record["risk_privacy"].get("local_first")
        if not isinstance(local,dict) or any((
                local.get("execution")!="local",
                local.get("inference") not in ("local","none"),
                local.get("browser_control") not in ("local","none"),
                local.get("private_data_egress")!="blocked",
                local.get("cloud_fallback")!="disabled",
                local.get("endpoint_policy")!="deny-by-default",
                local.get("test_state")!="passed",
                not local.get("proven_by"),
        )):
            errors.append("adoption requires independently proven fully local runtime, denied private-data egress and no cloud fallback")
    if receipt.get("production_changed",{}).get("state")=="verified" and record["risk_privacy"].get("authorization")!="verified-effect":
        errors.append("production changes require verified effect authorization")
    return errors

def compare_cluster(record):
    """Planning only: no synthesized speedups, summed VRAM, or machine dispatch."""
    options=record["cluster"]["strategies"]
    return [{"strategy":s["id"],"kind":s["kind"],"workers":s["workers"],
             "state":s["state"],"why":s["bottleneck"],
             "evidence":s["evidence"]["state"]} for s in options]

def main():
    p=argparse.ArgumentParser(description="Validate research record and report qualified cluster strategies")
    p.add_argument("record",type=Path)
    p.add_argument("--cluster",action="store_true")
    args=p.parse_args()
    r=json.loads(args.record.read_text())
    failures=audit(r)
    print(json.dumps({"valid":not failures,"errors":failures,
        "strategies":compare_cluster(r) if args.cluster and not failures else []},indent=2))
    raise SystemExit(2 if failures else 0)

if __name__=="__main__": main()
