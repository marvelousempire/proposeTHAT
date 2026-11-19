"""Exercise the real loopback server with a synthetic Media Resolver owner."""
import http.client
import importlib.util
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("proposethat_local_dashboard", ROOT/"apps/local_dashboard.py")
app=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(app)

class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.inbox=Path(self.tmp.name)/"private"/"inbox"
        self.server=app.App(("127.0.0.1",0),app.Handler,9001,self.inbox)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.calls=[]
    def request(self,method,path,payload=None,origin=None):
        c=http.client.HTTPConnection("127.0.0.1",self.server.server_port,timeout=3)
        headers={"Host":"127.0.0.1:"+str(self.server.server_port)}
        if payload is not None:headers["Content-Type"]="application/json"
        if origin is not None:headers["Origin"]=origin
        c.request(method,path,body=json.dumps(payload) if payload is not None else None,headers=headers)
        response=c.getresponse();body=response.read();c.close()
        return response.status,body
    def owner(self,method,path,payload=None,owner_port=9001):
        self.calls.append((method,path))
        if path=="/api/health":return {"ok":True,"id":"media-resolver"}
        if method=="POST":return {"ok":True,"job_id":"job-1"}
        if path=="/api/jobs/job-1":
            return {"ok":True,"job":{"id":"job-1","status":"completed","result":{"resource":{"id":"a"*12},"output_true":True}}}
        if path=="/api/library/"+"a"*12:
            return {"ok":True,"post":{"id":"a"*12,"source_url":"https://www.instagram.com/reel/test/",
                "title":"Detector demo","transcript":"code at https://github.com/example/new-tracker"}}
        raise AssertionError("unexpected owner path "+path)
    def test_local_screen_and_owner_status(self):
        with patch.object(app,"fetch_local",side_effect=self.owner):
            status,html=self.request("GET","/")
            self.assertEqual(status,200)
            self.assertIn(b"Research this",html)
            status,data=self.request("GET","/api/status")
            self.assertEqual(status,200)
            self.assertTrue(json.loads(data)["media_resolver_reachable"])
    def test_real_owner_job_and_private_hold_candidate(self):
        with patch.object(app,"fetch_local",side_effect=self.owner):
            status,data=self.request("POST","/api/share",{"url":"https://www.instagram.com/reel/test/"})
            self.assertEqual(status,202,data)
            self.assertEqual(json.loads(data)["job_id"],"job-1")
            status,result=self.request("GET","/api/job?id=job-1")
            self.assertEqual(status,200,result)
            result=json.loads(result)
            self.assertTrue(result["report_read"])
            self.assertTrue(result["saved"])
            self.assertTrue(result["output_true"])
            self.assertEqual(result["candidate_repository_urls"],["https://github.com/example/new-tracker"])
            saved=json.loads((self.inbox/"media-resolver-job-1.json").read_text())
            self.assertEqual(saved["stage"],"HOLD")
            self.assertFalse(saved["installed"])
            self.assertFalse(saved["approved"])
            self.assertNotIn("transcript",saved)
            self.assertEqual(self.request("GET","/api/job?id=job-1")[0],200)
            self.assertEqual(len(list(self.inbox.glob("*.json"))),1)
    def test_refuses_unsafe_links_and_cross_origin(self):
        with patch.object(app,"fetch_local",side_effect=self.owner):
            for url in ("http://example.org","https://127.0.0.1/secret","https://localhost/"):
                status,_=self.request("POST","/api/share",{"url":url})
                self.assertEqual(status,422,url)
            status,_=self.request("POST","/api/share",{"url":"https://example.org"},origin="https://hostile.example")
            self.assertEqual(status,403)
            self.assertFalse(any(method=="POST" for method,_ in self.calls))
    def test_failed_owner_job_does_not_claim_quality(self):
        def incomplete(method,path,payload=None,owner_port=9001):
            if method=="POST":return {"ok":True,"job_id":"job-1"}
            if path=="/api/jobs/job-1":return {"ok":True,"job":{"id":"job-1","status":"failed"}}
            raise AssertionError(path)
        with patch.object(app,"fetch_local",side_effect=incomplete):
            self.request("POST","/api/share",{"url":"https://youtube.com/watch?v=test"})
            status,data=self.request("GET","/api/job?id=job-1")
            self.assertEqual(status,200,data)
            self.assertFalse(json.loads(data)["output_true"])
            self.assertEqual(json.loads(data)["candidate_stage"],"HOLD")
    def test_rejects_invalid_job_id(self):
        with self.assertRaises(ValueError):app.job_id_from_reply({"ok":True,"job_id":"../secrets"})
if __name__=="__main__":unittest.main()
