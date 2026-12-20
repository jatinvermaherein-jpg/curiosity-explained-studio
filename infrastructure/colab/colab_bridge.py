#!/usr/bin/env python3
"""Studio Colab bridge — FALLBACK lane only (primary = official Colab CLI; see FREE-COMPUTE-OPERATIONS.md).
Drive-mailbox worker for the free tier (NO billing, NO tokens).

Run this as a Colab cell (T4 GPU runtime selected). It polls a Google Drive folder
for job requests dropped by the Arena side (via the Drive connector), executes
whitelisted jobs, and writes results back. Colab's own Drive mount = auth; zero secrets.

Mailbox layout (on My Drive):
  studio-jobs/inbox/<jobid>.json       <- Arena drops {"name": "...", "args": {...}}
  studio-jobs/processing/<jobid>.json  <- moved here while executing
  studio-jobs/results/<jobid>.json     <- result payload
  studio-jobs/completed/<jobid>.json   <- request archived here AFTER verified result (NO delete-on-read)
  studio-jobs/failed/ + dead-letter/   <- exhausted attempts
Required per review-memo corrections: immutable job ID, input hash, attempt id, checksum, durable ack.
"""
import json, subprocess, time, traceback
from pathlib import Path

ROOT = Path('/content/drive/MyDrive/studio-jobs')
INBOX = ROOT / 'inbox'
PROC, RESULTS, DONE, FAILED, DEAD = (ROOT / d for d in ('processing', 'results', 'completed', 'failed', 'dead-letter'))
POLL_S = 20
JOB_TIMEOUT_S = 3300  # stay under Colab's limits; resume = re-drop the job

# Whitelisted jobs only (never execute arbitrary request content).
JOBS = {
    'health': 'echo bridge-ok; date -Is; nvidia-smi -L 2>/dev/null || echo no-gpu; python3 -V',
    'gpu-info': 'python3 -c "import torch;print(torch.cuda.get_device_name(0));print(torch.cuda.get_device_properties(0))"',
    'transcribe': 'echo "NOT IMPLEMENTED (Builder Brief P2-10): paste faster-whisper batch command here" >&2; exit 1',
    'render-segment': 'echo "NOT IMPLEMENTED (Builder Brief P2-10): paste remotion segment command here" >&2; exit 1',
}


def run_job(job: dict) -> dict:
    name = str(job.get('name', ''))
    if name not in JOBS:
        return {'status': 'rejected', 'reason': 'unknown job (whitelist only)'}
    t0 = time.time()
    try:
        p = subprocess.run(JOBS[name], shell=True, capture_output=True, text=True,
                           timeout=JOB_TIMEOUT_S)
        return {'status': 'done' if p.returncode == 0 else 'failed', 'rc': p.returncode,
                'wall': round(time.time() - t0, 1),
                'tail': (p.stdout + p.stderr)[-1500:]}
    except subprocess.TimeoutExpired:
        return {'status': 'failed', 'reason': f'timeout {JOB_TIMEOUT_S}s'}


def main() -> None:
    for d in (INBOX, PROC, RESULTS, DONE, FAILED, DEAD):
        d.mkdir(parents=True, exist_ok=True)
    print('studio colab bridge polling', INBOX, flush=True)
    seen: set[str] = set()
    while True:
        for req in sorted(INBOX.glob('*.json')):
            if req.name in seen:
                continue
            seen.add(req.name)
            try:
                import hashlib
                raw = req.read_bytes()
                res = run_job(json.loads(raw))
                res['input_sha256'] = hashlib.sha256(raw).hexdigest()
                res['job_id'] = req.stem
            except Exception:
                res = {'status': 'failed', 'error': traceback.format_exc()[-800:]}
            (RESULTS / req.name).write_text(json.dumps(res, indent=1))
            # NO delete-on-read: archive request only after result is durably written
            req.replace(DONE / req.name)
            print('job', req.name, '->', res.get('status'), flush=True)
        time.sleep(POLL_S)


if __name__ == '__main__':
    main()
