#!/usr/bin/env python3
"""D5 journal-kit acceptance battery (P1..P4) — evidence for VALIDATION-REGISTER §P."""
import math, os, sys
import numpy as np
from PIL import Image

W, H = 1080, 1920
F = os.environ.get('D5_FRAMES', '/tmp/d5frames')
results = []
def check(name, ok, detail):
    results.append((name, bool(ok), detail)); print(f"{'PASS' if ok else 'FAIL'} | {name} | {detail}")
img = lambda f: np.asarray(Image.open(f"{F}/{f}.png").convert('RGB'), dtype=np.int16)

def saturation(im):
    r, g, b = im[:,:,0], im[:,:,1], im[:,:,2]
    mx = np.maximum(np.maximum(r, g), b); mn = np.minimum(np.minimum(r, g), b)
    return float((mx - mn).mean())

def motion_energy(a, b, box=None):
    d = np.abs(a - b).mean(axis=2)
    if box:
        x0, y0, x1, y1 = box
        d = d[y0:y1, x0:x1]
    return float(d.mean())

# ── P1 λ discipline: physical ↔ illustration ↔ physical ───────────────────────
f0, f225, f450 = img('f000'), img('f225'), img('f449')
def teal_count(im):
    # teal water family: b > r+25 and g > r+15
    return int(((im[:,:,2] > im[:,:,0] + 25) & (im[:,:,1] > im[:,:,0] + 15)).sum())
def river_sat(im):
    reg = im[int(H*0.78):int(H*0.91), int(W*0.15):int(W*0.85)]
    mx = reg.max(axis=2); mn = reg.min(axis=2)
    return float((mx - mn).mean())
t0, t225, t450 = teal_count(f0), teal_count(f225), teal_count(f450)
rs0, rs225 = river_sat(f0), river_sat(f225)
check('P1a state triple (phys/ill/phys)', t0 > 8000 and t225 < 0.12 * t0 and t450 > 8000 and rs0 / max(rs225, 1) >= 1.8,
      f"teal px f0={t0} f225={t225} f450={t450}; river-band sat {rs0:.1f}→{rs225:.1f} ({rs0/max(rs225,1):.1f}x)")

# ── P2 spatial continuity: wheel centroid vs MODEL residual, smooth across λ ──
# model reimplementation (mirror scene.ts — no node import)
LKEYS = [(0.00,0),(0.20,0),(0.47,1),(0.60,1),(0.87,0),(1.00,0)]
CAM = [(0.00,-0.55,1.00),(0.20,-0.15,1.04),(0.47,0.15,1.10),(0.60,0.15,1.10),(0.87,-0.15,1.03),(1.00,-0.55,0.98)]
def _smooth(u): return 0.5 - 0.5 * math.cos(math.pi * u)
def lambda_at(T):
    t = min(1, max(0, T))
    for i in range(len(LKEYS)-1):
        t0,l0 = LKEYS[i]; t1,l1 = LKEYS[i+1]
        if t0 <= t <= t1: return l0 + (l1-l0)*_smooth((t-t0)/(t1-t0))
    return 0.0
def camera_at(T):
    t = min(1, max(0, T))
    for i in range(len(CAM)-1):
        t0,x0,z0 = CAM[i]; t1,x1,z1 = CAM[i+1]
        if t0 <= t <= t1:
            s = _smooth((t-t0)/(t1-t0))
            return x0+(x1-x0)*s, z0+(z1-z0)*s
    return CAM[-1][1], CAM[-1][2]
def wheel_model(T):
    lam = lambda_at(T); camX, zoom = camera_at(T)
    p = 0.60*(1-lam) + 1.0*lam
    x = W/2 + (-0.85 - camX*p) * (150*zoom)
    y = H*0.66
    return x, y
def wheel_centroid(im, mx, my):
    x0, y0 = int(mx-110), int(my-110)
    reg = im[y0:y0+220, x0:x0+220]
    m = reg.sum(axis=2) < 330
    ys, xs = np.nonzero(m)
    return (float(xs.mean()) + x0, float(ys.mean()) + y0) if len(xs) else (None, None)
prev_res = None; max_jump = 0; jump_at = None; max_off = 0
for fnum in [90, 105, 120, 135, 150, 165, 180, 195, 210, 225, 240, 255, 270]:
    im = img(f'f{fnum:03d}')
    mx, my = wheel_model(fnum/450)
    x, y = wheel_centroid(im, mx, my)
    if x:
        res = (x - mx, y - my)
        max_off = max(max_off, math.hypot(*res))
        if prev_res:
            jump = math.hypot(res[0]-prev_res[0], res[1]-prev_res[1])
            if jump > max_jump: max_jump, jump_at = jump, fnum
        prev_res = res
check('P2 continuity (model-tracked, no teleporting)', max_jump <= 6.0 and max_off <= 30.0,
      f"max residual jump {max_jump:.1f}px at f{jump_at}; max |residual| {max_off:.1f}px (samples 90→270 step 15)")

# ── P3 printed stillness + diagram life ───────────────────────────────────────
wheel_box = (int(W*0.12), int(H*0.52), int(W*0.58), int(H*0.82))
arrow_box = (int(W*0.10), int(H*0.74), int(W*0.95), int(H*0.86))  # river arrow band
me_phys = motion_energy(img('f030'), img('f034'), wheel_box)
me_ill = motion_energy(img('f225'), img('f229'), wheel_box)
arrow_life = motion_energy(img('f225'), img('f229'), arrow_box)
check('P3a printed stillness', me_phys >= 5 * max(me_ill, 0.01),
      f"wheel-region motion f30-34={me_phys:.2f} vs f225-229={me_ill:.2f} ({me_phys/max(me_ill,0.01):.1f}x)")
check('P3b diagram life (arrows march while still)', arrow_life > 0.25,
      f"arrow-band motion f225-229={arrow_life:.2f}")

# ── P4 illustration legibility at f225 ────────────────────────────────────────
def paper_family(im):
    return float(((im[:,:,0] > 185) & (im[:,:,1] > 170) & (im[:,:,2] > 145) & ((im.max(axis=2) - im.min(axis=2)) < 78)).mean())
paper, paper0 = paper_family(f225), paper_family(f0)
# label chips: paper chips with ink text near known label zones
def label_ink(im, box):
    x0, y0, x1, y1 = box
    reg = im[y0:y1, x0:x1]
    return int((reg.sum(axis=2) < 240).sum())
li1 = label_ink(f225, (int(W*0.05), int(H*0.30), int(W*0.42), int(H*0.36)))   # wheel axle zone
li2 = label_ink(f225, (int(W*0.55), int(H*0.55), int(W*0.99), int(H*0.62)))   # millstone zone
check('P4 illustration state legible', paper > 0.60 and paper > paper0 and li1 > 300 and li2 > 300,
      f"paper-family {paper:.1%} (f0={paper0:.1%}); label ink wheel-axle={li1}, millstone={li2}")

print("\n=== D5 BATTERY SUMMARY ===")
fails = [r for r in results if not r[1]]
print(f"{len(results)-len(fails)}/{len(results)} PASS" + ("" if not fails else f" — FAILURES: {[r[0] for r in fails]}"))
sys.exit(1 if fails else 0)
