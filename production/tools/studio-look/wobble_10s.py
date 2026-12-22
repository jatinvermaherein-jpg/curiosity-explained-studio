#!/usr/bin/env python3
"""wobble_10s.py — 10-second hero piece: "IT WON'T FALL" (Euler's disk).
Best-effort quality: real in-between physics (Moffatt 2000 precession singularity),
2x-supersampled procedural ink art, block-kinetic type, red-only acting element,
seam law enforced at load. CLI: wobble_10s.py <spec> <out-dir> [--frames a-b] -> f%04d.png."""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'engine'))
import drafting_score as DS  # noqa: E402
import kinetics as K  # noqa: E402

FONTS = '/home/user/.local/share/fonts'
RED = (196, 43, 28)
INK = (30, 26, 22)
PAPER = (240, 231, 208)
BRASS = (198, 148, 62)
BRASS_D = (146, 102, 40)
BRASS_L = (236, 200, 130)


def font(name, px):
    f = {'lilita': 'LilitaOne-Regular.ttf', 'manrope': 'Manrope.ttf'}[name]
    return ImageFont.truetype(os.path.join(FONTS, f), px)


def paper_bg(W, H, seed, lamp=(0.5, 0.34)):
    ss = 2
    w, h = W * ss, H * ss
    im = Image.new('RGB', (w, h), PAPER)
    d = ImageDraw.Draw(im)
    for x in range(0, w, 64 * ss):
        d.line([(x, 0), (x, h)], fill=(226, 214, 186), width=ss)
    for y in range(0, h, 64 * ss):
        d.line([(0, y), (w, y)], fill=(226, 214, 186), width=ss)
    rng = np.random.default_rng(seed)
    a = np.asarray(im).astype(np.float32)
    fib = rng.normal(0, 4.2, (h // 2, w // 2, 1)).astype(np.float32)
    fib = np.kron(fib, np.ones((2, 2, 1)))[:h, :w]
    a += fib
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - lamp[0] * w) / w) ** 2 + ((yy - lamp[1] * h) / h) ** 2)
    a *= (1.06 - 0.22 * np.clip(r, 0, 1.4))[..., None]
    a *= (1.0 - 0.16 * np.clip(np.sqrt(((xx - w / 2) / w) ** 2 + ((yy - h / 2) / h) ** 2) - 0.30, 0, 1) ** 1.3)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)


def hatch(img, box, pitch=13, width=3, fill=(60, 48, 34, 70), angles=(45, 135)):
    x0, y0, x1, y1 = (int(v) for v in box)
    bw, bh = x1 - x0, y1 - y0
    if bw <= 0 or bh <= 0:
        return
    lay = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    L = bw + bh
    for ang in angles:
        t = math.radians(ang)
        dx, dy = math.cos(t), math.sin(t)
        n = int(L / pitch) + 2
        for i in range(-n, n):
            ox, oy = i * pitch * dx - L * dx, i * pitch * dy - L * dy
            dl.line([(ox, oy), (ox + 2 * L * dx, oy + 2 * L * dy)], fill=fill, width=width)
    img.paste(lay, (x0, y0), lay)


def draw_coin(img, cx, cy, R, phi, flat, alpha=255, blur_taps=None):
    """Euler-disk coin: rotated-foreshortened ellipse + engraved face. flat 0..1 (1 = lying)."""
    ss = 2
    pad = int(R * 2.6)
    size = pad * 2
    lay = Image.new('RGBA', (size * ss, size * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    minor = R * (0.30 + 0.62 * flat)
    # thickness band (lower rim)
    for k in range(7):
        off = k * 2.2
        d.ellipse([(pad - R) * ss, (pad - minor - off) * ss, (pad + R) * ss, (pad + minor - off) * ss],
                  outline=BRASS_D + (alpha,), width=2 * ss)
    d.ellipse([(pad - R) * ss, (pad - minor) * ss, (pad + R) * ss, (pad + minor) * ss],
              fill=BRASS + (alpha,), outline=INK + (alpha,), width=int(3.6 * ss))
    # engraved face art (foreshortens with the ellipse)
    for rr, wd in ((0.78, 3), (0.52, 2)):
        d.ellipse([(pad - R * rr) * ss, (pad - minor * rr) * ss, (pad + R * rr) * ss, (pad + minor * rr) * ss],
                  outline=BRASS_D + (alpha,), width=wd * ss)
    for i in range(24):
        t = i * 2 * math.pi / 24
        x0 = pad + R * 0.64 * math.cos(t)
        y0 = pad + minor * 0.64 * math.sin(t)
        x1 = pad + R * 0.75 * math.cos(t)
        y1 = pad + minor * 0.75 * math.sin(t)
        d.line([(x0 * ss, y0 * ss), (x1 * ss, y1 * ss)], fill=BRASS_D + (alpha,), width=2 * ss)
    star = []
    for i in range(16):
        ang = i * math.pi / 8 - math.pi / 2
        rad = (R * 0.34) if i % 2 == 0 else (R * 0.155)
        star.append(((pad + rad * math.cos(ang)) * ss, (pad + minor * 0.34 * math.sin(ang)) * ss))
    d.polygon(star, fill=BRASS_L + (alpha,), outline=BRASS_D + (alpha,))
    # shading: darker lower-right rim + bright upper-left glint arc
    d.arc([(pad - R * 0.96) * ss, (pad - minor * 0.96) * ss, (pad + R * 0.96) * ss, (pad + minor * 0.96) * ss],
          15, 170, fill=(120, 82, 34, min(alpha, 150)), width=int(5.5 * ss))
    d.arc([(pad - R * 0.88) * ss, (pad - minor * 0.88) * ss, (pad + R * 0.88) * ss, (pad + minor * 0.88) * ss],
          195, 330, fill=(250, 224, 168, min(alpha, 210)), width=int(4 * ss))
    # milled edge ticks along the rim
    for i in range(26):
        t = i * 2 * math.pi / 26
        x = pad + R * math.cos(t) * 0.985
        y = pad + minor * math.sin(t) * 0.985
        d.line([((x - 2) * ss, y * ss), ((x + 2) * ss, y * ss)], fill=BRASS_D + (alpha,), width=ss)
    lay = lay.resize((size, size), Image.LANCZOS)
    lay = lay.rotate(math.degrees(phi) % 360, resample=Image.BICUBIC, center=(pad, pad))
    img.paste(lay, (int(cx - pad), int(cy - pad)), lay)
    return img


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    spec = json.load(open(args[0]))
    if spec.get('archetype') != 'field_journal_cinema':
        raise ValueError('spec-promise: archetype')
    W, H, FPS = spec['format']['w'], spec['format']['h'], spec['format']['fps']
    seed = spec['seed']
    beats = [{'intent': s['id'], 'dur_s': s['dur_s'], 'camera': s['camera']} for s in spec['scenes']]
    DS.validate_score({'beats': beats})
    v = DS.seam_audit(beats)
    if v:
        raise ValueError('SEAM VIOLATIONS: %s' % v)
    offs, t0 = [], 0.0
    for s in spec['scenes']:
        n = int(round(s['dur_s'] * FPS))
        offs.append((t0, n))
        t0 += n
    total = int(t0)
    print('spec-promise: wobble-10s-v1 total=%df' % total)

    bgs = {}
    f_title = font('lilita', 100)
    f_sub = font('manrope', 46)
    f_end = font('lilita', 92)

    def chips(scene_id, title, sub):
        img = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        tw = d.textlength(title, font=font('lilita', 200))
        f2 = font('lilita', 200)
        while d.textlength(title, font=f2) > W * 2 - 360:
            f2 = font('lilita', f2.size - 8)
        x = (W * 2 - d.textlength(title, font=f2)) / 2
        y = H * 2 * 0.70
        for dx, dy in ((0, 8), (0, -8), (8, 0), (-8, 0)):
            d.text((x + dx, y + dy), title, font=f2, fill=(246, 238, 222, 235))
        d.text((x, y), title, font=f2, fill=(34, 28, 22, 255))
        fs = font('manrope', 92)
        sw = d.textlength(sub, font=fs)
        d.text(((W * 2 - sw) / 2, y + 260), sub, font=fs, fill=(52, 42, 32, 255))
        d.line([(W * 2 * 0.30, y + 236), (W * 2 * 0.70, y + 236)], fill=(52, 42, 32, 220), width=6)
        return img.resize((W, H), Image.LANCZOS)

    def grade(im):
        w, h = im.size
        yy, xx = np.mgrid[0:h, 0:w]
        rad = np.sqrt(((xx - w / 2) / w) ** 2 + ((yy - h / 2) / h) ** 2)
        a = np.asarray(im).astype(np.float32) * (1.0 - 0.26 * np.clip(rad - 0.40, 0, 1) ** 1.4)[..., None]
        rng = np.random.default_rng(seed)
        tile = np.kron(rng.uniform(0.988, 1.012, (h // 2, w // 2)).astype(np.float32), np.ones((2, 2)))[:h, :w]
        return Image.fromarray(np.clip(a * tile[..., None], 0, 255).astype(np.uint8))

    def frame(idx):
        for si, (st, n) in enumerate(offs):
            if idx < st + n:
                scene, u = spec['scenes'][si], (idx - st) / max(1, n - 1)
                break
        if scene['id'] not in bgs:
            bgs[scene['id']] = paper_bg(W, H, seed)
        cam = scene['camera']
        still = cam['move'] in ('still', 'static')
        entry = 0.0 if still else float(cam.get('from', 1.0))
        exit_ = 0.0 if still else float(cam.get('exit_speed_pct_s', 1.0))
        mid = float(cam.get('mid', (entry + exit_) / 2))
        a_ = 4 * (entry - mid) + 2 * (exit_ - entry)
        b_ = (exit_ - entry) - a_
        xof = a_ * u ** 3 / 3 + b_ * u ** 2 / 2 + entry * u
        zoom = 1.0 + 0.055 * u
        base = bgs[scene['id']].resize((int(W * zoom), int(H * zoom)), Image.BILINEAR)
        ox = (base.size[0] - W) // 2 + int(xof * W / 100 * 0.12)
        oy = (base.size[1] - H) // 2
        im = base.crop((ox, oy, ox + W, oy + H)).convert('RGB')
        d = ImageDraw.Draw(im, 'RGBA')

        if scene['beat'] == 'drawer':
            p = min(1.0, u * 1.35)
            pe = K.ease_out_back(p, 1.1)
            dw, dh = W * 0.72, H * 0.30
            dx, dy = W * 0.14, H * 0.52 + pe * H * 0.16
            d.rounded_rectangle([dx, dy, dx + dw, dy + dh], radius=26, fill=(172, 128, 74, 255),
                                outline=INK + (255,), width=6)
            hatch(im, (dx + 12, dy + 12, dx + dw - 12, dy + dh - 12), pitch=22, width=4)
            d.rounded_rectangle([dx + dw * 0.38, dy + dh * 0.36, dx + dw * 0.62, dy + dh * 0.62],
                                radius=14, fill=(120, 86, 48, 255), outline=INK + (255,), width=5)
            d.ellipse([dx + dw / 2 - 26, dy + dh / 2 - 26, dx + dw / 2 + 26, dy + dh / 2 + 26],
                      fill=BRASS_L + (255,), outline=INK + (255,), width=5)
            d.rounded_rectangle([W * 0.30, H * 0.30, W * 0.70, H * 0.53], radius=18,
                                fill=(34, 30, 28, 255), outline=(120, 92, 58, 255), width=6)
            cx, cy = W * 0.5, H * 0.42
            draw_coin(im, cx, cy, 150, phi=1.35, flat=0.12)
            g = u * 2 * math.pi * 0.9
            d.arc([cx - 190, cy - 130, cx + 190, cy + 130], 200 + math.degrees(g) % 120,
                  340 + math.degrees(g) % 120, fill=RED + (255,), width=9)
        elif scene['beat'] == 'wobble':
            t = u * 6.0
            if t < 1.2:
                theta = 0.42
                phi = 2 * math.pi * (3.2 * t)
                flat = 0.10
            else:
                w_ = (t - 1.2) / 4.8
                theta = 0.42 * (1 - w_) ** 1.35 + 0.02
                phi = 2 * math.pi * (3.2 * 1.2 + 2.1 * w_ + 7.4 * w_ ** 2.35)
                flat = 1.0 - theta / 0.46
            cx, cy = W * 0.5, H * 0.415
            rad = 295 * (1.0 - 0.10 * flat)
            tilt = (math.cos(phi), math.sin(phi))
            shadow = Image.new('RGBA', im.size, (0, 0, 0, 0))
            sd = ImageDraw.Draw(shadow)
            sx = cx + tilt[0] * rad * 0.34 * (1 - flat * 0.7)
            sy = cy + rad * (0.30 + 0.30 * flat) + tilt[1] * rad * 0.14
            sd.ellipse([sx - rad * 1.02, sy - rad * 0.16, sx + rad * 1.02, sy + rad * 0.16],
                       fill=(28, 22, 18, 96))
            shadow = shadow.filter(ImageFilter.GaussianBlur(14))
            im.paste(shadow, (0, 0), shadow)
            trail = []
            for k in range(26):
                pk = phi - k * 0.15
                r2 = rad * (1.22 + 0.30 * (1 - flat))
                trail.append((cx + r2 * math.cos(pk) * 0.52, cy + r2 * math.sin(pk) * 0.22 + rad * 0.52))
            if t >= 1.05:
                d.line(trail, fill=RED + (215,), width=10, joint='curve')
            d.line([trail[-1], (cx + rad * 0.62 * math.cos(phi), cy + rad * 0.26 * math.sin(phi) + rad * 0.52)],
                   fill=RED + (130,), width=5)
            om = 2 * math.pi * (3.2 if t < 1.2 else 2.1 + 3 * 7.4 * ((t - 1.2) / 4.8) ** 1.35) / FPS
            for k in (3, 2, 1):
                draw_coin(im, cx, cy, rad, phi - om * k * 0.8, flat, alpha=int(40 / k))
            draw_coin(im, cx, cy, rad, phi, flat)
            rate = 1.0 if t < 1.2 else 1.0 + 2.4 * ((t - 1.2) / 4.8) ** 1.6
            for i in range(2):
                ph = (t * rate * 1.6 + i * math.pi) % (2 * math.pi)
                if math.sin(ph) > -0.4:
                    rr = rad * (1.28 + 0.10 * i + 0.06 * math.sin(ph * 2))
                    bb = [cx - rr, cy - rr * 0.52, cx + rr, cy + rr * 0.52]
                    d.arc(bb, 195, 345, fill=(30, 26, 22, 150), width=7 - i * 2)
            if scene.get('title'):
                chip = chips(scene['id'], scene['title'], scene['sub'])
                pop = K.ease_out_back(min(1.0, max(0.0, (t - 0.35) / 0.28)), 1.8)
                s = 0.86 + 0.14 * pop
                cw, ch = int(W * s), int(H * s)
                cp = chip.resize((cw, ch), Image.BILINEAR)
                im.paste(cp, ((W - cw) // 2, (H - ch) // 2), cp)
        else:
            cx, cy = W * 0.5, H * 0.44
            if u < 0.12:
                sq = K.impact_squash((0.12 - u) * 6.0 * 0.35, 0.20, 0.26, 0.02)
                draw_coin(im, cx, cy + 14, 240 * sq[0], phi=0.35, flat=1.0)
                rr = 240 + (0.12 - u) * 2600
                d.ellipse([cx - rr, cy - rr * 0.34, cx + rr, cy + rr * 0.34],
                         outline=RED + (int(220 * (1 - u / 0.12)),), width=10)
            else:
                draw_coin(im, cx, cy + 14, 240, phi=0.35, flat=1.0)
                if u > 0.38:
                    sp = min(1.0, (u - 0.38) / 0.16)
                    sc = 1.35 - 0.35 * K.ease_out_back(sp, 1.2)
                    R = 340 * sc
                    y0 = H * 0.60
                    d.ellipse([cx - R, y0 - R * 0.52, cx + R, y0 + R * 0.52],
                              outline=RED + (255,), width=13)
                    d.ellipse([cx - R * 0.87, y0 - R * 0.45, cx + R * 0.87, y0 + R * 0.45],
                              outline=RED + (150,), width=6)
                    f2 = font('lilita', 78)
                    d.text((cx - d.textlength('THE CABINET', font=f2) / 2, y0 - 76),
                           'THE CABINET', font=f2, fill=(34, 28, 22, 255),
                           stroke_width=7, stroke_fill=(246, 238, 222, 235))
                    fs = font('manrope', 40)
                    d.text((cx - d.textlength('curiosity, explained', font=fs) / 2, y0 + 16),
                           'curiosity, explained', font=fs, fill=(52, 42, 32, 255))
        return grade(im)

    f0, f1 = 0, total
    if '--frames' in sys.argv:
        v_ = sys.argv[sys.argv.index('--frames') + 1]
        f0, f1 = (int(x) for x in v_.split('-'))
        f1 += 1
    out = args[1]
    os.makedirs(out, exist_ok=True)
    for i in range(f0, f1):
        frame(i).save(os.path.join(out, 'f%04d.png' % i))
    print('done %d frames (%d..%d)' % (f1 - f0, f0, f1 - 1))


if __name__ == '__main__':
    main()
