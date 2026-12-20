#!/usr/bin/env python3
"""bombs_demo.py — BATTERY 4: "One spark. A chain reaction." — detonation MECHANISM ONLY.
2D/2.5D engraving look (ADR-0018), kernel scope: pure 2D placement + projection camera.

Physics-explainer ONLY (no construction/arming detail of any kind): how a detonation
wave works — hot-spot ignition -> subsonic deflagration -> compression ahead of the
front -> shock and chemistry lock together -> the supersonic wave sustains itself.
Beats: B1 reveal (the charge + one hot spot) · B2 proof (4-stage burn-to-detonation
chain) · B3 consequence (5-9 km/s shock; pressure first, fragments second) · B4
stillness (endcard). Memory-safe region compositing (host ~2 GB; /tmp is RAM tmpfs —
NEVER write frame PNGs there). Deterministic (seed 1945).

Usage: python3 bombs_demo.py <spec.json> <out-dir>   (f%04d.png per frame)
"""
import gc, json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from d4_slice import paper_plate, over
from type_layers import render_type_layer, tag as tag_raster, layer_alpha
from ww1_demo import hatch_fill
from mri_demo import (sm, vpos, region_over, shadow_of, blit, pad_pivot, label_raster,
                      _rgba, bed_bar)

SEED = 1945
W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
RED = (173, 64, 50)


def charge_sprite(r=190):
    """Hatched sphere: the energetic charge (engraved look)."""
    w = h = 2 * r + 8
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(mask).ellipse([4, 4, w - 4, h - 4], fill=(255, 255, 255, 255))
    base = Image.new('RGBA', (w, h), PAPER + (255,))
    hatch = hatch_fill(mask)
    layer = Image.alpha_composite(
        base, Image.composite(hatch, Image.new('RGBA', (w, h), (0, 0, 0, 0)), mask.split()[3]))
    d = ImageDraw.Draw(layer)
    d.ellipse([4, 4, w - 4, h - 4], outline=INK + (255,), width=6)
    d.ellipse([r // 2 + 6, r // 2 + 6, w - r // 2 - 6, h - r // 2 - 6], outline=INK + (120,), width=3)
    a = np.asarray(layer, 'f4')
    mk = np.asarray(mask, 'f4')[..., 3:4] / 255.0
    out = np.zeros((h, w, 4), 'f4')
    out[..., :3] = a[..., :3] * mk
    out[..., 3:4] = mk * 255
    return out


def spark_sprite(size=150):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = size // 2
    d.ellipse([c - 24, c - 24, c + 24, c + 24], fill=RED + (255,))
    for k in range(8):
        a2 = k * math.pi / 4 + 0.2
        d.line([(c + 27 * math.cos(a2), c + 27 * math.sin(a2)),
                (c + 57 * math.cos(a2), c + 57 * math.sin(a2))], fill=RED + (230,), width=8)
    return _rgba(img)


def seal_sprite():
    seal = Image.new('RGBA', (360, 360), (0, 0, 0, 0))
    ds = ImageDraw.Draw(seal)
    ds.ellipse([8, 8, 352, 352], fill=PAPER + (255,), outline=INK + (255,), width=6)
    ds.ellipse([40, 40, 320, 320], outline=INK + (180,), width=3)
    return _rgba(seal)


def endcard_base():
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).line([(620, 770), (1300, 770)], fill=INK + (220,), width=5)
    return over(_rgba(ov), paper_plate())


def scene_frame(i, n, b, sp):
    shot = b['shot']
    u = i / max(1, n - 1)
    cam = b.get('camera', {})
    cfrom, cto = cam.get('from', [1.05, 0]), cam.get('to', [1.05, 0])
    camScale = vpos(u, [(0, cfrom[0]), (1, cto[0])])
    camX = vpos(u, [(0, cfrom[1]), (1, cto[1])])

    if shot == 'reveal':
        frame = sp['base_plate'].astype('f4')
        blit(frame, sp['charge'], 760, 540, 0.0, shadow=True)
        spk = 0.35 + 0.65 * sm(u / 0.5)
        blit(frame, sp['spark'], 1035, 385, 0.0, alpha=spk, shadow=False)

    elif shot == 'chain':
        frame = sp['base_plate'].astype('f4')
        px, py = 620, 520
        blit(frame, sp['charge'], px, py, 0.0, shadow=True)
        s2 = 0.25 <= u < 0.5
        s3 = 0.5 <= u < 0.78
        s4 = u >= 0.78
        # hot spot (stage 1) glowing until stage 4
        if u < 0.78:
            glow = 0.5 + 0.5 * math.sin(u * 40)
            blit(frame, sp['spark'], px + 150, py - 110, 0.0, alpha=0.55 + 0.35 * glow, shadow=False)
        # region overlays around the charge (region x 60..1460, y 120..900)
        ov = Image.new('RGBA', (1400, 780), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        if u < 0.5:
            # deflagration front: wavy burn line creeping across the charge (stage 1-2)
            t = sm(u / 0.45)
            fx = px - 180 + 360 * t
            pts = [(fx + 14 * math.sin(yy * 0.08 + u * 30), yy) for yy in range(py - 170, py + 175, 12)]
            d.line([(x - 60, y - 120) for x, y in pts], fill=RED + (220,), width=9)
            d.line([(x - 52, y - 120) for x, y in pts], fill=RED + (90,), width=18)
        if s2 or s3:
            # stage-2 label context: subsonic ticks behind the front
            for k in range(5):
                yy = py - 130 + k * 65
                x0 = px - 175 + 360 * sm(u / 0.45) - 60 - k * 12
                d.line([(x0 - 42, yy - 120), (x0 - 12, yy - 120)], fill=INK + (140,), width=4)
        if s3:
            # compression: stacked arrows piling into a shock band at the right rim
            for k in range(6):
                x0 = px + 150 + k * 26 - 60
                ya = py - 120
                d.line([(x0, ya + 80), (x0 + 18, ya + 120), (x0, ya + 160)], fill=INK + (200,), width=5)
            d.rectangle([px + 172 - 60, py - 120, px + 196 - 60, py - 120 + 340], fill=(58, 40, 24, 60))
        if s4:
            # detonation: double shock front racing outward
            for k in range(3):
                r = max(20.0, 120 + 620 * ((u - 0.78) * 3.0 - k * 0.16))
                if r < 1300:
                    a2 = int(215 * max(0.0, 1 - (u - 0.78) * 2.2) * (1 if k % 2 == 0 else 0.55))
                    d.arc([px - r - 60, py - r - 120, px + r - 60, py + r - 120], 0, 360, fill=RED + (a2,), width=9)
                    d.arc([px - r + 16 - 60, py - r + 16 - 120, px + r + 16 - 60, py + r + 16 - 120], 0, 360,
                          fill=INK + (int(a2 * 0.6),), width=5)
        region_over(frame, _rgba(ov), 60, 120)
        labels = sp['chain_labels']
        for (u0, u1), lab in zip(((0.0, 0.25), (0.25, 0.5), (0.5, 0.78), (0.78, 1.01)), labels):
            a_in = sm((u - u0) / 0.045)
            a_out = 1.0 - sm((u - (u1 - 0.045)) / 0.045) if u1 <= 1.0 else 1.0
            a = min(a_in, a_out)
            if a > 0.003:
                region_over(frame, lab * a, 640 - lab.shape[1] // 2, 892 - lab.shape[0] // 2)

    elif shot == 'shock':
        frame = sp['base_plate'].astype('f4')
        px, py = 700, 540
        # expanding gas core
        core = 120 + 260 * sm(u * 1.2)
        ov = Image.new('RGBA', (1400, 900), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.ellipse([px - core - 20, py - core - 20, px + core + 20, py + core + 20],
                  fill=(222, 210, 184, 210), outline=INK + (160,), width=4)
        # shock ring + trailing ring
        r1 = core + 90 + 260 * sm(u)
        r2 = r1 * 0.72
        d.arc([px - r1 - 20, py - r1 - 20, px + r1 + 20, py + r1 + 20], 0, 360, fill=RED + (235,), width=12)
        d.arc([px - r2 - 20, py - r2 - 20, px + r2 + 20, py + r2 + 20], 0, 360, fill=INK + (120,), width=6)
        # speed ticks radiating
        for k in range(12):
            a2 = k * math.pi / 6 + u * 0.6
            x0 = px + (r1 + 40) * math.cos(a2)
            y0 = py + (r1 + 40) * math.sin(a2)
            d.line([(x0 - 20, y0 - 20), (x0 + 34 * math.cos(a2) - 20, y0 + 34 * math.sin(a2) - 20)],
                   fill=RED + (150,), width=5)
        region_over(frame, _rgba(ov), 20, 60)
        blit(frame, sp['charge'], px, py, 0.0, alpha=0.85, shadow=False)
        labels = sp['shock_labels']
        for k, (lab, cy) in enumerate(zip(labels, (300, 540, 780))):
            a = sm((u - 0.12 - k * 0.18) / 0.12)
            if a > 0.003:
                region_over(frame, lab * a, 1430 - lab.shape[1] // 2, cy - lab.shape[0] // 2)

    else:  # endcard
        frame = sp['base_end'].astype('f4')
        blit(frame, sp['sealpad'], 960, 470, 0.0)

    items = [(L, u) for L in sp['layers'] if L.get('beat') == b.get('id') and layer_alpha(L, u) > 0]
    if items:
        a_, b_, c_, d_, e_, f_ = (1 / camScale, 0, W / 2 - W / (2 * camScale) - camX / 100 * W, 0,
                                  1 / camScale, H / 2 - H / (2 * camScale))
        for L, u in items:
            lay = render_type_layer(L, (W, H), u)
            x, y, w, h = [int(v) for v in L['box']]
            x0, y0 = max(0, x), max(0, y)
            x1, y1 = min(W, x + w), min(H, y + h)
            if x1 <= x0 or y1 <= y0:
                continue
            sub = lay[y0:y1, x0:x1]
            if sub[..., 3].max() <= 0:
                continue
            img = Image.fromarray(np.clip(sub, 0, 255).astype('u1'))
            img = img.transform((x1 - x0, y1 - y0), Image.AFFINE,
                                (a_, b_, a_ * x0 + b_ * y0 + c_ - x0,
                                 d_, e_, d_ * x0 + e_ * y0 + f_ - y0),
                                Image.BICUBIC)
            region_over(frame, np.asarray(img, 'f4'), x0, y0)
            del lay, sub, img

    frame *= sp['vig']
    frame += sp['noise'][i % sp['noise'].shape[0]]
    np.clip(frame, 0, 255, out=frame)
    return frame


def run(spec_path, out_dir):
    spec = json.load(open(spec_path))
    os.makedirs(out_dir, exist_ok=True)
    rng = np.random.default_rng(SEED)
    xs = np.arange(W, dtype='f4') / (W / 2) - 1.0
    ys = np.arange(H, dtype='f4') / (H / 2) - 1.0
    rad = np.sqrt(xs[None, :] ** 2 + ys[:, None] ** 2).astype('f4')
    vig = np.clip(1.0 - 0.32 * np.clip(rad - 0.55, 0, 1) ** 1.6, 0, 1)[..., None].astype('f4')
    del rad
    noise = np.empty((4, H, W, 1), 'f4')
    for k in range(4):
        noise[k, ..., 0] = rng.standard_normal((H, W), 'f4') * np.float32(2.1)

    sp = {
        'charge': pad_pivot(charge_sprite(), (194, 194)),
        'spark': pad_pivot(spark_sprite(), (75, 75)),
        'sealpad': pad_pivot(seal_sprite(), (180, 180)),
        'base_plate': paper_plate().astype('u1'),
        'base_end': endcard_base().astype('u1'),
        'chain_labels': [label_raster(t) for t in (
            '1 · A HOT SPOT STARTS THE BURN', '2 · THE BURN FRONT RUNS SUBSONIC',
            '3 · THE FRONT COMPRESSES WHAT IS AHEAD', '4 · SHOCK AND CHEMISTRY LOCK TOGETHER')],
        'shock_labels': [label_raster(t, size=32, width=760) for t in (
            '5-9 KM/S - 15x SOUND', 'PRESSURE FIRST, FRAGMENTS SECOND', 'OVER IN MICROSECONDS')],
        'layers': spec.get('layers', []),
        'vig': vig,
        'noise': noise,
    }
    gc.collect()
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
        gc.collect()
    print(f'done {fi} frames {time.time()-t0:.0f}s')


if __name__ == '__main__':
    run(*sys.argv[1:3])
