#!/usr/bin/env python3
"""Minimal job API for the studio worker: GET /health, POST /jobs {name}, GET /jobs/<id>.
Whitelisted jobs only (scripts in infrastructure/portable/jobs/). Stdlib only.

SECURITY (Builder Brief P1-2, 2026-12-20):
  - REQUIRES STUDIO_JOB_TOKEN env var; /jobs and /jobs/<id> demand
    `Authorization: Bearer <token>` or `X-Job-Token: <token>` (constant-time compare).
  - /health stays open for probes.
  - Content-Length capped at 64 KB (413 beyond).
  - Bounded workers: STUDIO_JOB_WORKERS (default 2) concurrent jobs,
    queue depth STUDIO_JOB_QUEUE (default 8); 429 when saturated.
  - Job names whitelist-validated (alnum/-/_ only) + script must exist.
"""
import hmac, json, os, subprocess, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "7860"))
JOBS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jobs")
DATA = os.environ.get("STUDIO_DATA", "/data")
TOKEN = os.environ.get("STUDIO_JOB_TOKEN", "")
MAX_BODY = 64 * 1024
MAX_WORKERS = int(os.environ.get("STUDIO_JOB_WORKERS", "2"))
QUEUE_CAP = int(os.environ.get("STUDIO_JOB_QUEUE", "8"))
RESULTS = {}
LOCK = threading.Lock()
SEM = threading.BoundedSemaphore(value=MAX_WORKERS)
RUNNING = [0]  # guarded by LOCK


def allowed(name):
    return bool(name) and all(c.isalnum() or c in "-_" for c in name) and len(name) <= 64


def _authorized(handler):
    if not TOKEN:
        return False
    got = handler.headers.get("Authorization", "")
    if got.startswith("Bearer "):
        got = got[7:]
    got = got or handler.headers.get("X-Job-Token", "")
    return hmac.compare_digest(got, TOKEN)


def run_job(jid, name):
    script = os.path.join(JOBS_DIR, name + ".sh")
    os.makedirs(os.path.join(DATA, "tmp"), exist_ok=True)
    open(os.path.join(DATA, "tmp", "JOB_RUNNING"), "w").close()
    t0 = time.time()
    try:
        SEM.acquire()
        try:
            p = subprocess.run(["bash", script], capture_output=True, text=True, timeout=3600)
            RESULTS[jid].update(status="done" if p.returncode == 0 else "failed",
                                rc=p.returncode, tail=p.stdout[-800:] + p.stderr[-400:],
                                wall=round(time.time() - t0, 1))
        finally:
            SEM.release()
    except Exception as e:
        RESULTS[jid].update(status="failed", error=str(e))
    finally:
        with LOCK:
            RUNNING[0] -= 1
        pth = os.path.join(DATA, "tmp", "JOB_RUNNING")
        if os.path.exists(pth):
            os.remove(pth)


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
            return self._json(200, {"ok": True, "service": "studio-forge",
                                    "queue": RUNNING[0]})
        if not _authorized(self):
            return self._json(401, {"error": "unauthorized"})
        if self.path.startswith("/jobs/"):
            jid = self.path.split("/")[2]
            return self._json(200 if jid in RESULTS else 404, RESULTS.get(jid, {"error": "unknown job"}))
        return self._json(404, {"error": "not found"})

    def do_POST(self):
        if not _authorized(self):
            return self._json(401, {"error": "unauthorized"})
        if self.path != "/jobs":
            return self._json(404, {"error": "not found"})
        n = int(self.headers.get("Content-Length", 0))
        if n > MAX_BODY:
            return self._json(413, {"error": "payload too large"})
        try:
            name = json.loads(self.rfile.read(n)).get("name", "")
        except Exception:
            return self._json(400, {"error": "bad json"})
        if not allowed(name) or not os.path.exists(os.path.join(JOBS_DIR, name + ".sh")):
            return self._json(400, {"error": "unknown job name (whitelist only)"})
        with LOCK:
            if RUNNING[0] >= MAX_WORKERS + QUEUE_CAP:
                return self._json(429, {"error": "queue saturated"})
            RUNNING[0] += 1
        jid = uuid.uuid4().hex[:12]
        RESULTS[jid] = {"name": name, "status": "running", "started": time.time()}
        threading.Thread(target=run_job, args=(jid, name), daemon=True).start()
        self._json(202, {"id": jid, "status": "running"})


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("STUDIO_JOB_TOKEN not set — refusing to serve unauthenticated (set token or STUDIO_JOB_TOKEN to a random secret)")
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
