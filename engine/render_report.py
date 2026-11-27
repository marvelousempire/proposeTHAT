#!/usr/bin/env python3
"""Render a validated research record into a standalone, dependency-free HTML report.

Never fetches a URL, executes an app, or modifies the source record.
"""
import argparse
import html
import json
from pathlib import Path
from engine.validate_research import audit, compare_cluster

SECTIONS=[
("01","IDENTITY","identity"),
("02","FUNCTION / RESULT","function_result"),
("03","ECOSYSTEM","ecosystem"),
("04","UNIQUENESS","uniqueness"),
("05","HARDWARE","hardware"),
("06","STACK","stack"),
("07","CLUSTER","cluster"),
("08","PERFORMANCE","performance"),
("09","RISK & PRIVACY","risk_privacy"),
("10","EXPERIMENT","experiment"),
("11","DECISION","decision"),
("12","PRESENTATION","presentation"),
("13","RECEIPTS","receipts")]

def esc(v):
    if v is None: return "Unknown"
    if isinstance(v,bool): return "Yes" if v else "No"
    return html.escape(str(v),quote=True)

def entries(value,depth=0):
    """Recursive, escaped inspectable values; no raw HTML or model-generated scripts."""
    if isinstance(value,dict):
        return '<dl class="details">'+''.join(
            '<div class="entry"><dt>'+esc(k.replace("_"," "))+'</dt><dd>'+entries(v,depth+1)+'</dd></div>'
            for k,v in value.items())+'</dl>'
    if isinstance(value,list):
        if not value: return '<span class="muted">None recorded</span>'
        return '<ul>'+''.join('<li>'+entries(x,depth+1)+'</li>' for x in value)+'</ul>'
    return '<span class="'+("muted" if value is None else "")+'">'+esc(value)+'</span>'

def render(record):
    errors=audit(record)
    if errors:
        raise ValueError("Invalid research record: "+"; ".join(errors))
    decision=record["decision"]
    proofs=record["receipts"]
    verified=sum(1 for x in proofs.values() if x["state"]=="verified")
    label=esc(record["identity"]["id"])
    deck=esc(record["function_result"]["expected_result"])
    sections=[]
    for index,title,key in SECTIONS:
        sections.append('<section class="chapter" id="section-'+index+'"><div class="section-label">'+index+' / '+title+'</div><div class="section-body">'+entries(record[key])+'</div></section>')
    chips=''.join('<div class="chip"><small>'+esc(k.replace("_"," "))+'</small><strong>'+esc(v["state"])+'</strong></div>' for k,v in proofs.items())
    css=""" :root{color-scheme:light dark;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;--bg:#f7f8f9;--fg:#172028;--muted:#607080;--panel:#fff;--border:#dfe5e8;--accent:#0f746b}
    @media(prefers-color-scheme:dark){:root{--bg:#0d1319;--fg:#e9f1f5;--muted:#9cabb5;--panel:#18212b;--border:#303d48;--accent:#5bd5be}}
    *{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--fg);line-height:1.5}
    main{max-width:1040px;margin:0 auto;padding:48px 24px 100px}.eyebrow{font-size:12px;font-weight:750;letter-spacing:.17em;color:var(--accent);text-transform:uppercase}
    h1{font-size:clamp(32px,6vw,64px);line-height:1.09;letter-spacing:-.045em;margin:15px 0 18px;overflow-wrap:anywhere}.lead{color:var(--muted);font-size:18px;max-width:800px}
    .intro{padding:36px 0 30px;border-bottom:1px solid var(--border)}.summary{display:flex;gap:10px;flex-wrap:wrap;margin-top:23px}.tag{padding:8px 13px;border:1px solid var(--border);border-radius:11px;font-size:13px}
    .stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:25px}.chip{border:1px solid var(--border);border-radius:13px;padding:15px;background:var(--panel)}
    .chip small{display:block;color:var(--muted);text-transform:capitalize}.chip strong{text-transform:capitalize;display:block;margin-top:5px}
    .chapter{display:grid;grid-template-columns:195px minmax(0,1fr);gap:28px;border-bottom:1px solid var(--border);padding:36px 0}.section-label{font-weight:760;font-size:13px;letter-spacing:.065em;color:var(--accent)}
    .section-body{min-width:0}.details{margin:0}.entry{display:grid;grid-template-columns:minmax(125px,190px) minmax(0,1fr);gap:16px;padding:12px 0;border-bottom:1px solid var(--border)}
    .entry:last-child{border-bottom:0}dt{font-size:13px;color:var(--muted);text-transform:capitalize;font-weight:650}dd{margin:0;overflow-wrap:anywhere}
    dd .details{background:var(--panel);border-radius:11px;padding:7px 14px;border:1px solid var(--border)}dd .entry{grid-template-columns:minmax(105px,140px) minmax(0,1fr)}
    li{margin:7px 0}ul{margin:0;padding-left:18px}.muted{color:var(--muted)}.footer{padding-top:40px;color:var(--muted);font-size:13px}
    @media(max-width:700px){main{padding:22px 16px 66px}.stats{grid-template-columns:repeat(2,minmax(0,1fr))}.chapter{grid-template-columns:1fr;gap:13px;padding:25px 0}.entry,dd .entry{grid-template-columns:1fr;gap:3px}}
    @media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""
    return ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<meta name="color-scheme" content="light dark"><title>'+label+' — proposeTHAT</title><style>'+css+'</style></head><body><main>'
            '<header class="intro"><div class="eyebrow">proposeTHAT / Research & Proving Engine v2</div><h1>'+label+'</h1><p class="lead">'+deck+'</p>'
            '<div class="summary"><span class="tag">Decision: '+esc(decision["state"])+'</span><span class="tag">Reviewed '+esc(record["identity"]["reviewed_at"])+'</span>'
            '<span class="tag">Verified proof categories: '+str(verified)+' of '+str(len(proofs))+'</span></div>'
            '<div class="stats">'+chips+'</div></header>'+''.join(sections)+
            '<footer class="footer">Evidence-led research report. Source publication, installation, live service, benchmark and adoption remain separate. No application execution is performed by this HTML report.</footer></main></body></html>')

def main():
    p=argparse.ArgumentParser()
    p.add_argument("record",type=Path)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    record=json.loads(args.record.read_text())
    result=render(record)
    if args.output.exists():
        raise SystemExit("Refusing overwrite of existing report: "+str(args.output))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(result)
    print("Wrote static, escaped report:",args.output)

if __name__=="__main__": main()
