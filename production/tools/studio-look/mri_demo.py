#!/usr/bin/env python3
"""mri_demo.py — BATTERY 3: "A magnet sees inside you." — the MRI mechanism.
2D/2.5D engraving look (ADR-0018), kernel scope: pure 2D placement + projection camera.

Beats: B1 reveal (the bore magnet + body slides in) · B2 proof (4-stage chain:
protons align -> radio pulse knocks them -> they relax and broadcast -> gradients
stamp the location) · B3 consequence (the slice assembles: fat bright, water grey,
bone dark; no cuts, no radiation) · B4 stillness (endcard).
Stage labels = pinned-font raster (Manrope, never hatched); frame-level type =
scored layers[] (Step 2b path). Deterministic (seed 1973 = first MRI).

MEMORY RULE (host ~2 GB RAM): all static art built ONCE in run(); the per-frame
path is REGION compositing only — no full-frame temporaries except the frame
itself (an earlier build OOM-died at frame ~60 from full-frame churn).

Usage: python3 mri_demo.py <spec.json> <out-dir>   (f%04d.png per frame)
"""
import gc, json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from d4_slice import paper_plate, over
from type_layers import render_type_layer, tag as tag_raster, layer_alpha
from ww1_demo import hatch_fill

SEED = 1973
W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
RED = (173, 64, 50)


def sm(p):
    p = min(1.0, max(0.0, p))
    return p * p * (3 - 2 * p)


def vpos(u, knots):
    for (u0, v0), (u1, v1) in zip(knots, knots[1:]):
        if u <= u1:
            t = 0 if u1 == u0 else (u - u0) / (u1 - u0)
            return v0 + (v1 - v0) * sm(t)
    return knots[-1][1]


# ---------- region compositing (premultiplied src over RGB dst) ----------

def region_over(frame, src, x0, y0):
    """Composite premultiplied (h,w,4) f4 src onto frame (H,W,3) f4 at (x0,y0), in place."""
    sh, sw = src.shape[:2]
    ys, ye = max(0, y0), min(H, y0 + sh)
    xs, xe = max(0, x0), min(W, x0 + sw)
    if ye <= ys or xe <= xs:
        return
    s = src[ys - y0:ye - y0, xs - x0:xe - x0]
    a = s[..., 3:4] / 255.0
    frame[ys:ye, xs:xe] = s[..., :3] + frame[ys:ye, xs:xe] * (1.0 - a)


def shadow_of(sprite, dx=8, dy=12, blur=7, strength=0.28):
    sh = np.asarray(Image.fromarray(np.clip(sprite[..., 3], 0, 255).astype('u1'))
                    .filter(ImageFilter.GaussianBlur(blur)), 'f4') * strength
    out = np.zeros_like(sprite)
    out[..., 3] = sh
    out[..., 0] = out[..., 1] = out[..., 2] = 20 * (sh / 255.0)
    return out


def blit(frame, sprite, ax, ay, ang=0.0, alpha=1.0, shadow=True):
    if alpha <= 0:
        return
    side = sprite.shape[0]
    rot = Image.fromarray(np.clip(sprite, 0, 255).astype('u1'), 'RGBA').rotate(
        ang, resample=Image.BICUBIC, center=(side / 2, side / 2), expand=False)
    s = np.asarray(rot, 'f4')
    sh, sw = s.shape[:2]
    x0, y0 = int(ax - sw / 2), int(ay - sh / 2)
    if shadow:
        region_over(frame, shadow_of(s), x0 + 8, y0 + 12)
    if alpha < 1.0:
        s = s * alpha
    region_over(frame, s, x0, y0)


# ---------- sprites (deterministic, built ONCE in run()) ----------

def arrow_sprite(L=124):
    w, h = 46, L
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = w // 2
    d.polygon([(cx, 2), (cx + 13, 30), (cx - 13, 30)], fill=INK + (255,))
    d.rectangle([cx - 6, 28, cx + 6, h - 22], fill=INK + (255,))
    d.polygon([(cx, h - 2), (cx + 10, h - 22), (cx - 10, h - 22)], fill=INK + (160,))
    d.ellipse([cx - 8, h // 2 - 8, cx + 8, h // 2 + 8], fill=PAPER + (255,), outline=INK + (255,), width=3)
    a = np.asarray(img, 'f4')
    out = np.zeros_like(a)
    out[..., :3] = a[..., :3] * (a[..., 3:4] / 255.0)
    out[..., 3] = a[..., 3]
    return out


def pad_pivot(img, piv):
    h, w = img.shape[:2]
    corners = [(0, 0), (w, 0), (0, h), (w, h)]
    r = max(math.hypot(cx_ - piv[0], cy_ - piv[1]) for cx_, cy_ in corners)
    side = int(2.05 * r)
    pimg = Image.fromarray(np.clip(img, 0, 255).astype('u1'), 'RGBA')
    pad = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    pad.paste(pimg, (side // 2 - int(piv[0]), side // 2 - int(piv[1])))
    return np.asarray(pad, 'f4')


def tissue_patch(w=470, h=280):
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(mask).rounded_rectangle([6, 6, w - 6, h - 6], 26, fill=(255, 255, 255, 255))
    base = Image.new('RGBA', (w, h), PAPER + (255,))
    hatch = hatch_fill(mask)
    layer = Image.alpha_composite(
        base, Image.composite(hatch, Image.new('RGBA', (w, h), (0, 0, 0, 0)), mask.split()[3]))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([6, 6, w - 6, h - 6], 26, outline=INK + (255,), width=5)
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
    sa = np.asarray(seal, 'f4')
    out = np.zeros_like(sa)
    out[..., :3] = sa[..., :3] * (sa[..., 3:4] / 255.0)
    out[..., 3] = sa[..., 3]
    return out


def label_raster(text, size=34, width=820, height=74):
    lab = tag_raster(text, width, height, 'Manrope.ttf', size, ink=INK, bg=PAPER + (236,), border_px=3)
    la = lab[..., 3:4] / 255.0
    out = lab.astype('f4').copy()
    out[..., :3] *= la
    return out


def _rgba(img):
    a = np.asarray(img, 'f4')
    out = np.zeros_like(a)
    out[..., :3] = a[..., :3] * (a[..., 3:4] / 255.0)
    out[..., 3] = a[..., 3]
    return out


def reveal_backdrop():
    """STATIC reveal art (hatched magnet ring + bore + bed + wheels) -> premult f4."""
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    rx, ry = 1180, 560
    r_out, r_in = 290, 208
    d.ellipse([rx - r_out, ry - r_out, rx + r_out, ry + r_out], fill=PAPER + (255,), outline=INK + (255,), width=7)
    mask = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(mask).ellipse([rx - r_out + 8, ry - r_out + 8, rx + r_out - 8, ry + r_out - 8], fill=(255, 255, 255, 255))
    ImageDraw.Draw(mask).ellipse([rx - r_in, ry - r_in, rx + r_in, ry + r_in], fill=(0, 0, 0, 0))
    ov = Image.alpha_composite(ov, hatch_fill(mask))
    d = ImageDraw.Draw(ov)
    d.ellipse([rx - r_in, ry - r_in, rx + r_in, ry + r_in], outline=INK + (255,), width=7)
    d.ellipse([rx - 172, ry - 172, rx + 172, ry + 172], fill=(210, 198, 172, 255), outline=INK + (200,), width=4)
    d.line([(160, 726), (1120, 726)], fill=INK + (220,), width=6)
    for wx in (260, 420, 580):
        d.ellipse([wx - 26, 726, wx + 26, 764], fill=PAPER + (255,), outline=INK + (255,), width=5)
    return _rgba(ov)


def slice_backdrop():
    """STATIC slice art: skull/brain engraved cross-section + legend swatches."""
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    sx0, sy0 = 640, 130
    d.ellipse([sx0, sy0, sx0 + 470, sy0 + 700], fill=(222, 210, 184, 255), outline=INK + (255,), width=9)
    d.ellipse([sx0 + 34, sy0 + 30, sx0 + 436, sy0 + 670], fill=(40, 32, 24, 255), outline=INK + (255,), width=5)
    d.ellipse([sx0 + 52, sy0 + 48, sx0 + 418, sy0 + 652], fill=(196, 186, 162, 255), outline=INK + (170,), width=3)
    for k in range(7):
        yy = sy0 + 120 + k * 76
        pts = [(sx0 + 70 + 330 * (0.5 + 0.5 * math.sin(k * 2.1 + xx * 0.012)), yy + xx * 0.28)
               for xx in range(0, 320, 26)]
        d.line(pts, fill=INK + (150,), width=3)
    for k, col in enumerate(((222, 210, 184), (196, 186, 162), (40, 32, 24))):
        yy = 300 + k * 150
        d.rectangle([1300, yy, 1372, yy + 72], fill=col + (255,), outline=INK + (255,), width=4)
    return _rgba(ov)


def bed_bar():
    img = Image.new('RGBA', (472, 12), (0, 0, 0, 0))
    ImageDraw.Draw(img).line([(0, 6), (471, 6)], fill=INK + (230,), width=8)
    return _rgba(img)


# ---------- per-frame scenes ----------

def scene_frame(i, n, b, sp):
    shot = b['shot']
    u = i / max(1, n - 1)
    cam = b.get('camera', {})
    cfrom, cto = cam.get('from', [1.05, 0]), cam.get('to', [1.05, 0])
    camScale = vpos(u, [(0, cfrom[0]), (1, cto[0])])
    camX = vpos(u, [(0, cfrom[1]), (1, cto[1])])

    if shot == 'reveal':
        frame = sp['base_reveal'].astype('f4')
        bx = 300 + 420 * sm(u / 0.72) if u < 0.72 else 720
        blit(frame, sp['patch'], bx, 520, 0.0, shadow=True)
        region_over(frame, sp['bedbar'], int(bx - 236), 720)

    elif shot == 'chain':
        frame = sp['base_plate'].astype('f4')
        px, py = 560, 520
        blit(frame, sp['patch'], px, py, 0.0, shadow=True)
        s2 = 0.25 <= u < 0.5
        s3 = 0.5 <= u < 0.78
        s4 = u >= 0.78
        for j in range(12):
            gx, gy = px - 172 + (j % 4) * 115, py - 82 + (j // 4) * 82
            base = sp['scattered'][j]
            if u < 0.25:
                ang = base * (1 - sm((u - j * 0.010) / 0.17))
            elif u < 0.5:
                knock = sm((u - 0.25 - j * 0.008) / 0.11)
                wob = 12 * math.sin(2 * math.pi * 2.6 * (u - 0.25) + j * 1.7) * math.exp(-6 * (u - 0.25))
                ang = 90 * knock + wob
            elif u < 0.78:
                ang = 90 * (1 - sm((u - 0.5 - j * 0.010) / 0.19))
            else:
                ang = 0.0
            blit(frame, sp['arrowpad'], gx, gy, ang, shadow=False)

        # region-local overlays: waves around the patch (region 0: x 60..1360, y 220..820)
        ov = Image.new('RGBA', (1300, 600), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        if s2:
            for k in range(3):
                r = max(20.0, 120 + 260 * ((u - 0.25) * 3.4 - k * 0.18))
                if r < 760:
                    for ext in range(3):
                        d.arc([px - 240 - r + ext * 26 - 60, py - r - 220, px - 240 + r + ext * 26 - 60, py + r - 220],
                              -55, 55, fill=RED + (int(210 * max(0.0, 1 - (u - 0.25) * 1.2)),), width=8)
        if s3:
            for k in range(4):
                r = max(20.0, 150 + 300 * ((u - 0.5) * 2.2 - k * 0.12))
                if r < 820:
                    a2 = int(200 * max(0.0, 1 - (u - 0.5) * 1.8) * (1 if k % 2 == 0 else 0.6))
                    d.arc([px - r - 60, py - r - 220, px + r - 60, py + r - 220], 200, 340, fill=RED + (a2,), width=7)
                    d.arc([px - r - 60, py - r - 220, px + r - 60, py + r - 220], 20, 160, fill=RED + (a2,), width=7)
        region_over(frame, _rgba(ov), 60, 220)

        if s4:
            # gradient bands (region 1: x 300..900, y 300..740)
            ov2 = Image.new('RGBA', (600, 440), (0, 0, 0, 0))
            d2 = ImageDraw.Draw(ov2)
            bx2 = 300 + 560 * sm((u - 0.78) / 0.16)
            by2 = 300 + 480 * sm((u - 0.80) / 0.16)
            d2.rectangle([bx2 - 46 - 300, 0, bx2 + 46 - 300, 440], fill=(58, 40, 24, 46))
            d2.rectangle([0, by2 - 38 - 300, 600, by2 + 38 - 300], fill=(58, 40, 24, 38))
            d2.rectangle([0, 0, 599, 439], outline=INK + (120,), width=3)
            region_over(frame, _rgba(ov2), 300, 300)
            # signal dots (tiny 20x20 stamps)
            for k in range(24):
                t = sm((u - 0.78 - k * 0.006) / 0.15)
                if t <= 0:
                    continue
                sx, sy = px - 150 + (k % 6) * 62, py - 60 + (k // 6) * 42
                gx2, gy2 = 1350 + (k % 6) * 62, 400 + (k // 6) * 62
                qx, qy = sx + (gx2 - sx) * t, sy + (gy2 - sy) * t
                ov3 = Image.new('RGBA', (22, 22), (0, 0, 0, 0))
                ImageDraw.Draw(ov3).ellipse([2, 2, 20, 20], fill=INK + (235,))
                region_over(frame, _rgba(ov3), int(qx - 11), int(qy - 11))

        # k-grid scaffold (region 2: x 1350..1810, y 400..710)
        ov4 = Image.new('RGBA', (460, 310), (0, 0, 0, 0))
        d4 = ImageDraw.Draw(ov4)
        for r in range(5):
            for c in range(6):
                x0g, y0g = c * 62, r * 62
                filled = u >= 0.78 and (r * 6 + c) < int(24 * sm((u - 0.78 - (r * 6 + c) * 0.006) / 0.15))
                d4.rectangle([x0g, y0g, x0g + 54, y0g + 54],
                             fill=(58, 40, 24, 150) if filled else (0, 0, 0, 0),
                             outline=INK + (170,), width=3)
        region_over(frame, _rgba(ov4), 1350, 400)

        labels = sp['chain_labels']
        for (u0, u1), lab in zip(((0.0, 0.25), (0.25, 0.5), (0.5, 0.78), (0.78, 1.01)), labels):
            a_in = sm((u - u0) / 0.045)
            a_out = 1.0 - sm((u - (u1 - 0.045)) / 0.045) if u1 <= 1.0 else 1.0
            a = min(a_in, a_out)
            if a > 0.003:
                region_over(frame, lab * a, 640 - lab.shape[1] // 2, 892 - lab.shape[0] // 2)

    elif shot == 'slice':
        frame = sp['base_slice'].astype('f4')
        sx0, sy0 = 640, 130
        rev = sm(u / 0.62)
        cells = [(r, c) for r in range(7) for c in range(5)]
        # region mask only over the slice rect (470x700)
        mask = Image.new('L', (470, 700), 0)
        dm = ImageDraw.Draw(mask)
        for idx, (r, c) in enumerate(cells):
            if idx >= rev * len(cells):
                dm.rectangle([c * 94, r * 100, c * 94 + 96, r * 100 + 102], fill=255)
        m = np.asarray(mask.filter(ImageFilter.GaussianBlur(2)), 'f4')[..., None] / 255.0
        frame[sy0:sy0 + 700, sx0:sx0 + 470] = frame[sy0:sy0 + 700, sx0:sx0 + 470] * (1 - m) + 235.0 * m
        for k, lab in enumerate(sp['slice_labels']):
            a_leg = sm((u - 0.45 - k * 0.07) / 0.12)
            if a_leg > 0.003:
                region_over(frame, lab * a_leg, 1560 - lab.shape[1] // 2, 336 + k * 150 - lab.shape[0] // 2)

    else:  # endcard
        frame = sp['base_end'].astype('f4')
        blit(frame, sp['sealpad'], 960, 470, 0.0)

    items = [(L, u) for L in sp['layers'] if L.get('beat') == b.get('id') and layer_alpha(L, u) > 0]
    if items:
        a_, b_, c_, d_, e_, f_ = (1 / camScale, 0, W / 2 - W / (2 * camScale) - camX / 100 * W, 0,
                                  1 / camScale, H / 2 - H / (2 * camScale))
        for L, u in items:
            lay = render_type_layer(L, (W, H), u)          # full-frame maths, Step 2b path
            x, y, w, h = [int(v) for v in L['box']]
            x0, y0 = max(0, x), max(0, y)
            x1, y1 = min(W, x + w), min(H, y + h)
            if x1 <= x0 or y1 <= y0:
                continue
            sub = lay[y0:y1, x0:x1]
            if sub[..., 3].max() <= 0:
                continue
            img = Image.fromarray(np.clip(sub, 0, 255).astype('u1'))
            # sub-region of the identical AFFINE: input = coeffs*(u+x0, v+y0, 1)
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

    def plate_with(bg4):
        base = over(bg4, paper_plate())
        return base

    end_img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(end_img).line([(620, 770), (1300, 770)], fill=INK + (220,), width=5)

    sp = {
        'patch': pad_pivot(tissue_patch(), (235, 140)),
        'arrowpad': pad_pivot(arrow_sprite(), (23, 62)),
        'sealpad': pad_pivot(seal_sprite(), (180, 180)),
        'bedbar': bed_bar(),
        'base_reveal': None, 'base_slice': None, 'base_plate': paper_plate().astype('u1'), 'base_end': None,
        'chain_labels': [label_raster(t) for t in (
            '1 · PROTONS ALIGN WITH THE MAGNET', '2 · A RADIO PULSE KNOCKS THEM OVER',
            '3 · THEY RELAX — AND BROADCAST THE SIGNAL', '4 · GRADIENTS STAMP THE LOCATION')],
        'slice_labels': [label_raster(t, size=32) for t in ('FAT BRIGHT', 'WATER GREY', 'BONE DARK')],
        'scattered': [float(rng.uniform(-150, 150)) for _ in range(12)],
        'layers': spec.get('layers', []),
        'vig': vig,
        'noise': noise,
    }
    for key, builder in (('base_reveal', reveal_backdrop), ('base_slice', slice_backdrop)):
        sp[key] = plate_with(builder()).astype('u1')
        gc.collect()
    sp['base_end'] = plate_with(_rgba(end_img)).astype('u1')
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
