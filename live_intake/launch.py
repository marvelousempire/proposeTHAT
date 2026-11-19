#!/usr/bin/env python3
"""Local working browser intake: sends jobs to the existing Media Resolver service."""
import json,sys,re,threading,webbrowser
from pathlib import Path
from urllib.parse import urlparse,parse_qs
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from media_resolver_intake import prepare
BASE='http://127.0.0.1:9001'
DEST=Path.home()/'.proposethat'/'private'/'intake'
SAFE=re.compile(r'^[A-Za-z0-9_-]{1,128}$')
def call(method,path,data=None):
    b=json.dumps(data).encode() if data is not None else None
    q=Request(BASE+path,b,headers={'Content-Type':'application/json','Accept':'application/json'},method=method)
    with urlopen(q,timeout=12) as r:
        raw=r.read(2000001)
        if len(raw)>2000000:raise ValueError('Response too large')
        return json.loads(raw)
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def reply(self,obj,status=200):
        b=json.dumps(obj).encode()
        self.send_response(status);self.send_header('Content-Type','application/json');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
    def valid(self):
        host=self.headers.get('Host','')
        origin=self.headers.get('Origin','')
        return host in ('127.0.0.1:8765','localhost:8765') and (not origin or origin in ('http://127.0.0.1:8765','http://localhost:8765'))
    def do_GET(self):
        if not self.valid():return self.reply({'error':'Local browser only'},403)
        u=urlparse(self.path)
        if u.path=='/':
            b=Path(__file__).with_name('dashboard.html').read_bytes()
            self.send_response(200);self.send_header('Content-Type','text/html');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b);return
        if u.path=='/api/status':
            try:
                call('GET','/api/jobs?ids=proposethat-healthcheck')
                return self.reply({'connected':True})
            except HTTPError as e:
                return self.reply({'connected':e.code in (400,404,422),'message':str(e)})
            except Exception as e:return self.reply({'connected':False,'message':str(e)})
        if u.path=='/api/job':
            jid=parse_qs(u.query).get('id',[''])[0]
            if not SAFE.fullmatch(jid):return self.reply({'error':'Invalid job ID'},400)
            try:return self.reply(call('GET','/api/jobs/'+jid))
            except Exception as e:return self.reply({'error':str(e)},502)
        self.reply({'error':'Not found'},404)
    def do_POST(self):
        if not self.valid():return self.reply({'error':'Local browser only'},403)
        if self.headers.get('Content-Type','').split(';')[0]!='application/json':return self.reply({'error':'JSON required'},415)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=16384:return self.reply({'error':'Invalid request size'},413)
            payload=json.loads(self.rfile.read(size))
            if not isinstance(payload,dict):raise ValueError('Expected JSON object')
            if self.path=='/api/submit':
                link=payload.get('url','')
                if not isinstance(link,str) or len(link)>2048:raise ValueError('Invalid link')
                u=urlparse(link)
                if u.scheme not in ('https','http') or not u.hostname or u.username or u.password:raise ValueError('Invalid link')
                import ipaddress
                host=u.hostname.lower()
                if host in ('localhost',) or host.endswith(('.local','.localhost','.internal')):raise ValueError('Local address prohibited')
                try:
                    ip=ipaddress.ip_address(host)
                    if not ip.is_global:raise ValueError('Non-public address prohibited')
                except ValueError as e:
                    if 'prohibited' in str(e):raise
                return self.reply(call('POST','/api/jobs',{'url':link}))
            if self.path=='/api/file':
                jid=payload.get('job_id','')
                if not isinstance(jid,str) or not SAFE.fullmatch(jid):raise ValueError('Invalid job ID')
                record=prepare(call('GET','/api/jobs/'+jid),jid)
                if not record['media_analysis_complete']:return self.reply({'error':'Job has no completed output_true proof; filing blocked'},409)
                DEST.mkdir(parents=True,exist_ok=True,mode=0o700)
                path=DEST/(record['id']+'.json')
                with path.open('x') as f:json.dump(record,f,indent=2)
                return self.reply({'filed':True,'path':str(path),'candidate':record},201)
            return self.reply({'error':'Not found'},404)
        except FileExistsError:return self.reply({'error':'Record already exists; original preserved'},409)
        except Exception as e:return self.reply({'error':str(e)},502)
if __name__=='__main__':
    s=ThreadingHTTPServer(('127.0.0.1',8765),Handler)
    print('Live intake browser: http://127.0.0.1:8765',flush=True)
    threading.Timer(.5,lambda:webbrowser.open('http://127.0.0.1:8765')).start()
    try:s.serve_forever()
    except KeyboardInterrupt:pass
