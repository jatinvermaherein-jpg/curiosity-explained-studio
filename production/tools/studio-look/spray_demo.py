#!/usr/bin/env python3
"""spray_demo.py — BATTERY 6: "A spray bottle is a tiny pump." — atomisation mechanism.
2D/2.5D engraving look (ADR-0018), kernel scope: pure 2D placement + projection camera.

Mechanism: the trigger IS a positive-displacement pump (stage 1) -> pressure becomes
speed at the narrow nozzle (stage 2) -> the fast jet pinches into droplets,
Rayleigh-Plateau break-up (stage 3) -> releasing the trigger refills the chamber
through the check valves (stage 4). Consequence: the mist is millions of tiny
spheres — huge total surface, fast evaporation (that is why it feels cool).
Memory-safe region compositing; deterministic (seed 1977 — first trigger sprayer era).

Usage: python3 spray_demo.py <spec.json> <out-dir>   (f%04d.png per frame)
"""
import gc, json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from d4_slice import paper_plate, over
from type_layers import render_type_layer, tag as tag_raster, layer_alpha
from ww1_demo import hatch_fill
from mri_demo import (sm, vpos, region_over, shadow_of, blit, pad_pivot, label_raster,
                      _rgba, bed_bar)

SEED = 1977
W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
RED = (173, 64, 50)


def bottle_sprite(w=360, h=560):
    """Cutaway trigger-spray bottle: hatched shell + inner chamber + siphon + trigger head."""
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle([30, 180, w - 30, h - 20], 40, fill=(255, 255, 255, 255))   # body
    d.rectangle([120, 120, w - 120, 190], fill=(255, 255, 255, 255))                # neck
    d.rounded_rectangle([70, 40, w - 60, 130], 22, fill=(255, 255, 255, 255))       # head
    d.polygon([(w - 60, 55), (w - 12, 48), (w - 12, 118), (w - 60, 112)], fill=(255, 255, 255, 255))  # spout
    d.polygon([(70, 130), (120, 130), (95, 235), (62, 235)], fill=(255, 255, 255, 255))  # trigger
    base = Image.new('RGBA', (w, h), PAPER + (255,))
    hatch = hatch_fill(mask)
    layer = Image.alpha_composite(
        base, Image.composite(hatch, Image.new('RGBA', (w, h), (0, 0, 0, 0)), mask.split()[3]))
    dr = ImageDraw.Draw(layer)
    dr.rounded_rectangle([30, 180, w - 30, h - 20], 40, outline=INK + (255,), width=6)
    dr.rectangle([120, 120, w - 120, 190], outline=INK + (255,), width=5)
    dr.rounded_rectangle([70, 40, w - 60, 130], 22, outline=INK + (255,), width=6)
    dr.polygon([(w - 60, 55), (w - 12, 48), (w - 12, 118), (w - 60, 112)], outline=INK + (255,), width=5)
    dr.polygon([(70, 130), (120, 130), (95, 235), (62, 235)], outline=INK + (255,), width=5)
    # cutaway interior: liquid fill line + siphon tube + piston
    dr.line([(60, 330), (w - 60, 330)], fill=INK + (120,), width=4)                 # fill line
    dr.rectangle([166, 200, 194, h - 60], outline=INK + (200,), width=4)            # siphon tube
    dr.rectangle([130, 96, w - 120, 112], outline=INK + (230,), width=4)            # piston
    dr.ellipse([176, 96, 188, 112], fill=RED + (200,))                              # piston seal
    a = np.asarray(layer, 'f4')
    mk = np.asarray(mask, 'f4')[..., 3:4] / 255.0
    out = np.zeros((h, w, 4), 'f4')
    out[..., :3] = a[..., :3] * mk
    out[..., 3:4] = mk * 255
    return out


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
        blit(frame, sp['bottle'], 720, 520, 0.0, shadow=True)
        ov = Image.new('RGBA', (560, 320), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for k in range(6):
            t = sm((u - 0.35 - k * 0.05) / 0.2)
            if t > 0:
                x0 = 1050 + int(300 * t)
                y0 = 300 + k * 34 + int(20 * math.sin(k * 1.7))
                r = 6 + int(7 * t)
                d.ellipse([x0 - r - 340, y0 - r + 180, x0 + r - 340, y0 + r + 180], fill=INK + (150,))
        region_over(frame, _rgba(ov), 340, 0)

    elif shot == 'chain':
        frame = sp['base_plate'].astype('f4')
        bx, by = 660, 520
        blit(frame, sp['bottle'], bx, by, 0.0, shadow=True)
        s2 = 0.25 <= u < 0.5
        s3 = 0.5 <= u < 0.78
        s4 = u >= 0.78
        ov = Image.new('RGBA', (1300, 800), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        ox, oy = bx - 660, by - 520   # sprite origin offset into region space... region starts (60,120)
        # stage 1: trigger pump — piston arrow back and forth
        if u < 0.5:
            stroke = math.sin(u * 4 * math.pi) * 14
            d.line([(430 + stroke, 320), (500 + stroke, 320)], fill=INK + (230,), width=10)
            d.polygon([(516 + stroke, 320), (486 + stroke, 304), (486 + stroke, 336)], fill=INK + (230,))
        # stage 2: liquid jet from the spout (red), speeding up
        if s2 or s3:
            jet = 260 + 180 * sm(((u - 0.25) % 0.25) / 0.25)
            d.line([(600, 250), (600 + jet, 250)], fill=RED + (235,), width=10)
            d.polygon([(616 + jet, 250), (586 + jet, 236), (586 + jet, 264)], fill=RED + (235,))
        # stage 3: break-up — stream pinches into droplets
        if s3:
            for k in range(10):
                t = sm((u - 0.5) / 0.28)
                x0 = 880 + k * 36 + int(240 * t)
                y0 = 250 + int((k % 3 - 1) * 26 * t)
                r = 5 + int(5 * (1 - abs(k - 5) / 6))
                d.ellipse([x0 - r, y0 - r, x0 + r, y0 + r], fill=RED + (210,))
        # stage 4: refill — suction arrows up the siphon tube
        if s4:
            for k in range(4):
                y0 = 640 - k * 90 - int(40 * ((u * 4) % 1))
                d.line([(480, y0), (480, y0 - 46)], fill=INK + (220,), width=8)
                d.polygon([(480, y0 - 62), (464, y0 - 32), (496, y0 - 32)], fill=INK + (220,))
        region_over(frame, _rgba(ov), 60, 120)
        labels = sp['chain_labels']
        for (u0, u1), lab in zip(((0.0, 0.25), (0.25, 0.5), (0.5, 0.78), (0.78, 1.01)), labels):
            a_in = sm((u - u0) / 0.045)
            a_out = 1.0 - sm((u - (u1 - 0.045)) / 0.045) if u1 <= 1.0 else 1.0
            a = min(a_in, a_out)
            if a > 0.003:
                region_over(frame, lab * a, 640 - lab.shape[1] // 2, 892 - lab.shape[0] // 2)

    elif shot == 'mist':
        frame = sp['base_plate'].astype('f4')
        blit(frame, sp['bottle'], 380, 560, 0.0, shadow=True)
        ov = Image.new('RGBA', (1350, 800), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        rng = np.random.default_rng(SEED + i)
        for k in range(90):
            t = (k * 0.37 + u * 1.15) % 1.0
            x0 = 260 + int(1050 * t)
            y0 = 210 + int((k % 7 - 3) * 34 * (0.3 + t)) + int(18 * math.sin(k * 2.3 + u * 9))
            r = max(2, 9 - int(7 * t))
            a2 = int(220 * (1 - t * 0.75))
            d.ellipse([x0 - r, y0 - r, x0 + r, y0 + r], fill=(INK if k % 3 else RED) + (a2,))
        region_over(frame, _rgba(ov), 420, 140)
        labels = sp['mist_labels']
        for k, (lab, cy) in enumerate(zip(labels, (300, 540, 780))):
            a = sm((u - 0.10 - k * 0.16) / 0.12)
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
        'bottle': pad_pivot(bottle_sprite(), (180, 280)),
        'sealpad': pad_pivot(seal_sprite(), (180, 180)),
        'base_plate': paper_plate().astype('u1'),
        'base_end': endcard_base().astype('u1'),
        'chain_labels': [label_raster(t) for t in (
            '1 · THE TRIGGER IS A PUMP', '2 · PRESSURE BECOMES SPEED',
            '3 · THE JET BREAKS INTO DROPLETS', '4 · VALVES RELOAD THE CHAMBER')],
        'mist_labels': [label_raster(t, size=32, width=760) for t in (
            'MILLIONS OF DROPLETS', 'TINY SPHERES, HUGE SURFACE',
            'EVAPORATION IS WHY IT FEELS COOL')],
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
