#!/usr/bin/env python3
"""battery_chain.py — the demo-battery production chain (demos ship GRADED + det ×2).

One command does the full §AG/§AH pipeline for any studio-look demo:
  1. render A -> frames-a/ -> frames-a.txt (sha256 per frame, sorted by name)
  2. PNGS-660 gate: frame count must be <= max_pngs (default 700; the 660-frame demos)
  3. encode raw-a.mp4 (glob pattern, x264 threads=1, crf 17, yuv420p, +faststart, -an)
  4. SELF-CLEAN frames-a/ (frames.txt IS the determinism evidence; ENOSPC rule §AH)
  5. render B -> frames-b.txt -> SELF-CLEAN frames-b/
  6. frames-a.txt == frames-b.txt -> DET PASS (PNG manifests identical cross-run)
  7. GRADE: look_pass_ffmpeg.py -> eq=saturation=1.07,unsharp=5:5:0.7 crf17 bt709 -> final-a.mp4
  8. QC strip: PIL montage of 6 frame grabs (ffprobe-free: ffmpeg -ss -frames:v 1)
Prints a final summary (sha256 of final + manifests + sizes). Exit non-zero on any failure.

Usage:
  python3 battery_chain.py <demo.py> <spec.json> <workdir> <name> [--max-pngs 700] [--seed 1914]
Example:
  python3 battery_chain.py mri_demo.py score.mri-demo.json /home/user/battery/mri mri-a --seed 1973
"""
import hashlib
import os
import subprocess
import sys
import shutil

FFMPEG = os.environ.get("STUDIO_FFMPEG") or shutil.which("ffmpeg") or "/home/user/bin/ffmpeg"
HERE = os.path.dirname(os.path.abspath(__file__))


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def run(cmd, **kw):
    print('+', ' '.join(cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)


def manifest(frames_dir, out_txt):
    files = sorted(f for f in os.listdir(frames_dir) if f.endswith('.png'))
    with open(out_txt, 'w') as fh:
        for f in files:
            fh.write('%s  %s\n' % (sha256_file(os.path.join(frames_dir, f)), f))
    return len(files)


def encode(frames_dir, out_mp4):
    # %05d image2 FAILS on JuiceFS -> glob pattern (lessons register)
    run([FFMPEG, '-y', '-loglevel', 'error', '-framerate', '30',
         '-pattern_type', 'glob', '-i', os.path.join(frames_dir, 'f*.png'),
         '-c:v', 'libx264', '-preset', 'medium', '-threads', '1',
         '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', out_mp4])


def grade(raw, graded, final, seed):
    run([sys.executable, os.path.join(HERE, 'look_pass_ffmpeg.py'), raw, graded, '--seed', str(seed)])
    run([FFMPEG, '-y', '-loglevel', 'error', '-i', graded,
         '-vf', 'eq=saturation=1.07,unsharp=5:5:0.7',
         '-c:v', 'libx264', '-preset', 'medium', '-threads', '1', '-crf', '17',
         '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
         '-color_trc', 'bt709', '-movflags', '+faststart', '-an', final])


def qc_strip(src_mp4, dur_s, out_jpg):
    from PIL import Image
    ts = [int(dur_s * f) for f in (0.08, 0.25, 0.42, 0.58, 0.75, 0.92)]
    grabs = []
    for k, t in enumerate(ts):
        g = os.path.join(os.path.dirname(out_jpg), 'qc-grab-%d.png' % k)
        run([FFMPEG, '-y', '-loglevel', 'error', '-ss', str(max(0, t - 1)), '-i', src_mp4,
             '-frames:v', '1', g])
        grabs.append(Image.open(g).convert('RGB'))
    tw, th = 620, 349
    sheet = Image.new('RGB', (tw * 3 + 16, th * 2 + 8), (24, 20, 16))
    for k, im in enumerate(grabs):
        sheet.paste(im.resize((tw, th), Image.LANCZOS), ((k % 3) * (tw + 8), (k // 3) * (th + 8)))
    sheet.save(out_jpg, quality=88)
    for k in range(len(grabs)):
        os.remove(os.path.join(os.path.dirname(out_jpg), 'qc-grab-%d.png' % k))
    print('QC strip:', out_jpg)


def main():
    a = sys.argv[1:]
    demo, spec, workdir, name = a[0], a[1], a[2], a[3]
    max_pngs = int(a[a.index('--max-pngs') + 1]) if '--max-pngs' in a else 700
    seed = int(a[a.index('--seed') + 1]) if '--seed' in a else 1914
    os.makedirs(workdir, exist_ok=True)

    # 0. disk gate (ENOSPC rule: df BEFORE heavy renders)
    free_kb = shutil.disk_usage(workdir).free
    if free_kb < 3 * 1024 ** 3:
        print('FAIL: <3 GB free (%.1f GB) — clean up before running the chain' % (free_kb / 2 ** 30))
        sys.exit(2)

    raw = os.path.join(workdir, name + '-raw.mp4')
    graded = os.path.join(workdir, name + '-graded.mp4')
    final = os.path.join(workdir, name + '-FINAL.mp4')

    manifests = []
    for run_id in ('a', 'b'):
        frames = os.path.join(workdir, 'frames-' + run_id)
        if os.path.isdir(frames):
            shutil.rmtree(frames)
        run([sys.executable, demo, spec, frames])
        n = manifest(frames, os.path.join(workdir, 'frames-%s.txt' % run_id))
        if n > max_pngs:
            print('PNGS-660 GATE FAIL: %d frames > %d — aborting, frames kept for inspection' % (n, max_pngs))
            sys.exit(3)
        print('run %s: %d frames manifested (PNGS gate OK)' % (run_id, n))
        if run_id == 'a':
            encode(frames, raw)
        shutil.rmtree(frames)          # SELF-CLEAN (frames.txt is the det evidence)
        print('run %s: frames self-cleaned' % run_id)
        manifests.append(os.path.join(workdir, 'frames-%s.txt' % run_id))

    ma, mb = [open(m).read() for m in manifests]
    if ma != mb:
        print('DET FAIL: frame manifests differ between runs')
        sys.exit(4)
    print('DET PASS: %d-line PNG manifests identical across runs' % ma.count('\n'))

    grade(raw, graded, final, seed)
    dur = 22.0
    try:
        out = subprocess.run([FFMPEG, '-i', final, '-f', 'null', '-'], capture_output=True, text=True)
        for line in out.stderr.splitlines():
            if 'Duration:' in line:
                hh, mm, ss = line.split('Duration:')[1].strip().split(',')[0].split(':')
                dur = float(hh) * 3600 + float(mm) * 60 + float(ss)
    except Exception as e:
        raise RuntimeError('duration parse failed for %s: %s' % (final, e)) from e
    qc_strip(final, dur, os.path.join(workdir, name + '-qc-strip.jpg'))

    print('=== BATTERY CHAIN SUMMARY (%s) ===' % name)
    for p in (raw, final, manifests[0], manifests[1], os.path.join(workdir, name + '-qc-strip.jpg')):
        if os.path.isfile(p):
            print('%s  %12d B  %s' % (sha256_file(p)[:16], os.path.getsize(p), p))
    print('raw kept for re-grade; FINAL = deliverable')


if __name__ == '__main__':
    main()
