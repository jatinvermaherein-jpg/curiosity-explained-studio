#!/usr/bin/env python3
"""run-gates.py — MK-7 gate-profile runner (2026-12-16).

Executes a kit's acceptance battery from a JSON gate profile
(production/engine/gate-profiles/*.json). Auto gates run their real commands;
manual gates are reported PENDING-MANUAL (visual/owner gates never fake-pass).

Gate tools:
  shell        — run `cmd` (repo-root cwd); rc 0 = PASS
  det          — run production/engine/det-harness.py with `cmd` (must contain {out})
  chain-tamper — validate + assemble `segdir`, then flip one byte of a copy and
                 require loud-reject (rc 1) as the tamper PASS condition

Usage:
  python3 production/engine/run-gates.py production/engine/gate-profiles/d3.json [--fast] [--only M2]
  --fast skips gates flagged "expensive"
Exit code = 0 iff every executed auto gate PASSes (manual gates never fail the run).
"""
import json, os, shutil, subprocess, sys, tempfile, time, datetime

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def sha_head(p):
    import hashlib
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]

def run_shell(cmd):
    t0 = time.time()
    r = subprocess.run(cmd, shell=True, cwd=REPO, capture_output=True, text=True)
    return r.returncode == 0, round(time.time() - t0, 2), (r.stdout + r.stderr)[-300:]

def run_det(cmd):
    out = os.path.join(tempfile.gettempdir(), 'mk7-det.mp4')
    report = os.path.join(tempfile.gettempdir(), 'mk7-det-report.json')
    full = f'python3 production/engine/det-harness.py --out {out} --report {report} -- {cmd}'
    ok, wall, tail = run_shell(full)
    return ok, wall, tail

def run_chain_tamper(segdir):
    t0 = time.time()
    tmp = tempfile.mkdtemp(prefix='mk7-tamper-')
    work = os.path.join(tmp, 'seg')
    shutil.copytree(os.path.join(REPO, '..', segdir) if not os.path.isabs(segdir) else segdir, work)
    # normal assemble must PASS
    r1 = subprocess.run(f'python3 production/engine/assemble.py {work} --out {work}/out.mp4', shell=True, cwd=REPO, capture_output=True, text=True)
    if r1.returncode != 0:
        return False, round(time.time() - t0, 2), 'assemble failed on clean copy: ' + (r1.stdout + r1.stderr)[-200:]
    # tamper one byte of the second segment -> must FAIL loud
    segs = sorted(f for f in os.listdir(work) if f.startswith('seg-'))
    victim = os.path.join(work, segs[min(1, len(segs) - 1)])
    b = bytearray(open(victim, 'rb').read()); b[-1] ^= 0x5A
    open(victim, 'wb').write(bytes(b))
    r2 = subprocess.run(f'python3 production/engine/assemble.py {work} --out {work}/out2.mp4', shell=True, cwd=REPO, capture_output=True, text=True)
    ok = r2.returncode != 0 and 'ASSEMBLE FAIL' in (r2.stdout + r2.stderr)
    shutil.rmtree(tmp, ignore_errors=True)
    return ok, round(time.time() - t0, 2), 'tamper rc=%d (expected non-zero + ASSEMBLE FAIL)' % r2.returncode

def main():
    argv = sys.argv[1:]
    profile_path = next((a for a in argv if a.endswith('.json')), None)
    if not profile_path:
        print('usage: run-gates.py <profile.json> [--fast] [--only ID]'); sys.exit(2)
    fast = '--fast' in argv
    only = argv[argv.index('--only') + 1] if '--only' in argv else None
    profile = json.load(open(profile_path if os.path.isabs(profile_path) else os.path.join(REPO, profile_path)))
    print(f"== MK-7 gate run: {profile['kit']} — {profile['battery']} ==")
    results = []
    for g in profile['gates']:
        if only and g['id'] != only:
            continue
        if g['kind'] == 'manual':
            status = 'PENDING-MANUAL'
            wall, tail = 0, g.get('evidence', 'visual/owner gate — never auto-fails')
        elif fast and g.get('expensive'):
            status, wall, tail = 'SKIPPED-FAST', 0, 'expensive gate skipped by --fast'
        else:
            tool = g.get('tool')
            if tool == 'shell':
                ok, wall, tail = run_shell(g['cmd'])
            elif tool == 'det':
                ok, wall, tail = run_det(g['cmd'])
            elif tool == 'chain-tamper':
                ok, wall, tail = run_chain_tamper(g['segdir'])
            else:
                ok, wall, tail = False, 0, f'unknown tool {tool}'
            status = 'PASS' if ok else 'FAIL'
        results.append({'id': g['id'], 'name': g['name'], 'status': status, 'wall_s': wall, 'note': tail})
        print(f"  {g['id']:>3} {status:<15} {g['name']}  ({wall}s)")
    report = {
        'runner': 'MK-7 run-gates',
        'generated': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'profile': os.path.basename(profile_path),
        'profileSha256_16': sha_head(os.path.join(REPO, profile_path) if not os.path.isabs(profile_path) else profile_path),
        'mode': 'fast' if fast else 'full',
        'results': results,
    }
    outp = os.path.join(tempfile.gettempdir(), f"mk7-report-{profile['kit']}.json")
    json.dump(report, open(outp, 'w'), indent=1)
    executed = [r for r in results if r['status'] in ('PASS', 'FAIL')]
    fails = [r for r in executed if r['status'] == 'FAIL']
    print(f"== {len(executed)} auto gates executed, {len(fails)} FAIL; report -> {outp}")
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
