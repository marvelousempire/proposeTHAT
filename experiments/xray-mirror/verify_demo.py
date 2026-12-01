#!/usr/bin/env python3
"""Verify pinned original and derived camera-free demo. Never executes browser code."""
import hashlib, json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent
def git_blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
def payload(text, name):
    m=re.search(r'<script id="'+re.escape(name)+r'"[^>]*>(.*?)</script>', text, re.S)
    if not m: raise ValueError('missing '+name)
    return m.group(1)
def verify(root=ROOT):
    lock=json.loads((root/'source-lock.json').read_text())
    for name,expected in lock['files'].items():
        p=root/name
        if p.is_symlink() or git_blob(p.read_bytes())!=expected: raise ValueError('blob mismatch: '+name)
    original=(root/'upstream/index.html').read_text()
    html=(root/'container/site/index.html').read_text()
    js=(root/'container/site/demo.mjs').read_text()
    for name in ('meshmeta','meshdata'):
        if payload(original,name)!=payload(html,name): raise ValueError('changed embedded anatomy '+name)
    if re.search(r'https?://|getUserMedia|localStorage|FaceLandmarker|HandLandmarker|WebSocket|sendBeacon|XMLHttpRequest|fetch\s*\(|srcObject|get\("three"\)',js): raise ValueError('unexpected live or external capability')
    if 'connect-src \'none\'' not in html or '<video' in html or 'BodyParts3D' not in html: raise ValueError('demo boundary or attribution missing')
    tags=re.findall(r'<script\b[^>]*>',html,re.I)
    if tags!=['<script id="meshmeta" type="application/json">','<script id="meshdata" type="application/octet-stream">','<script type="module" src="./demo.mjs">']: raise ValueError('unexpected executable script')
    print('SOURCE_OK: exact source and vendor, unchanged anatomy, camera-free local demo; runtime not verified')
if __name__=='__main__':
    try: verify()
    except (OSError,ValueError,KeyError) as e: sys.exit('HOLD: '+str(e))
