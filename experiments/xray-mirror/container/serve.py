#!/usr/bin/env python3
"""Static synthetic demo server. Run only in approved isolated environment."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'self'; style-src 'unsafe-inline'; img-src 'self' data:; connect-src 'none'; media-src 'none'; worker-src 'none'; object-src 'none'; frame-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=(), display-capture=()")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
    def list_directory(self, path):
        self.send_error(403, "Directory listing disabled")
        return None
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".mjs": "text/javascript", ".js": "text/javascript"}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--directory",type=Path,required=True)
    p.add_argument("--bind",choices=["127.0.0.1","0.0.0.0"],default="127.0.0.1")
    p.add_argument("--port",type=int,default=8080)
    a=p.parse_args()
    if not a.directory.is_dir() or not (a.directory/"index.html").is_file(): p.error("audited site missing")
    if any(q.is_symlink() for q in a.directory.rglob("*")): p.error("symlink in site")
    with ThreadingHTTPServer((a.bind,a.port),partial(Handler,directory=str(a.directory))) as server:
        server.serve_forever()
if __name__=="__main__": main()
