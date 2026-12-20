#!/usr/bin/env python3
"""direction_boards.py — compose the VISUAL-DIRECTION proposal boards with the
studio's own engine pieces (paper plate, hatch, type, palette) — proof the
direction is buildable, not a mockup. 5 boards + 1 QC montage.

Usage: python3 direction_boards.py <out-dir>
"""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1600, 900
PAPER = (245, 234, 212)
INK = (58, 40, 24)
DEEP = (48, 43, 38)
RED = (173, 64, 50)
SAGE = (86, 108, 91)
BRASS = (184, 137, 58)
WOOD_A, WOOD_B = (112, 73, 42), (84, 54, 30)
LABEL = (241, 231, 206)
from pathlib import Path as _Path
F = str(_Path(__file__).resolve().parents[2] / 'kits/airplane-remotion-kit/public/fonts') + '/'
FONTS = {
    'title': F + 'LilitaOne-Regular.ttf',
    'sans': F + 'Manrope.ttf',
    'serif': F + 'DMSerifDisplay-Italic.ttf',
    'serif_r': F + 'DMSerifDisplay-Regular.ttf',
    'math': F + 'STIXTwoMath-Regular.ttf',
    'hand': F + 'Caveat.ttf',
}


def font(k, s):
    return ImageFont.truetype(FONTS[k], s)


def base():
    img = Image.new('RGB', (W, H), PAPER)
    # paper grain + vignette (the engine's finish, cheap version)
    rng = np.random.default_rng(7)
    a = np.asarray(img, 'f4')
    a += rng.standard_normal((H, W, 1), 'f4') * 2.6
    xs = np.arange(W, dtype='f4') / (W / 2) - 1
    ys = np.arange(H, dtype='f4') / (H / 2) - 1
    rad = np.sqrt(xs[None, :] ** 2 + ys[:, None] ** 2)
    a *= np.clip(1 - 0.30 * np.clip(rad - 0.55, 0, 1) ** 1.6, 0, 1)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype('u1'))


def hatch_panel(w, h, spacing=7, angle=(45, 135, 0)):
    """3-angle engraving hatch on paper (the engine's plate language)."""
    panel = Image.new('RGBA', (w, h), PAPER + (255,))
    d = ImageDraw.Draw(panel)
    for ang in angle:
        step = spacing if ang != 0 else spacing + 3
        diag = int(math.hypot(w, h)) + 10
        rad_ = math.radians(ang)
        dx, dy = math.cos(rad_), math.sin(rad_)
        px, py = -dy, dx  # perpendicular offset direction
        for t in range(-diag, diag, step):
            cx, cy = w / 2 + px * t, h / 2 + py * t
            d.line([(cx - dx * diag, cy - dy * diag), (cx + dx * diag, cy + dy * diag)],
                   fill=(58, 40, 24, 200), width=1)
    return panel.convert('RGB')


def chip(d, xy, text, fs=22, fg=INK, bg=(244, 236, 214, 232), pad=10):
    f = font('sans', fs)
    x, y = xy
    bb = d.textbbox((x + pad, y + pad), text, font=f)
    d.rectangle([x, y, bb[2] + pad, bb[3] + pad // 2], fill=bg[:3], outline=INK, width=2)
    d.text((x + pad, y + pad), text, font=f, fill=fg)


def board1(out):
    img = base()
    d = ImageDraw.Draw(img)
    d.text((70, 50), 'FIELD JOURNAL CINEMA', font=font('title', 64), fill=INK)
    d.text((72, 128), '01 · THE LOOK — drawn, printed, laid on a workbench', font=font('sans', 28), fill=SAGE)
    # palette
    sw = [('PAPER', PAPER), ('INK', INK), ('DEEP INK', DEEP), ('VOLTAGE RED', RED),
          ('SAGE', SAGE), ('BRASS', BRASS), ('WOOD', WOOD_A)]
    for k, (name, col) in enumerate(sw):
        x = 70 + k * 210
        d.rectangle([x, 200, x + 180, 320], fill=col, outline=INK, width=3)
        d.text((x, 330), name, font=font('sans', 20), fill=INK)
        d.text((x, 356), '#%02X%02X%02X' % col, font=font('math', 20), fill=DEEP)
    # type specimen
    d.text((70, 420), 'A BIRD LEANS ON THE AIR.', font=font('title', 58), fill=INK)
    d.text((72, 500), 'captions ride the bottom band on a paper chip', font=font('sans', 30), fill=DEEP)
    d.text((72, 550), '"the journal hand annotates in italic"', font=font('serif', 38), fill=SAGE)
    d.text((72, 620), 'A = πr²  ·  E = mc²  ·  math stays still (STIX)', font=font('math', 34), fill=INK)
    d.text((72, 690), 'field notes in the margin', font=font('hand', 40), fill=RED)
    # hatch sample + chip
    hp = hatch_panel(430, 300)
    img.paste(hp, (1080, 420))
    d.rectangle([1080, 420, 1510, 720], outline=INK, width=4)
    chip(d, (1080, 736), '3-ANGLE CROSS-HATCH · PLATE LANGUAGE')
    # seal
    d.ellipse([1330, 150, 1530, 350], fill=LABEL, outline=INK, width=5)
    d.ellipse([1352, 172, 1508, 328], outline=(140, 110, 80), width=3)
    d.text((1388, 236), 'CE', font=font('title', 44), fill=RED)
    img.save(os.path.join(out, 'board-1-look.png'))


def board2(out):
    img = base()
    d = ImageDraw.Draw(img)
    d.text((70, 50), 'CAMERA & DEPTH', font=font('title', 64), fill=INK)
    d.text((72, 128), '02 · one camera, a stack of paper — parallax is the only 3D', font=font('sans', 28), fill=SAGE)
    # exploded depth stack
    layers = [('TYPE', 1.35, (250, 240, 220)), ('MECHANISM', 1.25, RED),
              ('PROPS', 1.00, (200, 186, 158)), ('PLATE', 0.85, (170, 156, 128))]
    for k, (name, dep, col) in enumerate(layers):
        y = 210 + k * 110
        off = k * 26
        d.rectangle([120 + off, y, 700 + off, y + 88], fill=col, outline=INK, width=3)
        d.text((150 + off, y + 26), f'{name}  ·  depth {dep}', font=font('sans', 26),
               fill=INK if k != 1 else (250, 244, 230))
        d.line([(700 + off, y + 44), (758 + off, y + 44)], fill=INK, width=3)
        d.text((700 + off, y + 8), f'×{dep:.2f} shift', font=font('math', 22), fill=DEEP)
    d.text((120, 682), 'the deeper the layer, the more it moves — that IS the depth',
           font=font('serif', 32), fill=SAGE)
    # camera moves
    moves = ['push_in', 'pull_out', 'truck_left', 'truck_right', 'hold_then_push', 'drift', 'stillness']
    for k, m in enumerate(moves):
        x = 900 + (k % 4) * 170
        y = 210 + (k // 4) * 190
        d.rectangle([x, y, x + 150, y + 120], outline=INK, width=3)
        if m == 'push_in':
            d.rectangle([x + 40, y + 30, x + 110, y + 90], outline=INK, width=3)
            d.rectangle([x + 55, y + 45, x + 95, y + 75], outline=RED, width=3)
        elif m == 'pull_out':
            d.rectangle([x + 55, y + 45, x + 95, y + 75], outline=RED, width=3)
            d.rectangle([x + 40, y + 30, x + 110, y + 90], outline=INK, width=3)
        elif m in ('truck_left', 'truck_right'):
            d.rectangle([x + 55, y + 40, x + 105, y + 85], outline=INK, width=3)
            ax = (x + 30) if m == 'truck_left' else (x + 130)
            d.line([(x + 80, y + 62), (ax, y + 62)], fill=RED, width=5)
            d.polygon([(ax, y + 62), (ax + (12 if m == 'truck_left' else -12), y + 52),
                       (ax + (12 if m == 'truck_left' else -12), y + 72)], fill=RED)
        elif m == 'hold_then_push':
            d.line([(x + 30, y + 62), (x + 80, y + 62)], fill=INK, width=3)
            d.line([(x + 80, y + 62), (x + 125, y + 62)], fill=RED, width=5)
        elif m == 'drift':
            d.line([(x + 30, y + 75), (x + 120, y + 50)], fill=RED, width=5)
        else:
            d.text((x + 52, y + 38), '=', font=font('title', 52), fill=RED)
        d.text((x + 8, y + 128), m, font=font('sans', 20), fill=INK)
    # seam law strip
    d.text((900, 620), 'SEAM LAW', font=font('title', 30), fill=INK)
    bx, by = 900, 662
    d.line([(bx + 250, by), (bx + 250, by + 150)], fill=DEEP, width=3)
    d.text((bx + 218, by + 152), 'CUT', font=font('sans', 20), fill=DEEP)
    for side in (0, 1):
        pts = []
        for t in range(0, 251, 10):
            u = t / 250
            v = 60 + 50 * u  # matched velocity at the seam
            x = bx + (t if side == 0 else 250 + t)
            pts.append((x, by + 150 - v))
        d.line(pts, fill=RED, width=5)
    d.text((bx + 20, by + 6), 'exit speed', font=font('sans', 20), fill=RED)
    d.text((bx + 380, by + 6), 'entry speed', font=font('sans', 20), fill=RED)
    d.text((bx, by + 175), 'velocity-matched cuts — stillness is the only zero', font=font('serif', 26), fill=SAGE)
    img.save(os.path.join(out, 'board-2-camera.png'))


def board3(out):
    img = base()
    d = ImageDraw.Draw(img)
    d.text((70, 50), 'MECHANISM LANGUAGE', font=font('title', 64), fill=INK)
    d.text((72, 128), '03 · RED = the thing that acts · INK = structure', font=font('sans', 28), fill=SAGE)
    # 8 vocabulary cells 4×2
    cw, ch = 350, 280
    for k in range(8):
        x = 70 + (k % 4) * (cw + 20)
        y = 200 + (k // 4) * (ch + 40)
        d.rectangle([x, y, x + cw, y + ch], fill=(248, 240, 222), outline=INK, width=3)
        cx, cy = x + cw // 2, y + ch // 2
        if k == 0:  # force arrow
            d.line([(x + 60, cy), (x + cw - 70, cy)], fill=RED, width=14)
            d.polygon([(x + cw - 50, cy), (x + cw - 90, cy - 22), (x + cw - 90, cy + 22)], fill=RED)
            cap = 'FORCE / THE ACTING ELEMENT'
        elif k == 1:  # flow arrows
            for j in range(3):
                yy = cy - 50 + j * 50
                d.line([(x + 60, yy), (x + cw - 80, yy)], fill=INK, width=6)
                d.polygon([(x + cw - 60, yy), (x + cw - 88, yy - 12), (x + cw - 88, yy + 12)], fill=INK)
            cap = 'FLOW / DIRECTION'
        elif k == 2:  # pressure rings
            for r in (36, 68, 100, 132):
                d.arc([cx - r, cy - r, cx + r, cy + r], -95, 95, fill=RED, width=8)
            cap = 'PRESSURE / WAVES'
        elif k == 3:  # cylinder cutaway
            d.rounded_rectangle([cx - 55, cy - 100, cx + 55, cy + 100], 40, outline=INK, width=5)
            d.rectangle([cx - 48, cy + 10, cx + 48, cy + 92], fill=(40, 32, 24, 90))
            d.line([(cx - 48, cy + 10), (cx + 48, cy + 10)], fill=INK, width=4)
            for bx2, by2 in ((cx - 18, cy + 50), (cx + 16, cy + 70), (cx - 4, cy + 34)):
                d.ellipse([bx2 - 8, by2 - 8, bx2 + 8, by2 + 8], outline=(250, 244, 230), width=3)
            cap = 'CUTAWAY / HATCHED SECTION'
        elif k == 4:  # droplet break-up
            d.line([(x + 50, cy), (cx - 20, cy)], fill=RED, width=10)
            rng = np.random.default_rng(3)
            for j in range(22):
                px = cx - 10 + j * 11
                py = cy + int(rng.integers(-26, 26))
                r = 4 + int(rng.integers(0, 7))
                d.ellipse([px - r, py - r, px + r, py + r], fill=RED if j % 3 else INK)
            cap = 'BREAK-UP / DROPLETS'
        elif k == 5:  # wing + downwash
            d.polygon([(cx - 110, cy - 10), (cx + 110, cy - 40), (cx + 110, cy + 10), (cx - 110, cy + 20)],
                      fill=(250, 244, 230), outline=INK)
            for j in range(3):
                xx = cx - 70 + j * 70
                d.line([(xx, cy + 34), (xx, cy + 100)], fill=RED, width=6)
                d.polygon([(xx, cy + 112), (xx - 11, cy + 88), (xx + 11, cy + 88)], fill=RED)
            cap = 'DOWNWASH / REACTION'
        elif k == 6:  # hatch box + chip
            d.rectangle([cx - 120, cy - 70, cx + 120, cy + 20], fill=(232, 220, 196), outline=INK, width=4)
            chip(d, (cx - 110, cy + 40), 'LABEL CHIP', fs=20)
            cap = 'STRUCTURE + LABEL'
        else:  # route
            pts = [(x + 50, cy + 60), (x + 120, cy - 20), (x + 200, cy + 30), (x + cw - 60, cy - 50)]
            for j in range(len(pts) - 1):
                d.line([pts[j], pts[j + 1]], fill=SAGE, width=5)
            for p in pts:
                d.ellipse([p[0] - 9, p[1] - 9, p[0] + 9, p[1] + 9], fill=RED, outline=INK, width=2)
            cap = 'ROUTE / HISTORY'
        d.text((x + 14, y + ch - 34), cap, font=font('sans', 19), fill=DEEP)
    d.text((70, 830), 'every diagram passes THE 3-SECOND GLANCE: what acts, on what, with what result',
           font=font('serif', 30), fill=RED)
    img.save(os.path.join(out, 'board-3-language.png'))


def board4(out):
    img = base()
    d = ImageDraw.Draw(img)
    d.text((70, 50), 'FRAME · GRADE · FORMATS', font=font('title', 60), fill=INK)
    d.text((72, 122), '04 · one grade, two frames, phone first', font=font('sans', 28), fill=SAGE)
    # frame anatomy
    fx, fy, fw, fh = 70, 190, 700, 394
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(238, 228, 206), outline=INK, width=4)
    d.line([(fx, fy + int(fh * 0.78)), (fx + fw, fy + int(fh * 0.78))], fill=SAGE, width=3)
    d.text((fx + 16, fy + int(fh * 0.78) + 12), 'CAPTION BAND 22%', font=font('sans', 22), fill=SAGE)
    d.text((fx + 230, fy + 16), 'ART BAND 78%', font=font('sans', 22), fill=SAGE)
    d.rectangle([fx + 40, fy + 40, fx + fw - 40, fy + int(fh * 0.78) - 24], outline=(150, 130, 100), width=2)
    d.text((fx + 48, fy + 48), 'safe area', font=font('sans', 18), fill=(150, 130, 100))
    d.rectangle([fx, fy, fx + 200, fy + 64], fill=RED)
    d.text((fx + 16, fy + 16), 'HOOK · FIRST 2 s', font=font('sans', 22), fill=(250, 244, 230))
    # grade before/after
    gx = 820
    d.text((gx, 190), 'RAW', font=font('sans', 24), fill=DEEP)
    raw = hatch_panel(330, 200).copy()
    img.paste(raw, (gx, 224))
    d.rectangle([gx, 224, gx + 330, 424], outline=INK, width=3)
    d.text((gx + 380, 190), 'GRADED (ONE PASS)', font=font('sans', 24), fill=DEEP)
    g = np.asarray(hatch_panel(330, 200), 'f4')
    xs = np.arange(330, dtype='f4') / 165 - 1
    ys = np.arange(200, dtype='f4') / 100 - 1
    rad = np.sqrt(xs[None, :] ** 2 + ys[:, None] ** 2)
    g *= np.clip(1 - 0.38 * np.clip(rad - 0.5, 0, 1) ** 1.5, 0, 1)[..., None]
    g += np.random.default_rng(11).standard_normal(g.shape) * 4.0
    g[..., 0] *= 1.05  # warm curve
    g[..., 2] *= 0.96
    img.paste(Image.fromarray(np.clip(g, 0, 255).astype('u1')), (gx + 380, 224))
    d.rectangle([gx + 380, 224, gx + 710, 424], outline=INK, width=3)
    d.text((gx, 436), 'vignette + warm curve + seeded grain + halation', font=font('math', 22), fill=DEEP)
    # formats
    d.rectangle([820, 500, 1060, 850], outline=INK, width=4)
    d.text((836, 512), '9:16 SHORT', font=font('title', 30), fill=RED)
    d.text((836, 560), '43–48 s', font=font('math', 26), fill=INK)
    d.text((836, 600), 'big shapes', font=font('sans', 22), fill=DEEP)
    d.text((836, 632), 'arm\'s length', font=font('sans', 22), fill=DEEP)
    d.text((836, 664), 'hook ≤ 2 s', font=font('sans', 22), fill=DEEP)
    d.rectangle([860, 700, 1020, 820], fill=RED)
    d.text((884, 744), 'MECH', font=font('title', 30), fill=(250, 244, 230))
    d.rectangle([1120, 560, 1520, 850], outline=INK, width=4)
    d.text((1136, 572), '16:9 DEEP DIVE', font=font('title', 30), fill=INK)
    d.text((1136, 620), '6–8 min · Curiosity Loop', font=font('sans', 22), fill=DEEP)
    d.text((1136, 656), 'same look · same cabinet', font=font('serif', 26), fill=SAGE)
    d.text((1136, 700), 'Short = a re-cut,', font=font('sans', 22), fill=DEEP)
    d.text((1136, 732), 'never a re-style', font=font('sans', 22), fill=DEEP)
    img.save(os.path.join(out, 'board-4-frame.png'))


def board5(out):
    img = base()
    d = ImageDraw.Draw(img)
    d.text((70, 50), 'THE SHORT · THE CABINET', font=font('title', 60), fill=INK)
    d.text((72, 122), '05 · the 43–48 s skeleton · the drawer that opens every video', font=font('sans', 28), fill=SAGE)
    # timeline
    segs = [('HOOK', 2, RED), ('QUESTION', 6, BRASS), ('MECHANISM ×3', 22, INK), ('PAYOFF', 12, SAGE), ('SEAL', 5, DEEP)]
    x0, y0, tw = 70, 210, 1460
    total = sum(s[1] for s in segs)
    x = x0
    for name, dur, col in segs:
        w = int(tw * dur / total)
        d.rectangle([x, y0, x + w, y0 + 110], fill=col)
        fs = 28 if w > 130 else 20
        d.text((x + 10, y0 + (38 if w > 130 else 44)), name, font=font('title', fs), fill=(250, 244, 230))
        d.text((x + 14, y0 + 118), f'{dur}s', font=font('math', 22), fill=DEEP)
        x += w
    d.text((70, 356), '0s', font=font('math', 20), fill=DEEP)
    d.text((1490, 356), '47s', font=font('math', 20), fill=DEEP)
    # speed curve under timeline
    d.text((70, 400), 'camera speed — seams matched, stillness only at the end', font=font('serif', 26), fill=SAGE)
    pts = []
    for t in range(0, 1461, 8):
        u = t / 1460
        v = 60 + 34 * math.sin(u * math.pi * 4.4) * (0.55 + 0.45 * math.sin(u * math.pi))
        if u > 0.92:
            v *= max(0.0, (1 - u) / 0.08)
        pts.append((x0 + t, 560 - v))
    d.line(pts, fill=RED, width=5)
    d.line([(x0, 560), (x0 + 1460, 560)], fill=INK, width=2)
    # cabinet drawer
    dx, dy, dw, dh = 70, 620, 900, 230
    for r in range(dh):
        f = r / dh
        col = tuple(int(WOOD_A[i] + (WOOD_B[i] - WOOD_A[i]) * f) for i in range(3))
        d.line([(dx, dy + r), (dx + dw, dy + r)], fill=col)
    d.rectangle([dx, dy, dx + dw, dy + dh], outline=(50, 32, 18), width=5)
    # brass handle
    d.rounded_rectangle([dx + dw // 2 - 130, dy + 60, dx + dw // 2 + 130, dy + 110], 24, fill=BRASS, outline=(120, 86, 30), width=4)
    d.ellipse([dx + dw // 2 - 60, dy + 68, dx + dw // 2 - 30, dy + 98], fill=(150, 108, 42))
    # label plate
    d.rectangle([dx + 220, dy + 140, dx + dw - 220, dy + 205], fill=LABEL, outline=(120, 86, 30), width=3)
    tw2 = d.textlength('CURIOSITY EXPLAINED', font=font('title', 36))
    d.text((dx + dw / 2 - tw2 / 2, dy + 152), 'CURIOSITY EXPLAINED', font=font('title', 36), fill=INK)
    d.text((1010, 636), 'OPEN ≤ 2 s + knock', font=font('sans', 26), fill=INK)
    d.text((1010, 676), 'PUSH-IN 1.0 → 1.6 (1.2 s)', font=font('sans', 26), fill=INK)
    d.text((1010, 716), 'CLOSE 0.8 s + STAMP', font=font('sans', 26), fill=INK)
    d.text((1010, 756), 'thumbnail = the drawer frame', font=font('serif', 28), fill=SAGE)
    d.ellipse([1380, 790, 1530, 880], fill=LABEL, outline=RED, width=5)
    d.text((1418, 816), 'CE', font=font('title', 36), fill=RED)
    img.save(os.path.join(out, 'board-5-short.png'))


def montage(out):
    names = ['board-1-look.png', 'board-2-camera.png', 'board-3-language.png',
             'board-4-frame.png', 'board-5-short.png']
    tw, th = 760, 428
    sheet = Image.new('RGB', (tw * 2 + 12, th * 3 + 16), (18, 16, 14))
    for k, n in enumerate(names):
        im = Image.open(os.path.join(out, n)).convert('RGB').resize((tw, th), Image.LANCZOS)
        sheet.paste(im, ((k % 2) * (tw + 8), (k // 2) * (th + 8)))
    sheet.save(os.path.join(out, 'boards-qc-montage.jpg'), quality=88)


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    board1(out)
    board2(out)
    board3(out)
    board4(out)
    board5(out)
    montage(out)
    print('boards written to', out)
