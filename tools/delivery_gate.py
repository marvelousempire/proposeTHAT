"""Read-only audit of experiment delivery; metadata never proves runtime."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def inspect(folder):
    m=json.loads((folder/"manifest.json").read_text())
    plan=folder/"container"/"plan.json"
    missing=[]
    if not plan.is_file(): missing.append("environment plan")
    if not (folder/"container"/"Dockerfile").is_file(): missing.append("build recipe or documented native alternative")
    if not m.get("upstream",{}).get("revision"): missing.append("source pin")
    record=folder.parents[1]/"records"/(folder.name+".v2.json")
    r=json.loads(record.read_text()) if record.is_file() else {}
    for k in ("installed","running","tested","benchmarked"):
        p=r.get("receipts",{}).get(k,{})
        if p.get("state")!="verified" or not p.get("reference") or not p.get("observed_at"): missing.append(k+" receipt")
    if not r.get("presentation",{}).get("receiver_verified"): missing.append("independent receiver")
    return {"id":folder.name,"decision":r.get("decision",{}).get("state","unknown"),"approval":m.get("approval","unknown"),"missing":missing,"state":"REVIEW_REQUIRED" if not missing else "OPEN"}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--require",help="Fail if this named experiment has open gates")
    a=p.parse_args()
    rows=[inspect(f.parent) for f in sorted((ROOT/"experiments").glob("*/manifest.json"))]
    print(json.dumps(rows,indent=2))
    if a.require:
        row=next((r for r in rows if r["id"]==a.require),None)
        if not row or row["missing"]: raise SystemExit(1)
if __name__=="__main__": main()
