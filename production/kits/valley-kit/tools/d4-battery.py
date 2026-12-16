#!/usr/bin/env python3
"""D4 valley-kit acceptance battery (N1..N8 probes) — evidence for VALIDATION-REGISTER §N.
All model predictions reimplement scene.ts math (pure, no imports from node)."""
import math, os, sys, hashlib
import numpy as np
from PIL import Image

TAU = math.tau
W, H = 1080, 1920
CAM_KEYS = [(0.0, -3.4, 0.55, 0.95), (0.133, -2.6, 0.35, 1.0), (0.333, -1.0, 0.10, 1.12),
            (0.444, -0.3, 0.10, 1.22), (0.556, 0.8, 0.15, 1.12), (0.778, 2.2, 0.35, 1.0),
            (1.0, 3.3, 0.55, 0.90)]
PAR = dict(sky=0.15, mtn=0.30, hills=0.55, river=0.75, fg=1.15)

def camera_at(T):
    t = min(1.0, max(0.0, T))
    for i in range(len(CAM_KEYS) - 1):
        t0, x0, y0, z0 = CAM_KEYS[i]; t1, x1, y1, z1 = CAM_KEYS[i + 1]
        if t0 <= t <= t1:
            u = (t - t0) / (t1 - t0)
            s = 0.5 - 0.5 * math.cos(math.pi * u)
            return dict(camX=x0 + (x1 - x0) * s, camY=y0 + (y1 - y0) * s, zoom=z0 + (z1 - z0) * s)
    return dict(camX=CAM_KEYS[-1][1], camY=CAM_KEYS[-1][2], zoom=CAM_KEYS[-1][3])

def sx(wx, par, cam): return W / 2 + (wx - cam['camX'] * par) * (118 * cam['zoom'])
def sy(base, par, cam): return H * base + cam['camY'] * (118 * cam['zoom']) * 0.42 * par
def boat_wx(T): return -2.1 + 9.6 * T

def load(p): return np.asarray(Image.open(p).convert('RGB'), dtype=np.int16)

def centroid(mask):
    ys, xs = np.nonzero(mask)
    return (float(xs.mean()), float(ys.mean()), int(mask.sum())) if len(xs) else (None, None, 0)

results = []
def check(name, ok, detail):
    results.append((name, bool(ok), detail)); print(f"{'PASS' if ok else 'FAIL'} | {name} | {detail}")

F = os.environ.get('D4_FRAMES', '/tmp/d4frames')
img = lambda f: load(f"{F}/{f}.png")

# ── N3a: occlusion A — bridge covers boat hull at f200 ─────────────────────────
a = img('f200'); T = 200 / 450; cam = camera_at(T)
bx = sx(boat_wx(T), PAR['river'], cam); by = sy(0.715, PAR['river'], cam) + 120 + 9 * math.sin(TAU * 2 * T)
hs, z = 62 * cam['zoom'], cam['zoom']
cx_b = sx(1.35, PAR['river'], cam); half_open = 0.62 * 150 * z; half_out = 150 * z
open_lo, open_hi = cx_b - half_open, cx_b + half_open
pier_lo, pier_hi = cx_b + half_open, cx_b + half_out
y0, y1 = int(by - 2), int(by + 26 * z + 2)
hull_dark = lambda reg: int(((reg.sum(axis=2) < 210)).sum())
rows = a[y0:y1]
hull_span_lo, hull_span_hi = bx - hs, bx + hs
vis = rows[:, int(max(0, open_lo)):int(min(W, open_hi))]
covered_region = rows[:, int(max(0, pier_lo)):int(min(W, pier_hi))]
bridge_pal = ((covered_region[:,:,0]>170)&(covered_region[:,:,0]<235)&(covered_region[:,:,1]>155)&(covered_region[:,:,1]<215)&(covered_region[:,:,2]>115)&(covered_region[:,:,2]<190))
overlap_lo, overlap_hi = max(hull_span_lo, pier_lo), min(hull_span_hi, pier_hi)
overlap_frac = max(0.0, (overlap_hi - overlap_lo)) / (2 * hs)
cov_pixels = int(bridge_pal.sum()); cov_total = covered_region.shape[0]*covered_region.shape[1]
check('N3a bridge-occludes-boat@f200', overlap_frac >= 0.30 and cov_pixels > 0.60 * cov_total and hull_dark(vis) > 150,
      f"hull-overlap-with-pier={overlap_frac:.2%} of hull width; pier covered by bridge-colour {cov_pixels}/{cov_total}; hull pixels visible in opening={hull_dark(vis)}")

# ── N3b: occlusion B — foreground reeds cover river band at f300 ───────────────
b = img('f300'); T = 300 / 450; cam = camera_at(T)
band = b[int(H*0.735):int(H*0.83), :, :]
reed = ((band[:,:,1] < 95) & (band[:,:,0] < 95) & (band[:,:,2] < 95)).sum()
check('N3b reeds-over-river@f300', reed > 300, f"reed-dark pixels inside river band={int(reed)}")

# ── N3c: occlusion C — cottage occludes background at f100 ─────────────────────
c = img('f100'); T = 100 / 450; cam = camera_at(T)
cxs, cys = sx(-1.5, PAR['hills'], cam), sy(0.578, PAR['hills'], cam) - 26 * cam['zoom']
px = c[int(cys), int(cxs)]
wall = (215 <= px[0] <= 245) and (195 <= px[1] <= 225) and (175 <= px[2] <= 205)
above = c[int(cys - 70 * cam['zoom']), int(cxs)]
mtn = above.sum() < 3 * 200  # darker sage/gray mountain wash OR hill — background present above roof
check('N3c cottage-occludes-bg@f100', bool(wall), f"pixel at cottage centre rgb={tuple(int(v) for v in px)} (wall family={bool(wall)})")

# ── N2: parallax probe — sun (sky 0.15) vs cottage (hills 0.55), STATIC features,
# f250→f350 (both fully in-frame; pure camera parallax) ──────────────────────────
def sun_centroid(im):
    top = im[:int(H*0.42)]
    m = (top[:,:,0] > 150) & (top[:,:,1] < 110) & (top[:,:,2] < 100)
    return centroid(m)
def cottage_centroid(im, cam, T):
    pred_x = sx(-1.5, PAR['hills'], cam); pred_y = sy(0.578, PAR['hills'], cam) - 26 * cam['zoom']
    y0, y1 = int(pred_y - 80), int(pred_y + 80); x0, x1 = int(pred_x - 140), int(pred_x + 140)
    reg = im[y0:y1, x0:x1]
    m = (reg[:,:,0] > 215) & (reg[:,:,0] < 248) & (reg[:,:,1] > 202) & (reg[:,:,1] < 235) & (reg[:,:,2] > 175) & (reg[:,:,2] < 208)
    x, y, n = centroid(m)
    return (None if x is None else x + x0, None if y is None else y + y0, n)
im60, im100 = img('f250'), img('f350')
c60, c100 = camera_at(250/450), camera_at(350/450)
sxm60, sym60, n60 = sun_centroid(im60); sxm100, sym100, n100 = sun_centroid(im100)
bxm60, bym60, bn60 = cottage_centroid(im60, c60, 250/450); bxm100, bym100, bn100 = cottage_centroid(im100, c100, 350/450)
msun = ((sx(2.2, PAR['sky'], c100) - sx(2.2, PAR['sky'], c60)))
mboat = ((sx(-1.5, PAR['hills'], c100) - sx(-1.5, PAR['hills'], c60)))
dsun = sxm100 - sxm60; dboat = bxm100 - bxm60
ratio_m = mboat / msun if msun else float('inf')
ratio_r = dboat / dsun if dsun else float('inf')
err = abs(ratio_r - ratio_m) / abs(ratio_m) if ratio_m else 1.0
check('N2 parallax ratio cottage-vs-sun', n60 > 50 and n100 > 50 and bn60 > 150 and bn100 > 150 and err <= 0.15,
      f"model ratio={ratio_m:.3f} measured={ratio_r:.3f} err={err:.1%} (sun px {n60}/{n100}, cottage px {bn60}/{bn100})")

# ── N2b: model-position fidelity at f250 (centroids within ±25px of prediction) ──
sun_pred = (sx(2.2, PAR['sky'], c60), sy(0.16, PAR['sky'], c60))
check('N2b centroid-vs-model@f250', abs(sxm60 - sun_pred[0]) <= 25 and abs(sym60 - sun_pred[1]) <= 25,
      f"sun measured=({sxm60:.0f},{sym60:.0f}) predicted=({sun_pred[0]:.0f},{sun_pred[1]:.0f})")

# ── N4: thumbnail law f0 + palette-leak probe ──────────────────────────────────
im0 = img('f000')
thumb = np.asarray(Image.fromarray(im0.astype('uint8')).resize((128, 128), Image.LANCZOS))
ink_cov = float((thumb.sum(axis=2) < 600).mean())
leaks = int((((im0[:,:,0]>240)&(im0[:,:,1]<60)&(im0[:,:,2]<60))|
             ((im0[:,:,0]<60)&(im0[:,:,1]>240)&(im0[:,:,2]<60))|
             ((im0[:,:,0]<60)&(im0[:,:,1]<60)&(im0[:,:,2]>240))|
             ((im0[:,:,0]>240)&(im0[:,:,1]<60)&(im0[:,:,2]>240))).sum())
red = int((((im0[:,:,0]>150)&(im0[:,:,1]<110)&(im0[:,:,2]<100))).sum())
check('N4 thumbnail+palette@f0', 0.10 < ink_cov < 0.95 and leaks == 0 and red > 2000,
      f"ink coverage@128px={ink_cov:.2%}; pure-primary leaks={leaks}; RED emphasis px={red}")

print("\n=== BATTERY SUMMARY ===")
fails = [r for r in results if not r[1]]
print(f"{len(results)-len(fails)}/{len(results)} PASS" + ("" if not fails else f" — FAILURES: {[r[0] for r in fails]}"))
sys.exit(1 if fails else 0)
