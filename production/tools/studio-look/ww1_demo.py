#!/usr/bin/env python3
"""ww1_demo.py — BATTERY 2: "One shot. A world war." — the alliance-domino mechanism.
2D/2.5D engraving look (ADR-0018), kernel scope: pure 2D placement + projection camera.

Beats: B1 reveal (six power tiles standing, the shot) · B2 proof (alliance domino: each
declaration topples the next — AUSTRIA → SERBIA → RUSSIA → GERMANY → FRANCE → BRITAIN) ·
B3 consequence (eight days: Jul 28 – Aug 4, 1914) · B4 stillness (endcard).
Tile names = pinned-font raster (Manrope, never hatched); frame-level type = scored layers[]
(Step 2b path). Deterministic (seed 1914).

Usage: python3 ww1_demo.py <spec.json> <out-dir>   (f%04d.png per frame)
"""
import json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from d4_slice import paper_plate, over
from type_layers import composite_type, tag as tag_raster

SEED = 1914
W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
POWERS = ['AUSTRIA', 'SERBIA', 'RUSSIA', 'GERMANY', 'FRANCE', 'BRITAIN']


def sm(p):
    p = min(1.0, max(0.0, p))
    return p * p * (3 - 2 * p)


def vpos(u, knots):
    for (u0, v0), (u1, v1) in zip(knots, knots[1:]):
        if u <= u1:
            t = 0 if u1 == u0 else (u - u0) / (u1 - u0)
            return v0 + (v1 - v0) * sm(t)
    return knots[-1][1]


def hatch_fill(mask_img, angles=(45, 135, 0), thr=(0.15, 0.45, 0.70), period=9):
    w, h = mask_img.size
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    for a, t in zip(angles, thr):
        th = math.radians(a)
        dx, dy = math.cos(th), math.sin(th)
        L = int(math.hypot(w, h)) + 4
        for c in range(-L, L, period):
            d.line([(w / 2 + dx * L - dy * c, h / 2 + dy * L + dx * c),
                    (w / 2 - dx * L - dy * c, h / 2 - dy * L + dx * c)],
                   fill=INK + (int(255 * t),), width=1)
    m = np.asarray(mask_img, 'f4')[..., 3:4] / 255.0
    a = np.asarray(out, 'f4')
    a[..., :3] *= m
    a[..., 3:4] *= m
    return Image.fromarray(np.clip(a, 0, 255).astype('u1'), 'RGBA')


def tile_sprite(w, h, name):
    """Engraved standing slab with its name (pinned Manrope, not hatched)."""
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    dm = ImageDraw.Draw(mask)
    dm.rounded_rectangle([6, 6, w - 6, h - 6], 18, fill=(255, 255, 255, 255))
    base = Image.new('RGBA', (w, h), PAPER + (255,))
    hatch = hatch_fill(mask)
    layer = Image.alpha_composite(
        base, Image.composite(hatch, Image.new('RGBA', (w, h), (0, 0, 0, 0)), mask.split()[3]))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([6, 6, w - 6, h - 6], 18, outline=INK + (255,), width=5)
    lab = tag_raster(name, w - 36, 72, 'Manrope.ttf', 34,
                     ink=INK, bg=PAPER + (232,), border_px=3)
    lh, lw = lab.shape[:2]
    la = lab[..., 3:4] / 255.0
    region = np.asarray(layer, 'f4')
    ry0, rx0 = (h - lh) // 2, (w - lw) // 2
    dst = region[ry0:ry0 + lh, rx0:rx0 + lw]
    region[ry0:ry0 + lh, rx0:rx0 + lw, :3] = lab[..., :3] * la + dst[..., :3] * (1 - la)
    region[ry0:ry0 + lh, rx0:rx0 + lw, 3:4] = np.maximum(dst[..., 3:4], lab[..., 3:4])
    layer = Image.fromarray(np.clip(region, 0, 255).astype('u1'), 'RGBA')
    mk = np.asarray(mask, 'f4')[..., 3:4] / 255.0
    out = np.zeros((h, w, 4), 'f4')
    al = np.asarray(layer, 'f4')
    out[..., :3] = al[..., :3] * mk
    out[..., 3:4] = mk * 255
    return out


def scene_frame(i, n, b, sp):
    shot = b['shot']
    u = i / max(1, n - 1)
    frame = paper_plate()
    cam = b.get('camera', {})
    cfrom, cto = cam.get('from', [1.05, 0]), cam.get('to', [1.05, 0])
    camScale = vpos(u, [(0, cfrom[0]), (1, cto[0])])
    camX = vpos(u, [(0, cfrom[1]), (1, cto[1])])
    cx, cy = W / 2 + camX / 100 * W, H / 2

    TW, TH = 220, 380
    y_base = 660
    xs = [300 + j * 262 for j in range(6)]

    def place_sprite(img, ax, ay, pil_ang, alpha=1.0):
        """Sprite pivot (see run(): pivot at pad centre) lands at (ax, ay)."""
        nonlocal frame
        if alpha <= 0:
            return
        side = img.size[0]
        rot = img.rotate(pil_ang, resample=Image.BICUBIC,
                         center=(side / 2, side / 2), expand=False)
        s = np.asarray(rot, 'f4')
        sh, sw = s.shape[:2]
        px, py = cx + (ax - W / 2), cy + (ay - H / 2)
        x0, y0 = int(px - sw / 2), int(py - sh / 2)
        sh_img = np.asarray(Image.fromarray(np.clip(s[..., 3], 0, 255).astype('u1'))
                            .filter(ImageFilter.GaussianBlur(6)), 'f4') * 0.30
        sh3 = np.zeros((sh, sw, 4), 'f4')
        sh3[..., 3] = sh_img
        sh3[..., 0] = sh3[..., 1] = sh3[..., 2] = 20 * (sh_img / 255.0)
        for lay, (dx, dy) in ((sh3, (7, 11)), (s * alpha, (0, 0))):
            canvas = np.zeros((H, W, 4), 'f4')
            bx, by = x0 + dx, y0 + dy
            ys, ye = max(0, by), min(H, by + sh)
            xs2, xe = max(0, bx), min(W, bx + sw)
            if ye > ys and xe > xs2:
                canvas[ys:ye, xs2:xe] = lay[ys - by:ye - by, xs2 - bx:xe - bx]
            frame = over(canvas, frame)

    # alliance lines (ink) behind tiles
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for a, bb in ((0, 1), (2, 3), (4, 5), (3, 4)):
        d.line([(xs[a] + TW / 2, y_base + 46), (xs[bb] + TW / 2, y_base + 46)],
               fill=INK + (150,), width=3)
    frame = over(np.asarray(ov, 'f4'), frame)

    # tiles: fall order 0..5 with stagger on B2; standing on B1; fallen on B3 (endcard: none)
    for j in range(6):
        if shot == 'endcard':
            continue
        if shot == 'circle-cut' or shot == 'domino':
            pj = sm((u - (0.12 + 0.10 * j)) / 0.20)
            ang = -62.0 * pj
        elif shot == 'aftermath':
            ang = -62.0
        else:
            ang = 0.0
        # pivot = bottom-right corner of the tile (tipping edge)
        pivx = xs[j] + TW / 2 - 6
        pivy = y_base
        place_sprite(sp['tilepads'][j], pivx, pivy, ang)

    if shot == 'aftermath':
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        yb = y_base + 92
        d.line([(xs[0], yb), (xs[5] + TW, yb)], fill=INK + (230,), width=4)
        d.line([(xs[0], yb - 12), (xs[0], yb + 12)], fill=INK + (230,), width=4)
        d.line([(xs[5] + TW, yb - 12), (xs[5] + TW, yb + 12)], fill=INK + (230,), width=4)
        frame = over(np.asarray(ov, 'f4'), frame)
    elif shot == 'circle-reveal':
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        sx, sy = xs[0] - 120, y_base - 240
        for k in range(7):
            a = k * math.pi / 3.5 + 0.3
            d.line([(sx, sy), (sx + 70 * math.cos(a), sy + 70 * math.sin(a))],
                   fill=INK + (220,), width=5)
        d.ellipse([sx - 16, sy - 16, sx + 16, sy + 16], outline=INK + (255,), width=4)
        frame = over(np.asarray(ov, 'f4'), frame)
    elif shot == 'endcard':
        place_sprite(sp['sealpad'], 620, 520, 0.0)

    items = [(L, u) for L in sp['layers'] if L.get('beat') == b.get('id')]
    if items:
        coeffs = (1 / camScale, 0, W / 2 - W / (2 * camScale) - camX / 100 * W, 0,
                  1 / camScale, H / 2 - H / (2 * camScale))
        frame = composite_type(frame, items, coeffs, (W, H))

    yy, xx = np.mgrid[0:H, 0:W]
    rad = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = np.clip(1.0 - 0.32 * np.clip(rad - 0.55, 0, 1) ** 1.6, 0, 1)[..., None]
    frame = frame * vig
    rng = np.random.default_rng(SEED + i)
    frame += rng.normal(0, 2.1, frame.shape)
    return np.clip(frame, 0, 255)


def _pad_pivot(img, piv):
    """Square pad with pivot point (piv in sprite coords) at exact canvas centre."""
    h, w = img.shape[:2]
    side = int(2 * math.hypot(w, h))
    pimg = Image.fromarray(np.clip(img, 0, 255).astype('u1'), 'RGBA')
    pad = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    pad.paste(pimg, (side // 2 - int(piv[0]), side // 2 - int(piv[1])))
    return pad


def run(spec_path, out_dir):
    spec = json.load(open(spec_path))
    os.makedirs(out_dir, exist_ok=True)
    TW, TH = 220, 380
    tilepads = []
    for name in POWERS:
        spr = tile_sprite(TW, TH, name)
        tilepads.append(_pad_pivot(spr, (TW - 6, TH)))  # pivot = bottom-right tipping edge
    seal = Image.new('RGBA', (360, 360), (0, 0, 0, 0))
    ds = ImageDraw.Draw(seal)
    ds.ellipse([8, 8, 352, 352], fill=PAPER + (255,), outline=INK + (255,), width=6)
    ds.ellipse([40, 40, 320, 320], outline=INK + (180,), width=3)
    sa = np.asarray(seal, 'f4')
    sealA = np.zeros((360, 360, 4), 'f4')
    sealA[..., :3] = sa[..., :3] * (sa[..., 3:4] / 255.0)
    sealA[..., 3] = sa[..., 3]
    sp = {'tilepads': tilepads, 'sealpad': _pad_pivot(sealA, (180, 180)),
          'layers': spec.get('layers', [])}
    t0 = time.time()
    fi = 0
    for b in spec['beats']:
        n = int(round(b['dur_s'] * spec['fps']))
        for i in range(n):
            fr = scene_frame(i, n, b, sp)
            Image.fromarray(fr.astype('u1')).save(os.path.join(out_dir, 'f%04d.png' % fi))
            if fi % 60 == 0:
                print(f"frame {fi} ({b['shot']} {i}/{n}) {time.time()-t0:.0f}s", flush=True)
            fi += 1
    print(f'done {fi} frames {time.time()-t0:.0f}s')


if __name__ == '__main__':
    run(*sys.argv[1:3])
