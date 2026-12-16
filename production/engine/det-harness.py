#!/usr/bin/env python3
"""det-harness.py — MK-9 unified determinism harness (2026-12-16).

Runs ONE render command TWICE (serial — parallel renders are UNSAFE in this sandbox),
substituting the {out} placeholder with two distinct output paths, sha256-compares the
results, and emits a machine-readable report. Exit 0 only when both runs are byte-identical.

Usage:
  python3 production/engine/det-harness.py --out /path/base.mp4 --report /path/det-report.json -- <command with {out}>

Rules encoded from live lessons:
  - SERIAL runs only (2-way parallel renders crashed the bundler socket).
  - The command must write EXACTLY to {out}; the harness never filters the command's output.
  - Wall times + hashes recorded ([Measured]); verdict IDENTICAL or DIVERGENT (fail loud, exit 1).
"""
import hashlib, json, os, shlex, subprocess, sys, time, datetime

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def fail(msg):
    print(f'DET-HARNESS FAIL: {msg}')
    sys.exit(1)

def main():
    argv = sys.argv[1:]
    if '--' not in argv:
        fail('usage: det-harness.py --out <base> --report <json> -- <command with {out}>')
    head, cmd_parts = argv[:argv.index('--')], argv[argv.index('--') + 1:]
    if '--out' not in head or '--report' not in head:
        fail('--out and --report are required')
    base = os.path.abspath(head[head.index('--out') + 1])
    report_path = os.path.abspath(head[head.index('--report') + 1])
    tmpl = ' '.join(shlex.quote(c) for c in cmd_parts)
    if '{out}' not in tmpl:
        fail('command must contain the {out} placeholder')
    stem, ext = os.path.splitext(base)
    out_a, out_b = f'{stem}.detA{ext}', f'{stem}.detB{ext}'

    runs = []
    for out in (out_a, out_b):
        if os.path.exists(out):
            os.remove(out)
        t0 = time.time()
        r = subprocess.run(tmpl.replace('{out}', shlex.quote(out)), shell=True)
        wall = round(time.time() - t0, 2)
        if r.returncode != 0:
            fail(f'render command exited {r.returncode} (run -> {out})')
        if not os.path.exists(out):
            fail(f'command produced no file at {out}')
        runs.append({'out': out, 'sha256': sha256(out), 'bytes': os.path.getsize(out), 'wall_s': wall})

    verdict = 'IDENTICAL' if runs[0]['sha256'] == runs[1]['sha256'] else 'DIVERGENT'
    report = {
        'harness': 'MK-9 det-harness',
        'generated': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'command': tmpl,
        'runs': runs,
        'verdict': verdict,
    }
    os.makedirs(os.path.dirname(report_path), exist_ok=True) if os.path.dirname(report_path) else None
    json.dump(report, open(report_path, 'w'), indent=1)
    for r in runs:
        print(f"[Measured] {os.path.basename(r['out'])}: sha256={r['sha256']} bytes={r['bytes']} wall={r['wall_s']}s")
    print(f'DET-HARNESS: {verdict} (report -> {report_path})')
    if verdict != 'IDENTICAL':
        sys.exit(1)

if __name__ == '__main__':
    main()
