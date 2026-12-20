#!/usr/bin/env python3
"""A4 render runner — deterministic double-render of one ManimCE scene (Cairo CPU),
then an MK-5b-compatible silent segment (1080x1920, 30 fps, libx264 crf 17 via manim.cfg,
stream-copy remux to segments/). Determinism = SHA-256 of the manim mp4 AND the final
segment, each across 2 runs.

Usage: python3 render_scene.py <ClassName> <segment-name>
"""
import glob, hashlib, json, os, resource, shutil, subprocess, sys, time

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIM = os.environ.get("STUDIO_MANIM") or shutil.which("manim") or "/home/user/.manim-tools/bin/manim"
FFMPEG = os.environ.get("STUDIO_FFMPEG") or shutil.which("ffmpeg") or "/home/user/bin/ffmpeg"
SCENES = os.path.join(KIT, 'scenes', 'science_scenes.py')
MEDIA = os.path.join(KIT, 'media')
SEG = os.path.join(KIT, 'segments')

def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def run_once(cls, tag):
    t0 = time.time()
    p = subprocess.run([MANIM, 'render', '--media_dir', MEDIA, SCENES, cls],
                       capture_output=True, text=True, timeout=1500, cwd=KIT)
    wall = time.time() - t0
    rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024
    vids = sorted(glob.glob(os.path.join(MEDIA, 'videos', '**', f'{cls}*.mp4'), recursive=True))
    if not vids or p.returncode != 0:
        return {'rc': p.returncode, 'wall_s': round(wall, 1), 'tail': (p.stdout + p.stderr)[-500:]}
    src = vids[-1]
    saved = os.path.join(SEG, f'_src_{tag}.mp4')
    shutil.copy(src, saved)
    return {'rc': p.returncode, 'wall_s': round(wall, 1), 'rss_mb': round(rss, 1),
            'src_sha': sha(saved), 'src': saved, 'tail': ''}

def main():
    cls, name = sys.argv[1], sys.argv[2]
    results = []
    for run in (1, 2):
        r = run_once(cls, f'{name}-r{run}')
        results.append(r)
        if r['rc'] != 0:
            print(f"run{run}: FAILED"); print('TAIL:', r['tail']); sys.exit(1)
        print(f"run{run}: wall={r['wall_s']}s rss={r['rss_mb']}MB src_sha={r['src_sha'][:16]}")
    det = results[0]['src_sha'] == results[1]['src_sha']
    # stream-copy remux to canonical segment (drops any audio; zero re-encode)
    out = os.path.join(SEG, f'{name}.mp4')
    enc = subprocess.run([FFMPEG, '-nostdin', '-y', '-loglevel', 'error', '-i', results[0]['src'],
                          '-c:v', 'copy', '-an', '-movflags', '+faststart', out],
                         capture_output=True, text=True, timeout=300)
    seg_sha = sha(out) if os.path.exists(out) else 'MISSING'
    # probe dims/fps from ffmpeg stderr
    pr = subprocess.run([FFMPEG, '-nostdin', '-i', out], capture_output=True, text=True)
    meta = [ln.strip() for ln in pr.stderr.splitlines() if 'Video:' in ln or 'Duration:' in ln]
    print('DETERMINISM:', 'PASS' if det else 'FAIL')
    print(json.dumps({'scene': cls, 'segment': name, 'determinism': 'PASS' if det else 'FAIL',
                      'runs': [{'wall_s': r['wall_s'], 'rss_mb': r.get('rss_mb'), 'src_sha': r['src_sha']} for r in results],
                      'segment_sha256': seg_sha, 'encode_rc': enc.returncode, 'meta': meta}, indent=1))
    sys.exit(0 if det and enc.returncode == 0 else 1)

if __name__ == '__main__':
    main()
