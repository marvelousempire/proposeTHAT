import importlib.util, json, pathlib, tempfile, threading, unittest, urllib.request, urllib.error
from functools import partial
from http.server import ThreadingHTTPServer
ROOT=pathlib.Path(__file__).resolve().parents[1]/"experiments"/"xray-mirror"
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module
check=load("xray_verify",ROOT/"verify_demo.py")
server=load("xray_server",ROOT/"container"/"serve.py")
class XRayDemo(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root=pathlib.Path(self.tmp.name); (self.root/"upstream").mkdir(); (self.root/"container/site/vendor").mkdir(parents=True)
        tags='<script id="meshmeta" type="application/json">{}</script><script id="meshdata" type="application/octet-stream">AAAA</script>'
        self.data={"upstream/index.html":tags,"container/site/index.html":tags+'<script type="module" src="./demo.mjs"></script>BodyParts3D connect-src \'none\'',"container/site/demo.mjs":"const ready = true;","container/site/vendor/three.module.js":'export const REVISION = "fixture";',"container/site/ATTRIBUTION.txt":"Fixture only"}
        for f,v in self.data.items(): (self.root/f).write_text(v)
        self.lock()
    def lock(self):
        (self.root/"source-lock.json").write_text(json.dumps({"files":{f:check.git_blob((self.root/f).read_bytes()) for f in self.data}}))
    def test_hash_and_geometry(self):
        check.verify(self.root)
        (self.root/"container/site/demo.mjs").write_text("changed")
        with self.assertRaisesRegex(ValueError,"blob mismatch"): check.verify(self.root)
    def test_camera_rejected_even_with_matching_hash(self):
        (self.root/"container/site/demo.mjs").write_text("getUserMedia()"); self.lock()
        with self.assertRaisesRegex(ValueError,"unexpected live"): check.verify(self.root)
    def test_loopback_headers_and_no_listing(self):
        with ThreadingHTTPServer(("127.0.0.1",0),partial(server.Handler,directory=str(self.root/"container/site"))) as srv:
            thread=threading.Thread(target=srv.serve_forever); thread.start()
            try:
                url=f"http://127.0.0.1:{srv.server_port}/"
                for f in ("index.html","demo.mjs","vendor/three.module.js","ATTRIBUTION.txt"):
                    with urllib.request.urlopen(url+f,timeout=2) as r:
                        self.assertEqual(r.status,200); self.assertTrue(r.read(64))
                        self.assertIn("camera=()",r.headers["Permissions-Policy"]); self.assertIn("connect-src 'none'",r.headers["Content-Security-Policy"])
                with self.assertRaises(urllib.error.HTTPError) as cm: urllib.request.urlopen(url+"vendor/",timeout=2)
                self.assertEqual(cm.exception.code,403)
            finally: srv.shutdown(); thread.join()
if __name__=="__main__": unittest.main()
