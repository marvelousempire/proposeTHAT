#!/usr/bin/env python3
"""Create a v2 research record from an existing proposeTHAT experiment manifest.

Never executes or installs the candidate. Original manifest stays unchanged.
"""
import argparse
import datetime as dt
import json
from pathlib import Path
from engine.validate_research import audit

def proof():
    return {"state":"unknown","reference":None,"observed_at":None}

def convert(manifest,folder):
    if manifest.get("schema")!="proposethat.experiment/v1":
        raise ValueError("Source is not a proposeTHAT v1 experiment manifest")
    slug=manifest.get("id")
    if not isinstance(slug,str) or len(slug)<3:
        raise ValueError("A stable experiment id is required")
    kind=str(manifest.get("kind","other")).lower()
    if any(k in kind for k in ("llm","model","gguf")): category="model"
    elif any(k in kind for k in ("security","pentest")): category="security"
    elif any(k in kind for k in ("design","css","ux")): category="design"
    elif any(k in kind for k in ("hardware","compute")): category="hardware"
    elif any(k in kind for k in ("skill","instruction")): category="skill"
    else: category="software"
    upstream=manifest.get("upstream",{})
    if not isinstance(upstream,dict): upstream={}
    source=upstream.get("url") or upstream.get("repository") or "source-unverified:"+slug
    review=manifest.get("review_date")
    try: dt.date.fromisoformat(review)
    except (TypeError,ValueError): raise ValueError("Source manifest needs a valid review_date")
    machines=[
        {"id":"fivemac","identity_evidence":"NetworkTHAT/YouSirJuan current reading required",
         "configured_runtime":[],"runtime_evidence":proof(),"memory_gb":None,
         "compute":"Actual configured Apple Silicon runtime unverified","health":"unknown","observed_at":None,
         "custom_tuning":[],"reserved_services":[],"power_mode":None,"tuning_evidence":proof()},
        {"id":"dgx-spark","identity_evidence":"NetworkTHAT/YouSirJuan current reading required",
         "configured_runtime":[],"runtime_evidence":proof(),"memory_gb":None,
         "compute":"Actual configured NVIDIA GB10 runtime unverified","health":"unknown","observed_at":None,
         "custom_tuning":[],"reserved_services":[],"power_mode":None,"tuning_evidence":proof()}
    ]
    strategies=[
        {"id":"fivemac-alone","kind":"single","workers":["fivemac"],"state":"candidate","evidence":proof(),"bottleneck":"Current toolchain and host availability unverified"},
        {"id":"dgx-alone","kind":"single","workers":["dgx-spark"],"state":"candidate","evidence":proof(),"bottleneck":"Current configuration and service contention unverified"},
        {"id":"independent-parallel","kind":"parallel","workers":["fivemac","dgx-spark"],"state":"candidate","evidence":proof(),"bottleneck":"Workload partition and service coordination unverified"},
        {"id":"pipeline","kind":"pipeline","workers":["fivemac","dgx-spark"],"state":"candidate","evidence":proof(),"bottleneck":"Network, staged transfer and owner outputs unmeasured"},
        {"id":"distributed-model","kind":"distributed-model","workers":["fivemac","dgx-spark"],"state":"blocked","evidence":proof(),"bottleneck":"No verified cross-vendor model sharding; irrelevant to non-model candidates unless later justified"}
    ]
    measured={"source":None,"value":None,"unit":None,"workload":None,"observed_at":None}
    r={
      "schema":"proposethat.research-record/v2",
      "identity":{"id":slug,"kind":category,"source":str(source),"reviewed_at":review,
                  "upstream_revision":upstream.get("revision"),"license":upstream.get("license"),
                  "prior_reviews":[folder+"/review.md"]},
      "function_result":{"role":"Investigate "+slug,"expected_result":"Determine whether this candidate adds verified value to the existing THAT ecosystem",
                         "acceptance":["Compare against actual existing owners and observe one reproducible useful output"]},
      "ecosystem":{"owners_compared":["stackTHAT","NetworkTHAT","ClusterTHAT","Automata","ACT V5"],"existing_capabilities":[],"open_owners":["Verify all original product owners and accepted runtime evidence"]},
      "uniqueness":{"external_advantages":[],"our_advantages":[],"overlap":[],"reusable_parts":[]},
      "hardware":{"authority":"YouSirJuan/NetworkTHAT must provide fresh owner observations","inventory_observed_at":None,"machines":machines,"storage_paths":[]},
      "stack":{"runtime_requirements":[],"installed_runtime_evidence":[],"format":None,"model_training":"unverified" if category=="model" else "not-applicable"},
      "cluster":{"owner":"ClusterTHAT","strategies":strategies,"selected_strategy":None,"reason":"No model or program placement qualified from source metadata"},
      "performance":{"baseline":dict(measured),"candidate":dict(measured),"comparison_valid":False},
      "risk_privacy":{"risks":["Unreviewed source and dependencies","Unknown current hardware capacity and permission scope"],
                     "data_boundary":"Private by default; no model execution or public service exposure",
                     "authorization":"not-requested","protect_running_services":True},
      "experiment":{"folder":folder,"setup_state":"prepared","test_state":"not-run",
                    "test_plan":["Pin exact source, license and dependency closure","Compare current owners and hardware","Run isolated original-behavior check","Prove same-work result and rollback"],
                    "rollback":"No production effect; abandon isolated experiment only"},
      "decision":{"state":"hold","reason":"Owner, hardware, actual result and runtime evidence not yet qualified",
                  "next_action":"Verify existing owners and run approved read-only preflight",
                  "human_acceptance":"pending"},
      "presentation":{"mode":"none","receiver_verified":False,"stage_verified":False},
      "receipts":{k:proof() for k in ("source","installed","running","tested","benchmarked","production_changed")}
    }
    errors=audit(r)
    if errors: raise ValueError("Generated packet invalid: "+"; ".join(errors))
    return r

def main():
    p=argparse.ArgumentParser()
    p.add_argument("manifest",type=Path)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    if a.output.exists(): raise SystemExit("Refusing overwrite of earlier research")
    source=json.loads(a.manifest.read_text())
    folder=a.manifest.parent.as_posix()
    result=convert(source,folder)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2)+"\n")
    print("Created safe v2 record:",a.output)

if __name__=="__main__": main()
