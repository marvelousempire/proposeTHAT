#!/usr/bin/env python3
"""Real local proposeTHAT intake console. Standard library, no cloud inference.

Receives a shared public URL through the already-owned Media Resolver API,
watches the real job, and saves its result as a HOLD-stage CameraTHAT candidate.
Does not install or execute downloaded third-party code.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler
import webbrowser
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from media_resolver_intake import prepare, MAX_BYTES

MAX_REQUEST = 12000
URL_LIMIT = 2048
# No proxy and no redirect: a local owner must never redirect us into an outside service.
class RefuseRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Media Resolver redirected outside its local owner")
LOCAL_OPENER = build_opener(ProxyHandler({}), RefuseRedirect())

def fetch_local(method, path, payload=None, owner_port=9001):
    if not (path == "/api/health" or re.fullmatch(r"/api/jobs(?:/[A-Za-z0-9_-]{1,128})?", path) or re.fullmatch(r"/api/library/[a-f0-9]{12}", path)):
        raise ValueError("Unsupported Media Resolver owner path")
    raw = None if payload is None else json.dumps(payload).encode()
    req = Request("http://127.0.0.1:%d%s" % (owner_port, path),
                  data=raw, method=method,
                  headers={"Content-Type": "application/json", "Accept": "application/json"})
    with LOCAL_OPENER.open(req, timeout=10) as response:
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Media Resolver response exceeds 2MB")
    return json.loads(data.decode("utf-8"))

def validate_share_url(value):
    if not isinstance(value, str) or len(value) > URL_LIMIT:
        raise ValueError("Supply one public HTTPS link")
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Share must be a public HTTPS link")
    if parsed.hostname in ("localhost",) or parsed.hostname.endswith((".localhost", ".local", ".internal")):
        raise ValueError("Private and local destinations are not share links")
    try:
        import ipaddress
        ipaddress.ip_address(parsed.hostname)
        raise ValueError("Direct IP addresses are not supported")
    except ValueError as exc:
        if str(exc) == "Direct IP addresses are not supported":
            raise
    return value

def job_id_from_reply(reply):
    if not isinstance(reply, dict):
        raise ValueError("Unexpected Media Resolver admission response")
    choices = [reply.get("job_id"), reply.get("id")]
    if isinstance(reply.get("job"), dict):
        choices += [reply["job"].get("id"), reply["job"].get("job_id")]
    for item in choices:
        if isinstance(item, str) and re.fullmatch(r"[A-Za-z0-9_-]{1,128}", item):
            return item
    raise ValueError("Media Resolver did not return a supported job ID; source response must be checked")

def text_state(reply):
    if not isinstance(reply, dict):
        return "unknown"
    v = reply.get("status")
    if isinstance(v, str):
        return v.lower()
    if isinstance(reply.get("job"), dict) and isinstance(reply["job"].get("status"), str):
        return reply["job"]["status"].lower()
    return "unknown"

def save_private(root, job_id, payload):
    # Only minimal research metadata leaves raw source receipt.
    candidate = prepare(payload, job_id)
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    for folder in (root,root.parent,root.parent.parent):
        os.chmod(folder,0o700)
    path = root / (candidate["id"] + ".json")
    encoded = json.dumps(candidate, indent=2, sort_keys=True).encode() + b"\n"
    fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as handle:
        handle.write(encoded)
    return candidate

def page():
    return r"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>proposeTHAT — Live Intake</title>
<style>:root{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color-scheme:dark;background:#0b1018;color:#f4f7fc}*{box-sizing:border-box}body{margin:0 auto;max-width:1060px;padding:30px}header{display:flex;justify-content:space-between;gap:20px;align-items:center}h1{font-size:clamp(30px,5vw,54px);letter-spacing:-.05em;margin:35px 0 12px}p{line-height:1.5;color:#b3c4d9}.card{border:1px solid #304057;background:#162132;padding:22px;border-radius:18px;margin:18px 0}.tag{font-size:12px;letter-spacing:.08em;color:#aed4ff}.flow{font-size:14px;margin:24px 0;display:flex;flex-wrap:wrap;gap:10px}.flow span{border-radius:12px;background:#20334e;padding:11px}.flow b{color:#88afdb}form{display:flex;gap:8px;flex-wrap:wrap}input{flex:1;min-width:190px;border:1px solid #4e617e;padding:14px;border-radius:11px;background:#0e1723;color:white;font-size:16px}button{border:0;background:#80b8ff;color:#071729;border-radius:11px;font-size:16px;font-weight:700;padding:14px 18px;cursor:pointer}button:disabled{opacity:.5}#output{white-space:pre-wrap;overflow-wrap:anywhere;max-height:360px;overflow:auto;color:#c6d7e6}.pill{display:inline-block;border-radius:99px;padding:6px 10px;border:1px solid #53647c;font-size:12px}.good{color:#a7efc4}.warn{color:#ffd092}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}@media(max-width:710px){body{padding:18px}.grid{grid-template-columns:1fr}}a{color:#b1d8ff}</style></head><body>
<header><strong style="font-size:24px">proposeTHAT <small style="color:#8fa6bf">/ Intake</small></strong><span class="pill">LOCAL LIVE CONSOLE</span></header>
<h1>Share a discovery.<br>See the real result.</h1><p>Use your existing Media Resolver to process a public video or post. This screen reads the actual job and files a safe research candidate. No tracker is installed or approved automatically.</p>
<div class="flow"><span>Media Resolver</span><b>→</b><span>proposeTHAT intake</span><b>→</b><span>Security HOLD</span><b>→</b><span>CameraTHAT audition (not connected)</span></div>
<div class="card"><div class="tag">STEP ONE — SHARE LINK</div><h2>Process a public post</h2><form id="send"><input id="url" type="url" placeholder="https://www.instagram.com/reel/..." required aria-label="Public HTTPS link"><button id="submit" type="submit">Research this</button></form><p id="message" aria-live="polite">Checking the local Media Resolver service…</p></div>
<div class="grid"><section class="card"><div class="tag">LOCAL OWNER STATUS</div><h2 id="owner">Checking…</h2><p id="ownerinfo"></p></section><section class="card"><div class="tag">RECENT LOCAL INTAKES</div><h2 id="count">0 candidates</h2><p>Source leads remain on this Mac, marked HOLD. No unreviewed code is run.</p></section></div>
<section class="card"><div class="tag">LIVE JOB RESULT</div><h2 id="jobtitle">No job submitted</h2><div id="output">Share a link to begin.</div></section>
<p>Security rule: only local services handle your private records. Public URLs are submitted to your already-configured Media Resolver. This interface has no third-party AI API, no browser CDN and no automatic installation.</p>
<script>
const m=document.querySelector('#message'), out=document.querySelector('#output'),jobtitle=document.querySelector('#jobtitle');
async function api(path,options){const r=await fetch(path,Object.assign({credentials:'same-origin',cache:'no-store'},options||{}));const x=await r.json();if(!r.ok)throw Error(x.error||'Request failed');return x}
async function status(){try{const s=await api('/api/status');document.querySelector('#owner').textContent=s.media_resolver_reachable?'Media Resolver connected':'Media Resolver unavailable';document.querySelector('#ownerinfo').textContent=s.media_resolver_reachable?'The existing local owner answered.':'Start your existing Media Resolver before submitting a job.';document.querySelector('#count').textContent=s.candidate_count+' candidates';m.textContent='Local app ready. '+(s.media_resolver_reachable?'Media Resolver responded.':'Media Resolver is not responding on the recorded loopback port.')}catch(e){m.textContent=e.message}}
async function poll(id){for(let i=0;i<180;i++){try{const s=await api('/api/job?id='+encodeURIComponent(id));jobtitle.textContent='Media Resolver job '+id+' — '+s.status;out.textContent=JSON.stringify(s,null,2);if(s.saved||s.terminal){await status();return}}catch(e){out.textContent=e.message;return}await new Promise(r=>setTimeout(r,2500))}m.textContent='Still processing. Job remains in Media Resolver; refresh or try again later.'}
document.querySelector('#send').addEventListener('submit',async e=>{e.preventDefault();const btn=document.querySelector('#submit');btn.disabled=true;m.textContent='Submitting link to Media Resolver…';try{const x=await api('/api/share',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url:document.querySelector('#url').value})});m.textContent='Accepted job '+x.job_id+'. Reading real result…';jobtitle.textContent='Processing '+x.job_id;await poll(x.job_id)}catch(err){m.textContent='HOLD: '+err.message}finally{btn.disabled=false}});
status();
</script></body></html>"""

class App(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True
    def __init__(self, address, handler, owner_port, inbox):
        super().__init__(address, handler)
        self.owner_port = owner_port
        self.inbox = inbox
        self.jobs = {}
        self.lock = threading.Lock()

class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # No URLs or private shared content in terminal logs.
    def send(self, status, obj):
        raw = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers();self.wfile.write(raw)
    def route(self):
        return self.path.split("?",1)[0]
    def local_origin(self):
        if self.headers.get("Host")!="127.0.0.1:%d" % self.server.server_port:
            return False
        origin=self.headers.get("Origin")
        if not origin:return True
        return origin == "http://127.0.0.1:%d" % self.server.server_port
    def do_GET(self):
        if not self.local_origin():
            self.send(403,{"error":"Unexpected local browser host"});return
        from urllib.parse import parse_qs,urlsplit
        path=urlsplit(self.path).path
        if path=="/":
            raw=page().encode()
            self.send_response(200)
            self.send_header("Content-Type","text/html; charset=utf-8")
            self.send_header("Cache-Control","no-store")
            self.send_header("X-Frame-Options","DENY")
            self.send_header("Content-Security-Policy","default-src 'self'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'")
            self.send_header("Content-Length",str(len(raw)))
            self.end_headers();self.wfile.write(raw);return
        if path=="/api/status":
            try:
                health=fetch_local("GET","/api/health",owner_port=self.server.owner_port)
                reachable=health.get("ok") is True and health.get("id")=="media-resolver"
            except Exception:
                reachable=False
            self.send(200,{"media_resolver_reachable":reachable,
                           "candidate_count":len(list(self.server.inbox.glob("media-resolver-*.json"))) if self.server.inbox.exists() else 0,
                           "intake_stage":"HOLD","third_party_execution":False});return
        if path=="/api/job":
            params=parse_qs(urlsplit(self.path).query)
            identifier=params.get("id",[""])[0]
            if not re.fullmatch(r"[A-Za-z0-9_-]{1,128}",identifier):
                self.send(400,{"error":"Invalid job ID"});return
            with self.server.lock:
                if identifier not in self.server.jobs:
                    self.send(404,{"error":"Job not submitted by this local console"});return
            try:
                data=fetch_local("GET","/api/jobs/"+identifier,owner_port=self.server.owner_port)
                job=data.get("job") if isinstance(data.get("job"),dict) else {}
                if data.get("ok") is not True or (job and job.get("id")!=identifier):
                    raise ValueError("Media Resolver job identity mismatch")
                state=text_state(data)
                terminal=state in ("completed","complete","done","succeeded","failed","error","cancelled","canceled")
                result=job.get("result") if isinstance(job.get("result"),dict) else {}
                completed = (result.get("output_true") is True or data.get("output_true") is True)
                identified = []
                report_read = False
                saved=False
                if terminal:
                    with self.server.lock:
                        if not self.server.jobs[identifier].get("recorded"):
                            material=data
                            resource=result.get("resource") if isinstance(result.get("resource"),dict) else {}
                            resource_id=resource.get("id")
                            if state in ("completed","complete","done","succeeded") and isinstance(resource_id,str) and re.fullmatch(r"[a-f0-9]{12}",resource_id):
                                report=fetch_local("GET","/api/library/"+resource_id,owner_port=self.server.owner_port)
                                post=report.get("post") if isinstance(report.get("post"),dict) else {}
                                if report.get("ok") is True and post.get("id")==resource_id:
                                    material={"job":job,"post":post,"result":{"output_true": completed or post.get("output_true") is True}}
                                    completed=material["result"]["output_true"]
                                    report_read=True
                                else:
                                    raise ValueError("Media Resolver report identity mismatch")
                            candidate=save_private(self.server.inbox,identifier,material)
                            self.server.jobs[identifier]["recorded"]=True
                            self.server.jobs[identifier]["candidate"]=candidate
                            self.server.jobs[identifier]["report_read"]=report_read
                        saved=True
                        identified=self.server.jobs[identifier].get("candidate",{}).get("candidate_repository_urls",[])
                        report_read=self.server.jobs[identifier].get("report_read",False)
                self.send(200,{"job_id":identifier,"status":state,"terminal":terminal,
                               "output_true":completed,"saved":saved,
                               "report_read":report_read,
                               "candidate_repository_urls":identified,
                               "candidate_stage":"HOLD" if saved else "awaiting-result",
                               "note":"Requires Cleaner and actual CameraTHAT tests; nothing installed."});return
            except Exception as exc:
                self.send(502,{"error":"Media Resolver job read failed: "+type(exc).__name__});return
        self.send(404,{"error":"Route not found"})
    def do_POST(self):
        if self.route()!="/api/share":
            self.send(404,{"error":"Route not found"});return
        if not self.local_origin() or not self.headers.get("Content-Type","").lower().startswith("application/json"):
            self.send(403,{"error":"Rejected browser origin or content type"});return
        try:
            length=int(self.headers.get("Content-Length","0"))
            if length<=0 or length>MAX_REQUEST:raise ValueError("Invalid request size")
            data=json.loads(self.rfile.read(length))
            link=validate_share_url(data.get("url"))
            admitted=fetch_local("POST","/api/jobs",{"url":link},owner_port=self.server.owner_port)
            identifier=job_id_from_reply(admitted)
            if admitted.get("ok") is not True:
                raise ValueError("Media Resolver admission did not confirm acceptance")
            with self.server.lock:self.server.jobs[identifier]={"recorded":False,"url":link}
            self.send(202,{"job_id":identifier,"status":"submitted","owner":"media-resolver"});return
        except Exception as exc:
            self.send(422,{"error":"Could not submit to local Media Resolver: "+str(exc)[:180]})

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--media-resolver-port",type=int,default=9001)
    parser.add_argument("--no-open",action="store_true")
    parser.add_argument("--port",type=int,default=0,help="Local UI port, 0 chooses a free one")
    args=parser.parse_args()
    if not 1<=args.media_resolver_port<=65535:parser.error("Bad Media Resolver port")
    if not 0<=args.port<=65535:parser.error("Bad UI port")
    inbox=Path.home()/".proposethat"/"private"/"inbox"/"media-resolver"
    server=App(("127.0.0.1",args.port),Handler,args.media_resolver_port,inbox)
    url="http://127.0.0.1:%d/"%server.server_port
    print("proposeTHAT local intake: "+url,flush=True)
    print("Uses existing Media Resolver on 127.0.0.1:%d; no tracker installation."%args.media_resolver_port,flush=True)
    if not args.no_open:webbrowser.open(url)
    try:server.serve_forever(poll_interval=0.3)
    except KeyboardInterrupt:pass
    finally:server.server_close()

if __name__=="__main__":main()
