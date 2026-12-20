#!/usr/bin/env python3
"""lpg_demo.py — BATTERY 7: "A liquid that wants to be a gas." — LPG vapour-cloud mechanism.
2D/2.5D engraving look (ADR-0018), kernel scope: pure 2D placement + projection camera.

Mechanism: LPG is a liquid under pressure (stage 1) -> on release it flashes to gas,
expanding hundreds of times (stage 2) -> the cloud must reach the RIGHT fuel-air mix
(stage 3, the flammable window) -> one spark and the front runs through the whole
cloud (stage 4). Confinement lets pressure pile up — that turns fire into blast.
Physics-explainer ONLY (no handling instructions). Memory-safe region compositing;
deterministic (seed 1912 — first propane patent era).

Usage: python3 lpg_demo.py <spec.json> <out-dir>   (f%04d.png per frame)
"""
import gc, json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from d4_slice import paper_plate, over
from type_layers import render_type_layer, tag as tag_raster, layer_alpha
from ww1_demo import hatch_fill
from mri_demo import (sm, vpos, region_over, shadow_of, blit, pad_pivot, label_raster,
                      _rgba, bed_bar)

SEED = 1912
W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
RED = (173, 64, 50)


def cylinder_sprite(w=330, h=560):
    """Hatched LPG cylinder, cutaway: liquid level + valve + stand ring."""
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle([30, 90, w - 30, h - 40], 90, fill=(255, 255, 255, 255))
    d.rectangle([w // 2 - 34, 30, w // 2 + 34, 96], fill=(255, 255, 255, 255))       # valve neck
    d.rounded_rectangle([w // 2 - 58, 10, w // 2 + 58, 52], 14, fill=(255, 255, 255, 255))  # valve head
    base = Image.new('RGBA', (w, h), PAPER + (255,))
    hatch = hatch_fill(mask)
    layer = Image.alpha_composite(
        base, Image.composite(hatch, Image.new('RGBA', (w, h), (0, 0, 0, 0)), mask.split()[3]))
    dr = ImageDraw.Draw(layer)
    dr.rounded_rectangle([30, 90, w - 30, h - 40], 90, outline=INK + (255,), width=6)
    dr.rectangle([w // 2 - 34, 30, w // 2 + 34, 96], outline=INK + (255,), width=5)
    dr.rounded_rectangle([w // 2 - 58, 10, w // 2 + 58, 52], 14, outline=INK + (255,), width=5)
    # cutaway: liquid fill (dark band) + boil bubbles + level line
    dr.rectangle([52, 330, w - 52, h - 62], fill=(40, 32, 24, 90))
    dr.line([(52, 330), (w - 52, 330)], fill=INK + (230,), width=5)
    for bx, by in ((110, 380), (180, 430), (240, 395), (150, 500), (220, 520)):
        dr.ellipse([bx - 12, by - 12, bx + 12, by + 12], outline=PAPER + (230,), width=4)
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
        blit(frame, sp['cyl'], 700, 520, 0.0, shadow=True)
        ov = Image.new('RGBA', (500, 420), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        t = sm(u / 0.6)
        for k in range(5):
            r = 10 + k * 9
            d.arc([360 - r, 220 - r - int(60 * t), 360 + r, 220 + r - int(60 * t)], 200, 340,
                  fill=INK + (int(180 * (1 - k * 0.15)),), width=5)
        region_over(frame, _rgba(ov), 700, 60)

    elif shot == 'chain':
        frame = sp['base_plate'].astype('f4')
        bx, by = 560, 520
        blit(frame, sp['cyl'], bx, by, 0.0, shadow=True)
        s2 = 0.25 <= u < 0.5
        s3 = 0.5 <= u < 0.78
        s4 = u >= 0.78
        ov = Image.new('RGBA', (1350, 820), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        # stage 1: boil bubbles rising in the liquid
        if u < 0.5:
            for k in range(6):
                ph = (u * 5 + k * 0.17) % 1.0
                x0 = 320 + (k * 47) % 220
                y0 = 700 - int(240 * ph)
                r = 6 + int(6 * ph)
                d.ellipse([x0 - r, y0 - r, x0 + r, y0 + r], outline=PAPER + (235,), width=4)
        # stage 2: release jet -> expanding gas
        if s2 or s3:
            t2 = sm(((u - 0.25) % 0.25) / 0.25)
            d.line([(650, 130), (650 + int(420 * t2), 130)], fill=RED + (235,), width=11)
            for k in range(4):
                r = 30 + k * 26 + int(20 * t2)
                d.arc([650 + 320 - r, 130 - r, 650 + 320 + r, 130 + r], -70, 70,
                      fill=INK + (int(150 - k * 25),), width=5)
        # stage 3: mix band — too lean | just right | too rich
        if s3:
            y0 = 260
            d.rectangle([700, y0, 850, y0 + 66], fill=(0, 0, 0, 0), outline=INK + (160,), width=4)
            d.rectangle([860, y0, 1060, y0 + 66], fill=RED + (110,), outline=RED + (230,), width=5)
            d.rectangle([1070, y0, 1220, y0 + 66], fill=(0, 0, 0, 0), outline=INK + (160,), width=4)
        # stage 4: flash front through the cloud + spark
        if s4:
            t4 = sm((u - 0.78) / 0.20)
            d.polygon([(360, 96), (392, 116), (378, 122), (404, 148), (372, 132), (356, 152), (360, 122), (340, 116)],
                      fill=RED + (255,))
            for k in range(3):
                r = 60 + int(560 * t4) + k * 40
                if r < 1250:
                    d.arc([660 - r, 220 - r, 660 + r, 220 + r], -95, 95,
                          fill=RED + (int(215 * max(0.0, 1 - t4 * 0.8) * (1 - k * 0.25)),), width=10)
        region_over(frame, _rgba(ov), 40, 100)
        labels = sp['chain_labels']
        for (u0, u1), lab in zip(((0.0, 0.25), (0.25, 0.5), (0.5, 0.78), (0.78, 1.01)), labels):
            a_in = sm((u - u0) / 0.045)
            a_out = 1.0 - sm((u - (u1 - 0.045)) / 0.045) if u1 <= 1.0 else 1.0
            a = min(a_in, a_out)
            if a > 0.003:
                region_over(frame, lab * a, 640 - lab.shape[1] // 2, 892 - lab.shape[0] // 2)

    elif shot == 'blast':
        frame = sp['base_plate'].astype('f4')
        blit(frame, sp['cyl'], 380, 560, 0.0, shadow=True)
        ov = Image.new('RGBA', (1350, 850), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        # confinement: room walls + rising pressure rings
        d.rectangle([220, 120, 1330, 820], outline=INK + (170,), width=8)
        t = sm(u)
        for k in range(4):
            r = 140 + k * 120 + int(260 * t)
            if r < 1050:
                d.arc([520 - r, 420 - r, 520 + r, 420 + r], 0, 360,
                      fill=RED + (int(190 * max(0.0, 1 - t * 0.85) * (1 - k * 0.2)),), width=12)
        # pressure arrows on walls
        for x0, y0, dx, dy in ((250, 300, 40, 0), (250, 560, 40, 0), (1290, 300, -40, 0), (1290, 560, -40, 0)):
            d.line([(x0, y0), (x0 + dx, y0 + dy)], fill=INK + (230,), width=10)
        region_over(frame, _rgba(ov), 40, 100)
        labels = sp['blast_labels']
        for k, (lab, cy) in enumerate(zip(labels, (320, 540, 760))):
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
        'cyl': pad_pivot(cylinder_sprite(), (165, 280)),
        'sealpad': pad_pivot(seal_sprite(), (180, 180)),
        'base_plate': paper_plate().astype('u1'),
        'base_end': endcard_base().astype('u1'),
        'chain_labels': [label_raster(t) for t in (
            '1 · THE LIQUID BOILS AT ROOM TEMPERATURE', '2 · RELEASED GAS EXPANDS HUNDREDS OF TIMES',
            '3 · THE CLOUD MUST HIT THE RIGHT MIX', '4 · ONE SPARK - THE FRONT RUNS THE CLOUD')],
        'blast_labels': [label_raster(t, size=32, width=760) for t in (
            'A ROOM CANNOT STEP ASIDE', 'PRESSURE PILES ON PRESSURE',
            'CONFINEMENT TURNS FIRE INTO BLAST')],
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
