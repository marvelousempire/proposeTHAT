#!/usr/bin/env python3
"""Source-bound local God’s Eye View receiver. No remote command or URL input."""
import argparse
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

REVISION = "3aed61757e80a655368c152d8ae733fc8374c068"
LOCK_SHA256 = "da268cea6b047218a44d9dbce9f14ea986085ebc2e051064884c29b4c0eb5bd9"
SOURCE = "https://github.com/bilawalsidhu/gods-eye-view.git"
PORT = 4173
URL = f"http://127.0.0.1:{PORT}/"
HOME = Path.home() / ".local/share/proposethat/gods-eye-view"
RECEIVER = Path.home() / ".local/share/act-v5/product-owners/gods-eye-view/owner.py"


class Refused(RuntimeError):
    pass


def checked(args, cwd=None):
    return subprocess.check_output(args, cwd=cwd, text=True,
                                   stderr=subprocess.PIPE, timeout=600).strip()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def atomic(path, data):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if path.is_symlink():
        raise Refused("Linked receiving file refused.")
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(data)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def fingerprint(pid):
    try:
        return checked(["ps", "-p", str(pid), "-o", "lstart="])
    except (OSError, subprocess.SubprocessError):
        return ""


def free_port():
    with socket.socket() as sock:
        sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
        try:
            sock.bind(("127.0.0.1", PORT))
            return True
        except OSError:
            return False


def ready():
    # Never use a proxy or follow a response to an arbitrary destination.
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
        with opener.open(URL, timeout=2) as response:
            return response.status == 200 and b"<title>God's Eye View</title>" in response.read(65536)
    except OSError:
        return False


class Owner:
    def __init__(self, home=HOME, receiver=RECEIVER):
        self.home = Path(home)
        self.source = self.home / "source"
        self.receipt = self.home / "process.json"
        self.receiver = Path(receiver)

    @contextlib.contextmanager
    def lock(self):
        self.home.mkdir(mode=0o700, parents=True, exist_ok=True)
        if self.home.is_symlink() or self.source.is_symlink():
            raise Refused("Linked owner directory refused.")
        with open(self.home / "operator.lock", "a", opener=lambda p,f: os.open(p,f|os.O_NOFOLLOW,0o600)) as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            yield

    def verified_source(self):
        if not (self.source / ".git").is_dir():
            raise Refused("Receive the pinned source first: make prepare.")
        if (checked(["git", "rev-parse", "HEAD"], self.source) != REVISION
                or checked(["git", "status", "--porcelain", "--untracked-files=all"], self.source)
                or sha(self.source/"package-lock.json") != LOCK_SHA256):
            raise Refused("The source or lock file changed; preserve it and restore the pinned edition.")
        return self.source

    def prepare(self):
        with self.lock():
            if self.record():
                raise Refused("Stop the running owner before preparing it.")
            if not self.source.exists():
                with tempfile.TemporaryDirectory(dir=self.home, prefix="receive-") as tmp:
                    dest = Path(tmp)/"source"
                    subprocess.run(["git","init","-q",str(dest)],check=True,timeout=60)
                    subprocess.run(["git","-C",str(dest),"fetch","--depth=1",SOURCE,REVISION],check=True,timeout=600)
                    subprocess.run(["git","-C",str(dest),"checkout","--detach","FETCH_HEAD"],check=True,timeout=120)
                    dest.rename(self.source)
            root = self.verified_source()
            node = shutil.which("node")
            npm = shutil.which("npm")
            if not node or not npm:
                raise Refused("Install Node.js 24 LTS before receiving.")
            version = checked([node,"--version"])
            if not version.startswith("v24.") or int(version.split(".")[1]) < 14:
                raise Refused("Use Node.js 24.14 or later within the 24 series.")
            subprocess.run([npm,"ci","--ignore-scripts","--no-audit","--no-fund"],cwd=root,check=True,timeout=600)
            subprocess.run([npm,"run","doctor"],cwd=root,check=True,timeout=60)
            self.verified_source()
            atomic(self.receiver,Path(__file__).read_bytes())
            return {"ok":True,"revision":REVISION,"state":"prepared","url":URL}

    def record(self):
        if not self.receipt.exists():
            return None
        if self.receipt.is_symlink():
            raise Refused("Linked process receipt refused.")
        row = json.loads(self.receipt.read_text())
        if (row.get("revision") != REVISION or not isinstance(row.get("pid"),int)
                or row["pid"] <= 1 or not isinstance(row.get("started"),str)):
            raise Refused("Unrecognized process receipt; inspect it before recovery.")
        if not row["started"] or fingerprint(row["pid"]) != row["started"]:
            self.receipt.unlink()
            return None
        try:
            command=checked(["ps","-p",str(row["pid"]),"-o","args="])
            if str(self.source/"node_modules/vite/bin/vite.js") not in command or os.getpgid(row["pid"])!=row["pid"]:
                raise Refused("Process identity changed; no effect attempted.")
        except ProcessLookupError:
            self.receipt.unlink()
            return None
        return row

    def launch(self):
        with self.lock():
            root = self.verified_source()
            row = self.record()
            if row:
                if not ready():
                    raise Refused("Owner process not ready; stop it before retrying.")
                return {"ok":True,"revision":REVISION,"state":"running","url":URL,"reused":True}
            if not free_port():
                raise Refused("Local port 4173 is occupied by another service. No process was stopped.")
            node = shutil.which("node")
            vite = root/"node_modules/vite/bin/vite.js"
            if not node or not vite.is_file():
                raise Refused("Dependencies missing. Run make prepare first.")
            # Do not inherit provider/API credentials from ACT. User-configured local
            # dotenv files remain with this owner. No LAN exposure.
            allowed = ("PATH","HOME","TMPDIR","TEMP","LANG","LC_ALL","SSL_CERT_FILE","NODE_EXTRA_CA_CERTS")
            env = {k:os.environ[k] for k in allowed if k in os.environ}
            with open(self.home/"runtime.log","ab",opener=lambda p,f:os.open(p,f|os.O_NOFOLLOW,0o600)) as log:
                process = subprocess.Popen([node,str(vite),"--host","127.0.0.1","--port",str(PORT),"--strictPort"],
                                           cwd=root,env=env,stdin=subprocess.DEVNULL,stdout=log,stderr=log,start_new_session=True)
            started = fingerprint(process.pid)
            try:
                if not started:
                    raise Refused("Owner process did not start.")
                atomic(self.receipt,json.dumps({"revision":REVISION,"pid":process.pid,"started":started}).encode())
                deadline = time.monotonic()+60
                while time.monotonic() < deadline:
                    if process.poll() is not None:
                        raise Refused("Owner exited. Inspect its private runtime.log.")
                    if ready() and process.poll() is None:
                        return {"ok":True,"revision":REVISION,"state":"running","url":URL,"reused":False}
                    time.sleep(.25)
                raise Refused("Owner was not ready before timeout. Inspect its private runtime.log.")
            except BaseException:
                if process.poll() is None:
                    os.killpg(process.pid,signal.SIGTERM)
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid,signal.SIGKILL)
                        process.wait()
                self.receipt.unlink(missing_ok=True)
                raise

    def status(self):
        with self.lock():
            row=self.record()
            state="running" if row and ready() else "not-ready" if row else "stopped"
            return {"ok":True,"revision":REVISION,"state":state,"url":URL if state=="running" else None}

    def stop(self):
        with self.lock():
            row=self.record()
            if row:
                # A PID is not identity. Match its original start and session.
                if os.getpgid(row["pid"]) != row["pid"] or fingerprint(row["pid"]) != row["started"]:
                    raise Refused("Process identity changed; no process was stopped.")
                os.killpg(row["pid"],signal.SIGTERM)
                for _ in range(50):
                    if free_port():
                        break
                    time.sleep(.1)
                else:
                    raise Refused("Owner has not released its port; inspect before retry.")
                self.receipt.unlink(missing_ok=True)
            return {"ok":True,"revision":REVISION,"state":"stopped","url":None}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action",choices=("prepare","launch","status","stop"))
    action=parser.parse_args().action
    try:
        print(json.dumps(getattr(Owner(),action)()))
        return 0
    except (Refused,OSError,ValueError,subprocess.SubprocessError) as error:
        print(json.dumps({"ok":False,"state":"held","error":str(error) if isinstance(error,Refused) else "Owner operation failed; inspect local prerequisites and retry."}))
        return 2


if __name__=="__main__":
    sys.exit(main())
