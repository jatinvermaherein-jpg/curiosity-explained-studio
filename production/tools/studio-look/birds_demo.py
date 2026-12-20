#!/usr/bin/env python3
"""birds_demo.py — BATTERY 5: "A bird leans on the air." — how birds fly.
2D/2.5D engraving look (ADR-0018), kernel scope: pure 2D placement + projection camera.

Mechanism: the wing sweeps air DOWN AND BACK (stage 1) -> Newton's 3rd answers with
lift + thrust on the wing (stage 2) -> angle of attack steers the force — too steep
means stall (stage 3) -> the flapping stroke integrates into climb and speed (stage 4).
Consequence: soaring harvests moving air (thermals, ridge lift) — drag is the price.
Memory-safe region compositing (host ~2 GB; /tmp = RAM tmpfs — never frame PNGs there).
Deterministic (seed 1933 — first modern wind-tunnel-lift understanding era).

Usage: python3 birds_demo.py <spec.json> <out-dir>   (f%04d.png per frame)
"""
import gc, json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from d4_slice import paper_plate, over
from type_layers import render_type_layer, tag as tag_raster, layer_alpha
from ww1_demo import hatch_fill
from mri_demo import (sm, vpos, region_over, shadow_of, blit, pad_pivot, label_raster,
                      _rgba, bed_bar)

SEED = 1933
W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
RED = (173, 64, 50)


def hatch_shape(mask):
    base = Image.new('RGBA', mask.size, PAPER + (255,))
    hatch = hatch_fill(mask)
    layer = Image.alpha_composite(
        base, Image.composite(hatch, Image.new('RGBA', mask.size, (0, 0, 0, 0)), mask.split()[3]))
    a = np.asarray(layer, 'f4')
    mk = np.asarray(mask, 'f4')[..., 3:4] / 255.0
    out = np.zeros((mask.size[1], mask.size[0], 4), 'f4')
    out[..., :3] = a[..., :3] * mk
    out[..., 3:4] = mk * 255
    return out


def body_sprite(w=220, h=96):
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(mask)
    d.ellipse([6, 14, w - 40, h - 8], fill=(255, 255, 255, 255))       # body
    d.polygon([(w - 44, h // 2 - 6), (w - 4, h // 2 - 16), (w - 4, h // 2 + 8)], fill=(255, 255, 255, 255))  # tail
    d.ellipse([10, 2, 62, 46], fill=(255, 255, 255, 255))              # head
    out = hatch_shape(mask)
    img = Image.fromarray(np.clip(out, 0, 255).astype('u1'), 'RGBA')
    d2 = ImageDraw.Draw(img)
    d2.ellipse([6, 14, w - 40, h - 8], outline=INK + (255,), width=5)
    d2.ellipse([10, 2, 62, 46], outline=INK + (255,), width=5)
    d2.polygon([(w - 44, h // 2 - 6), (w - 4, h // 2 - 16), (w - 4, h // 2 + 8)], outline=INK + (255,), width=4)
    d2.line([(24, 22), (38, 22)], fill=INK + (255,), width=5)          # eye line (stylised)
    d2.polygon([(10, 26), (0, 30), (10, 34)], fill=INK + (255,))       # beak
    a = np.asarray(img, 'f4')
    mk = (a[..., 3:4] / 255.0)
    o = np.zeros_like(a)
    o[..., :3] = a[..., :3] * mk
    o[..., 3] = a[..., 3]
    return o


def wing_sprite(w=250, h=90):
    """Wing (airfoil-ish leaf). Pivot = shoulder (40, 20). Angle 0 = extended."""
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(mask)
    d.polygon([(36, 16), (w - 8, 30), (w - 46, h - 6), (60, h - 22), (30, 40)], fill=(255, 255, 255, 255))
    out = hatch_shape(mask)
    img = Image.fromarray(np.clip(out, 0, 255).astype('u1'), 'RGBA')
    d2 = ImageDraw.Draw(img)
    d2.polygon([(36, 16), (w - 8, 30), (w - 46, h - 6), (60, h - 22), (30, 40)], outline=INK + (255,), width=5)
    for k in range(4):
        x0 = 62 + k * 42
        d2.line([(x0, 30 + k * 3), (x0 + 26, h - 16 + k * 2)], fill=INK + (110,), width=3)  # feather splits
    a = np.asarray(img, 'f4')
    mk = (a[..., 3:4] / 255.0)
    o = np.zeros_like(a)
    o[..., :3] = a[..., :3] * mk
    o[..., 3] = a[..., 3]
    return o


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


def place_wing(frame, pad, ax, ay, ang, alpha=1.0):
    blit(frame, pad, ax, ay, ang, alpha=alpha, shadow=False)


def scene_frame(i, n, b, sp):
    shot = b['shot']
    u = i / max(1, n - 1)
    cam = b.get('camera', {})
    cfrom, cto = cam.get('from', [1.05, 0]), cam.get('to', [1.05, 0])
    camScale = vpos(u, [(0, cfrom[0]), (1, cto[0])])
    camX = vpos(u, [(0, cfrom[1]), (1, cto[1])])

    flap_phase = u * 3.0 * math.pi * 2

    if shot == 'reveal':
        frame = sp['base_plate'].astype('f4')
        bx, by = 620, 470
        flap = 16 * math.sin(u * 6 * math.pi)
        place_wing(frame, sp['wingpad'], bx + 30, by - 30, -18 - flap)
        blit(frame, sp['bodypad'], bx, by, -6.0, shadow=True)
        place_wing(frame, sp['wingpad'], bx + 30, by - 16, -18 - flap, alpha=0.55)
        ov = Image.new('RGBA', (700, 260), (0, 0, 0, 0))
        ImageDraw.Draw(ov).line([(0, 250), (699, 250)], fill=INK + (220,), width=7)   # branch
        region_over(frame, _rgba(ov), 330, 620)

    elif shot == 'chain':
        frame = sp['base_plate'].astype('f4')
        px, py = 640, 430
        s2 = 0.25 <= u < 0.5
        s3 = 0.5 <= u < 0.78
        s4 = u >= 0.78
        flap = 30 * math.sin(flap_phase)
        place_wing(frame, sp['wingpad'], px + 30, py - 34, -22 - flap)
        blit(frame, sp['bodypad'], px, py, -8.0 if not s4 else -14.0, shadow=True)
        place_wing(frame, sp['wingpad'], px + 30, py - 18, -22 - flap, alpha=0.55)
        ov = Image.new('RGBA', (1300, 700), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        # stage 1: air deflected down/back (curved arrows under the wing)
        if u < 0.5:
            t = 0.5 + 0.5 * math.sin(flap_phase)
            for k in range(4):
                x0 = px - 60 + k * 90 - 40
                y0 = py + 60 - 60 + 120
                d.line([(x0 - 40, y0), (x0 - 70, y0 + 60 + int(40 * t)), (x0 - 110, y0 + 90 + int(50 * t))],
                       fill=RED + (210,), width=8)
                d.polygon([(x0 - 110, y0 + 90 + int(50 * t)), (x0 - 92, y0 + 86 + int(50 * t)),
                           (x0 - 104, y0 + 72 + int(50 * t))], fill=RED + (210,))
        # stage 2: reaction arrows (up = lift, forward = thrust)
        if s2 or s3:
            d.line([(px - 220, py + 40), (px - 220, py - 130)], fill=INK + (230,), width=9)
            d.polygon([(px - 220, py - 150), (px - 238, py - 118), (px - 202, py - 118)], fill=INK + (230,))
            d.line([(px - 100, py + 120), (px + 120, py + 120)], fill=INK + (230,), width=9)
            d.polygon([(px + 140, py + 120), (px + 108, py + 102), (px + 108, py + 138)], fill=INK + (230,))
        # stage 3: force vector + stall warning
        if s3:
            ang = -0.9 - 0.5 * sm((u - 0.5) / 0.28)
            d.line([(px - 220, py + 40), (px - 220 + 190 * math.cos(ang), py + 40 + 190 * math.sin(ang))],
                   fill=RED + (235,), width=10)
        if s4:
            # stage 4: climb path (dashed loop) + speed ticks
            pts = [(px - 120 + 520 * t, py + 160 - 330 * sm(t)) for t in np.linspace(0, 1, 40)]
            for k in range(0, 38, 2):
                d.line([pts[k], pts[k + 1]], fill=INK + (170,), width=6)
            for k in range(3):
                x0 = px + 60 + k * 120
                d.line([(x0, py + 190), (x0 + 70, py + 190)], fill=RED + (180,), width=6)
        region_over(frame, _rgba(ov), 40, 100)
        labels = sp['chain_labels']
        for (u0, u1), lab in zip(((0.0, 0.25), (0.25, 0.5), (0.5, 0.78), (0.78, 1.01)), labels):
            a_in = sm((u - u0) / 0.045)
            a_out = 1.0 - sm((u - (u1 - 0.045)) / 0.045) if u1 <= 1.0 else 1.0
            a = min(a_in, a_out)
            if a > 0.003:
                region_over(frame, lab * a, 640 - lab.shape[1] // 2, 892 - lab.shape[0] // 2)

    elif shot == 'soar':
        frame = sp['base_plate'].astype('f4')
        ov = Image.new('RGBA', (1200, 900), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        # thermal: dashed spiral
        for k in range(26):
            a0 = k * 0.42 + u * 2.2
            r = 120 + 11 * k
            x0 = 320 + r * math.cos(a0)
            y0 = 760 - 12 * k
            d.ellipse([x0 - 7, y0 - 7, x0 + 7, y0 + 7], fill=RED + (int(150 + 80 * math.sin(a0)),))
        # ridge line
        d.polygon([(0, 820), (240, 560), (520, 700), (900, 500), (1199, 640), (1199, 899), (0, 899)],
                  fill=(222, 210, 184, 255), outline=INK + (230,))
        region_over(frame, _rgba(ov), 100, 90)
        # soaring bird circling the thermal
        ang = u * 2 * math.pi
        bx = 100 + 320 + (120 + 11 * (26 * u)) * math.cos(ang) + 220
        by = 90 + 760 - 12 * (26 * u) - 240
        place_wing(frame, sp['wingpad'], bx + 30, by - 32, -30)
        blit(frame, sp['bodypad'], bx, by, -20.0, shadow=False)
        labels = sp['soar_labels']
        for k, (lab, cy) in enumerate(zip(labels, (280, 470, 660))):
            a = sm((u - 0.10 - k * 0.16) / 0.12)
            if a > 0.003:
                region_over(frame, lab * a, 1520 - lab.shape[1] // 2, cy - lab.shape[0] // 2)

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

    body = body_sprite()
    wing = wing_sprite()
    body = np.asarray(Image.fromarray(np.clip(body, 0, 255).astype('u1'), 'RGBA')
                      .resize((int(body.shape[1] * 1.35), int(body.shape[0] * 1.35)), Image.LANCZOS), 'f4')
    wing = np.asarray(Image.fromarray(np.clip(wing, 0, 255).astype('u1'), 'RGBA')
                      .resize((int(wing.shape[1] * 1.35), int(wing.shape[0] * 1.35)), Image.LANCZOS), 'f4')
    sp = {
        'bodypad': pad_pivot(body, (148, 67)),
        'wingpad': pad_pivot(wing, (54, 27)),
        'sealpad': pad_pivot(seal_sprite(), (180, 180)),
        'base_plate': paper_plate().astype('u1'),
        'base_end': endcard_base().astype('u1'),
        'chain_labels': [label_raster(t) for t in (
            '1 · THE WING PUSHES AIR DOWN AND BACK', '2 · NEWTON ANSWERS: LIFT AND THRUST',
            '3 · ANGLE OF ATTACK STEERS THE FORCE', '4 · THE STROKE ADDS UP: CLIMB AND SPEED')],
        'soar_labels': [label_raster(t, size=32, width=760) for t in (
            'THERMALS: WARM AIR RISING', 'RIDGE LIFT: WIND DEFLECTED UP',
            'DRAG IS THE PRICE OF LIFT')],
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
