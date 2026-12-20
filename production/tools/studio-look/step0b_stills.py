import os as _os
#!/usr/bin/env python3
"""step0b_stills.py — Step 0b acceptance stills battery (motion-review closing test).

Acceptance (REMOTION-KIT-V1-MOTION-REVIEW): render stills at first, middle, last
frame of idx 2, 13, 16 and each seam; assertions:
  1. no blank frame (incl. frame 0 — the Step-0 non-blank fix),
  2. no paper edge (plate-edge guard: no bare-paper band touching any frame edge),
  3. FG moves more than plate (per beat: mean|Δ| of sprite region > plate region).

Method: one --sequence PNG render per contiguous frame span (4 spans), then pick
frames; FG region = dark-mass bbox (sprite silhouettes), plate region = quietest
corner. Writes report JSON + contact sheet to the out dir. Host: Node 20.20.2,
SERIAL renders (no parallel Remotion).

Usage: python3 step0b_stills.py <out-dir>
"""
import json, os, subprocess, sys, time
import numpy as np
from PIL import Image

from pathlib import Path as _Path
KIT = _os.environ.get('STUDIO_KIT_AIRPLANE') or str(_Path(__file__).resolve().parents[2] / 'kits/airplane-remotion-kit')
COMP = 'AeroplaneKit'
FPS = 30
# (span-label, first-frame, last-frame) — covers idx2/13/16 first/mid/last + all six
# seam boundary pairs (cut-1 and cut of 1→2, 2→3, 12→13, 13→14, 15→16, 16→17) + frame 0
SPANS = [('f0', 0, 2), ('idx2', 240, 358), ('idx13', 1445, 1578), ('idx16', 1788, 1936)]
STILLS = [0, 240, 241, 299, 357, 358, 1445, 1446, 1512, 1577, 1578, 1788, 1789, 1862, 1935, 1936]
BEATS = {  # idx → (label, first_frame, mid_frame, last_frame)
    2: ('A03-1954 truck_left', 241, 299, 357),
    13: ('A14-invest truck_left', 1446, 1512, 1577),
    16: ('A17-oval pull', 1789, 1862, 1935),
}
PAPER = np.array([245, 234, 212], 'f4')


def render_spans(out):
    for label, a, b in SPANS:
        d = os.path.join(out, 'span-' + label)
        os.makedirs(d, exist_ok=True)
        if any(f.endswith('.png') for f in os.listdir(d)):
            print('span', label, 'cached', flush=True)
            continue
        cmd = ['npx', 'remotion', 'render', COMP, d, '--sequence',
               '--image-format=png', '--frames=%d-%d' % (a, b), '--log=error',
               '--timeout=240000', '--concurrency=1', '--gl=swangle']
        t0 = time.time()
        r = subprocess.run(cmd, cwd=KIT, capture_output=True, text=True)
        print('span', label, 'rc', r.returncode, '%.0fs' % (time.time() - t0), flush=True)
        if r.returncode != 0:
            print(r.stdout[-2000:], r.stderr[-2000:], flush=True)
            sys.exit(2)


def pick(out):
    """frame → path (handles element-<abs>.png or element-<rel>.png naming)."""
    m = {}
    for label, a, b in SPANS:
        d = os.path.join(out, 'span-' + label)
        files = sorted(f for f in os.listdir(d) if f.endswith('.png'))
        idxs = []
        for f in files:
            n = ''.join(c for c in f if c.isdigit())
            idxs.append(int(n) if n else -1)
        # map by parsed number when it lands inside the span; else by order
        for k, f in enumerate(files):
            if a <= idxs[k] <= b:
                m[idxs[k]] = os.path.join(d, f)
        rel = {i: os.path.join(d, f) for i, f in zip(range(a, b + 1), files)}
        for fr in STILLS:
            if fr not in m and fr in rel:
                m[fr] = rel[fr]
    return m


def lum(img):
    a = np.asarray(img.convert('RGB'), 'f4')
    return a, a.mean(axis=2)


def paper_edge(img):
    """Largest bare-paper band contiguous with any frame edge (px)."""
    a, L = lum(img)
    near_paper = (np.abs(a - PAPER).max(axis=2) < 14) & (L > 200)
    h, w = L.shape
    def band(strip, axis_len):
        # for each edge-parallel line, run of near-paper from the edge inward
        runs = []
        for line in strip:
            r = 0
            for v in line:
                if v:
                    r += 1
                else:
                    break
            runs.append(r)
        return max(runs) if runs else 0
    b1 = band(near_paper[:120, :w], w)          # top
    b2 = band(near_paper[h - 120:, :w][::-1], w)  # bottom
    b3 = band(near_paper[:, :120].T, h)          # left
    b4 = band(near_paper[:, w - 120:][:, ::-1].T, h)  # right
    return max(b1, b2, b3, b4)


def regions(mid_img):
    """FG = dark-mass bbox (sprites); plate = corner with least dark mass."""
    a, L = lum(mid_img)
    h, w = L.shape
    dark = L < 90
    ys, xs = np.nonzero(dark)
    if len(xs) > 200:
        x0, x1 = int(xs.min()), int(xs.max())
        y0, y1 = int(ys.min()), int(ys.max())
    else:
        x0, x1, y0, y1 = w // 4, 3 * w // 4, h // 4, 3 * h // 4
    fg = (slice(max(0, y0 - 30), min(h, y1 + 30)), slice(max(0, x0 - 30), min(w, x1 + 30)))
    corners = {'TL': (slice(0, h // 3), slice(0, w // 3)),
               'TR': (slice(0, h // 3), slice(2 * w // 3, w)),
               'BL': (slice(2 * h // 3, h), slice(0, w // 3)),
               'BR': (slice(2 * h // 3, h), slice(2 * w // 3, w))}
    quiet = min(corners, key=lambda k: dark[corners[k]].mean())
    return fg, corners[quiet], quiet


def shift(a, b):
    """Phase-correlation shift of patch a→b (dx, dy) via FFT."""
    pa = a - a.mean()
    pb = b - b.mean()
    f = np.fft.rfft2(pa) * np.conj(np.fft.rfft2(pb))
    f /= (np.abs(f) + 1e-9)
    c = np.fft.irfft2(f, s=pa.shape)
    iy, ix = np.unravel_index(np.argmax(c), c.shape)
    dy = iy - pa.shape[0] if iy > pa.shape[0] // 2 else iy
    dx = ix - pa.shape[1] if ix > pa.shape[1] // 2 else ix
    return dx, dy


def run(out):
    os.makedirs(out, exist_ok=True)
    render_spans(out)
    m = pick(out)
    missing = [f for f in STILLS if f not in m]
    if missing:
        print('MISSING STILLS:', missing, flush=True)
        sys.exit(3)

    report = {'acceptance': 'no-paper-edge / FG-moves-more / no-blank-frame',
              'comp': COMP, 'fps': FPS, 'stills': {}, 'beats': {}, 'verdict': {}}
    fails = 0

    for fr in STILLS:
        img = Image.open(m[fr])
        a, L = lum(img)
        std = float(L.std())
        edge = paper_edge(img)
        blank = std < 8.0
        bad_edge = edge >= 10
        report['stills'][fr] = {'std': round(std, 2), 'paper_edge_px': edge,
                                'blank': blank, 'paper_edge_fail': bad_edge,
                                'file': os.path.relpath(m[fr], out)}
        fails += blank + bad_edge
        print(f'still {fr}: std={std:.1f} edge={edge}px blank={blank} edgefail={bad_edge}', flush=True)

    for bi, (label, f0, fm, f1) in BEATS.items():
        i0 = Image.open(m[f0])
        im = Image.open(m[fm])
        i1 = Image.open(m[f1])
        fg, pl, qk = regions(im)
        d_fg = float(np.abs(np.asarray(i1.convert('RGB'), 'f4')[fg] - np.asarray(i0.convert('RGB'), 'f4')[fg]).mean())
        d_pl = float(np.abs(np.asarray(i1.convert('RGB'), 'f4')[pl] - np.asarray(i0.convert('RGB'), 'f4')[pl]).mean())
        s_fg = shift(np.asarray(im.convert('L'), 'f4')[fg], np.asarray(i0.convert('L'), 'f4')[fg])
        s_pl = shift(np.asarray(im.convert('L'), 'f4')[pl], np.asarray(i0.convert('L'), 'f4')[pl])
        s_fg = (int(s_fg[0]), int(s_fg[1]))
        s_pl = (int(s_pl[0]), int(s_pl[1]))
        ok = d_fg > d_pl * 1.10
        fails += not ok
        report['beats'][bi] = {'label': label, 'fg_delta': round(d_fg, 2), 'plate_delta': round(d_pl, 2),
                               'fg_shift': s_fg, 'plate_shift': s_pl, 'plate_corner': qk, 'pass': bool(ok)}
        print(f'beat {bi} {label}: fgΔ={d_fg:.2f} plateΔ={d_pl:.2f} fgshift={s_fg} plateshift={s_pl} '
              f'platecorner={qk} -> {"PASS" if ok else "FAIL"}', flush=True)

    report['verdict'] = {'fails': int(fails), 'pass': fails == 0}
    with open(os.path.join(out, 'step0b-report.json'), 'w') as f:
        json.dump(report, f, indent=1)

    # contact sheet: 16 stills 4×4
    tw, th = 480, 270
    sheet = Image.new('RGB', (tw * 4 + 15, th * 4 + 15), (18, 16, 14))
    for k, fr in enumerate(STILLS):
        im = Image.open(m[fr]).convert('RGB').resize((tw, th), Image.LANCZOS)
        sheet.paste(im, ((k % 4) * (tw + 5), (k // 4) * (th + 5)))
    sheet.save(os.path.join(out, 'step0b-sheet.jpg'), quality=87)
    print('VERDICT:', 'PASS' if fails == 0 else f'FAIL ({fails})', flush=True)


if __name__ == '__main__':
    run(sys.argv[1])
