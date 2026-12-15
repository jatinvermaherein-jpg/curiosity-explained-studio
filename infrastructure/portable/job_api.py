#!/usr/bin/env python3
"""Minimal job API for the studio worker: GET /health, POST /jobs {name}, GET /jobs/<id>.
Whitelisted jobs only (scripts in /app/infra/jobs/). Stdlib only. Binds 0.0.0.0."""
import json, os, subprocess, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "7860"))
JOBS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jobs")
DATA = os.environ.get("STUDIO_DATA", "/data")
RESULTS = {}
LOCK = threading.Lock()

def allowed(name):
    return bool(name) and all(c.isalnum() or c in "-_" for c in name)

def run_job(jid, name):
    script = os.path.join(JOBS_DIR, name + ".sh")
    os.makedirs(os.path.join(DATA, "tmp"), exist_ok=True)
    open(os.path.join(DATA, "tmp", "JOB_RUNNING"), "w").close()
    t0 = time.time()
    try:
        p = subprocess.run(["bash", script], capture_output=True, text=True, timeout=3600)
        RESULTS[jid].update(status="done" if p.returncode == 0 else "failed",
                            rc=p.returncode, tail=p.stdout[-800:] + p.stderr[-400:],
                            wall=round(time.time() - t0, 1))
    except Exception as e:
        RESULTS[jid].update(status="failed", error=str(e))
    finally:
        pth = os.path.join(DATA, "tmp", "JOB_RUNNING")
        os.path.exists(pth) and os.remove(pth)

class H(BaseHTTPRequestHandler):
    def log_message(self, fmt, *a):
        print(fmt % a, flush=True)
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path == "/health":
            self._json(200, {"ok": True, "service": "studio-forge",
                             "queue": sum(1 for r in RESULTS.values() if r["status"] == "running")})
        elif self.path.startswith("/jobs/"):
            jid = self.path.split("/")[2]
            self._json(200 if jid in RESULTS else 404, RESULTS.get(jid, {"error": "unknown job"}))
        else:
            self._json(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/jobs":
            return self._json(404, {"error": "not found"})
        n = int(self.headers.get("Content-Length", 0))
        try:
            name = json.loads(self.rfile.read(n)).get("name", "")
        except Exception:
            return self._json(400, {"error": "bad json"})
        if not allowed(name) or not os.path.exists(os.path.join(JOBS_DIR, name + ".sh")):
            return self._json(400, {"error": "unknown job name (whitelist only)"})
        jid = uuid.uuid4().hex[:12]
        RESULTS[jid] = {"name": name, "status": "running", "started": time.time()}
        threading.Thread(target=run_job, args=(jid, name), daemon=True).start()
        self._json(202, {"id": jid, "status": "running"})

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
