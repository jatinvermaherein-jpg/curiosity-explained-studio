"""Run the ManimCE bench scene twice (Cairo, CPU) and report time/RSS/determinism."""
import hashlib, os, resource, subprocess, sys, time, glob, json

MANIM = '/home/user/.manim-tools/bin/manim'
SCENE = '/home/user/curiosity-explained-studio/experiments/manim-bench/bench_scene.py'
OUT = '/home/user/curiosity-explained-studio/experiments/manim-bench/media'
results = []
for run in (1, 2):
    t0 = time.time()
    p = subprocess.run([MANIM, 'render', '-ql', '--format=png', '--media_dir', OUT, SCENE, 'BenchScene'],
                       capture_output=True, text=True, timeout=540)
    wall = time.time() - t0
    rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024  # cumulative max, MB
    frames = sorted(glob.glob(OUT + '/images/**/BenchScene*.png', recursive=True))
    h = hashlib.sha256()
    for f in frames:
        h.update(open(f, 'rb').read())
    results.append({'run': run, 'wall_s': round(wall, 1), 'rss_mb': round(rss, 1),
                    'frames': len(frames), 'sha256': h.hexdigest(), 'rc': p.returncode,
                    'tail': (p.stdout + p.stderr)[-300:]})
    print(f"run {run}: rc={p.returncode} wall={wall:.1f}s frames={len(frames)} sha={h.hexdigest()[:16]}")
det = results[0]['sha256'] == results[1]['sha256'] and results[0]['frames'] > 0
print('DETERMINISM:', 'PASS' if det else 'FAIL')
print(json.dumps([{k: v for k, v in r.items() if k != 'tail'} for r in results], indent=1))
if results[0]['rc'] != 0:
    print('LAST OUTPUT:', results[0]['tail'])
sys.exit(0 if det and results[0]['rc'] == 0 else 1)
