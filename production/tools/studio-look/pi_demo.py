#!/usr/bin/env python3
"""pi_demo.py — BATTERY 1: "Why a circle's area is πr²" — the wedge-rearrangement proof.
2D/2.5D engraving look (ADR-0018), kernel scope: pure 2D placement + projection camera.

Beats: B1 reveal (circle + radius) · B2 proof (n wedges fly from circle layout into the
interlocked strip: base ≈ πr, height r) · B3 consequence (formula A = πr × r = πr²) ·
B4 stillness (endcard). Type = scored layers[] (Step 2b path, type_layers.composite_type).
All geometry procedural + deterministic (seed 1914); wedges = engraved plates (hatch law:
3 angles, ink #3A2818 on #F1E7CE, plates only — type never hatched).

Usage: python3 pi_demo.py <spec.json> <out-dir>   (f%04d.png per frame)
"""
import json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from d4_slice import paper_plate, over
from type_layers import composite_type

SEED = 1914
W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
PAPER2 = (236, 222, 194)
N_WEDGES = 12


# ---------- engraving ---------- (hatch = plates only)
def hatch_fill(poly_mask_img, angles=(45, 135, 0), thr=(0.15, 0.45, 0.70), period=9):
    """Cross-hatch fill inside an alpha mask: 3 line families, 1 px ink."""
    w, h = poly_mask_img.size
    out = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    for a, t in zip(angles, thr):
        th = math.radians(a)
        dx, dy = math.cos(th), math.sin(th)
        L = int(math.hypot(w, h)) + 4
        for c in range(-L, L, period):
            x0 = w / 2 + dx * L - dy * c
            y0 = h / 2 + dy * L + dx * c
            x1 = w / 2 - dx * L - dy * c
            y1 = h / 2 - dy * L + dx * c
            d.line([(x0, y0), (x1, y1)], fill=INK + (int(255 * t),), width=1)
    m = np.asarray(poly_mask_img, 'f4')[..., 3:4] / 255.0
    a = np.asarray(out, 'f4')
    a[..., :3] *= m
    a[..., 3:4] *= m
    return Image.fromarray(np.clip(a, 0, 255).astype('u1'), 'RGBA')


def wedge_sprite(r, half_ang, k_steps=26):
    """One sector plate: apex at bottom-centre of the sprite, arc on top. Size (2r+8)×(r+16)."""
    w = int(2 * r + 16)
    h = int(r + 26)
    apex = (w / 2, h - 10)
    pts = [apex]
    for i in range(k_steps + 1):
        a = math.pi / 2 - half_ang + 2 * half_ang * i / k_steps
        pts.append((apex[0] + r * math.cos(a), apex[1] - r * math.sin(a)))
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    dm = ImageDraw.Draw(mask)
    dm.polygon(pts, fill=(255, 255, 255, 255))
    base = Image.new('RGBA', (w, h), PAPER + (255,))
    # hatch slightly darker paper
    hatch = hatch_fill(mask)
    layer = Image.alpha_composite(base, Image.composite(hatch, Image.new('RGBA', (w, h), (0, 0, 0, 0)),
                                                        mask.split()[3]))
    d = ImageDraw.Draw(layer)
    d.line(pts + [pts[0]], fill=INK + (255,), width=4, joint='curve')
    al = np.asarray(layer, 'f4')
    mk = np.asarray(mask, 'f4')[..., 3:4] / 255.0
    al[..., 3:4] = np.maximum(al[..., 3:4], mk * 255) * mk
    out = np.zeros_like(al)
    out[..., :3] = al[..., :3] * mk
    out[..., 3:4] = mk * 255
    return out  # premultiplied-ish straight RGBA w/ hard edge


def sm(p):
    p = min(1.0, max(0.0, p))
    return p * p * (3 - 2 * p)


def vpos(u, knots):
    for (u0, v0), (u1, v1) in zip(knots, knots[1:]):
        if u <= u1:
            t = 0 if u1 == u0 else (u - u0) / (u1 - u0)
            return v0 + (v1 - v0) * sm(t)
    return knots[-1][1]


def scene_frame(i, n, b, sprites):
    shot = b['shot']
    u = i / max(1, n - 1)
    lin = u
    frame = paper_plate()
    cam = b.get('camera', {})
    cfrom, cto = cam.get('from', [1.05, 0]), cam.get('to', [1.05, 0])
    camScale = vpos(u, [(0, cfrom[0]), (1, cto[0])])
    camX = vpos(u, [(0, cfrom[1]), (1, cto[1])])
    cx, cy = W / 2 + camX / 100 * W, H / 2

    def place_plate(img, x, y, ang=0.0, s=1.0, alpha=1.0):
        """x,y = sprite CENTRE in frame coords (pre-camera), ang deg, s scale, camera applied."""
        nonlocal frame
        if alpha <= 0:
            return
        th = math.radians(ang)
        cs, sn = math.cos(th) * s, math.sin(th) * s
        px, py = cx + (x - W / 2), cy + (y - H / 2)  # camera pan
        sp = img if s == 1.0 and ang == 0.0 else np.asarray(
            Image.fromarray(np.clip(img, 0, 255).astype('u1'), 'RGBA').rotate(
                -ang, resample=Image.BICUBIC, expand=True,
                center=None), 'f4') * (1.0 if s == 1.0 else 1.0)
        sh, sw = sp.shape[:2]
        if s != 1.0:
            ni = Image.fromarray(np.clip(sp, 0, 255).astype('u1'), 'RGBA').resize(
                (max(1, int(sw * s)), max(1, int(sh * s))), Image.BICUBIC)
            sp = np.asarray(ni, 'f4')
            sh, sw = sp.shape[:2]
        sh_img = np.asarray(Image.fromarray(np.clip(sp[..., 3], 0, 255).astype('u1'))
                            .filter(ImageFilter.GaussianBlur(7)), 'f4') * 0.32
        sh3 = np.zeros((sh, sw, 4), 'f4')
        sh3[..., 3] = sh_img
        sh3[..., 0] = sh3[..., 1] = sh3[..., 2] = 20 * (sh_img / 255.0)  # premultiplied! (over is pm)
        x0, y0 = int(px - sw / 2), int(py - sh / 2)
        for lay, (dx, dy) in ((sh3, (7, 11)), (sp * alpha, (0, 0))):
            canvas = np.zeros((H, W, 4), 'f4')
            bx, by = x0 + dx, y0 + dy
            ys, ye = max(0, by), min(H, by + sh)
            xs, xe = max(0, bx), min(W, bx + sw)
            if ye > ys and xe > xs:
                canvas[ys:ye, xs:xe] = lay[ys - by:ye - by, xs - bx:xe - bx]
            frame = over(canvas, frame)

    r_px = 210
    half = math.pi / N_WEDGES
    wchord = 2 * r_px * math.sin(half)          # sector base width (circle layout)
    apex_dx = r_px * math.sin(half)             # apex-to-apex step in the strip
    apex_dy = r_px * math.cos(half)             # strip height
    cx0, cy0 = 620, 560
    strip_x0, strip_y0 = 330, 620               # strip: bottom apexes on strip_y0, top apexes above

    def place_wedge(ax, ay, pil_ang, alpha=1.0):
        """Rotate the wedge sprite about its APEX, land the apex at (ax, ay) frame coords."""
        nonlocal frame
        if alpha <= 0:
            return
        base = sprites['wedge_pad']  # wedge with apex at exact canvas centre (see run())
        side = base.size[0]
        rot = base.rotate(pil_ang, resample=Image.BICUBIC,
                          center=(side / 2, side / 2), expand=False)
        sp = np.asarray(rot, 'f4')
        sh, sw = sp.shape[:2]
        px, py = cx + (ax - W / 2), cy + (ay - H / 2)
        x0, y0 = int(px - sw / 2), int(py - sh / 2)
        sh_img = np.asarray(Image.fromarray(np.clip(sp[..., 3], 0, 255).astype('u1'))
                            .filter(ImageFilter.GaussianBlur(6)), 'f4') * 0.30
        sh3 = np.zeros((sh, sw, 4), 'f4')
        sh3[..., 3] = sh_img
        sh3[..., 0] = sh3[..., 1] = sh3[..., 2] = 20 * (sh_img / 255.0)
        for lay, (dx, dy) in ((sh3, (7, 11)), (sp * alpha, (0, 0))):
            canvas = np.zeros((H, W, 4), 'f4')
            bx, by = x0 + dx, y0 + dy
            ys, ye = max(0, by), min(H, by + sh)
            xs, xe = max(0, bx), min(W, bx + sw)
            if ye > ys and xe > xs:
                canvas[ys:ye, xs:xe] = lay[ys - by:ye - by, xs - bx:xe - bx]
            frame = over(canvas, frame)

    def circle_apex(j):
        """Apex at circle centre; sprite points outward along sector centreline."""
        theta = -math.pi / 2 + j * 2 * math.pi / N_WEDGES
        return cx0, cy0, -(90.0 + math.degrees(theta))

    def strip_apex(j):
        """Interlocked strip: apexes alternate bottom/top, shared slanted edges."""
        x = strip_x0 + j * apex_dx
        y = strip_y0 - (j % 2) * apex_dy
        return x, y, (0.0 if j % 2 == 0 else 180.0)

    if shot == 'circle-cut':
        # B2: wedges tween circle -> interlocked strip (staggered), then hold
        for j in range(N_WEDGES):
            xc, yc, ac = circle_apex(j)
            xs, ys, asx = strip_apex(j)
            asx = 0.0 if j % 2 == 0 else -180.0
            pj = sm((u - (0.10 + 0.035 * j)) / 0.30)
            place_wedge(xc + (xs - xc) * pj, yc + (ys - yc) * pj, ac + (asx - ac) * pj)
    elif shot == 'strip-formula':
        # B3: strip held; dimension lines (ink) — labels are TYPE layers
        for j in range(N_WEDGES):
            xs, ys, asx = strip_apex(j)
            place_wedge(xs, ys, asx)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        xa, xb = strip_x0 - 18, strip_x0 + (N_WEDGES - 1) * apex_dx + 18
        yb = strip_y0 + 78
        d.line([(xa, yb), (xb, yb)], fill=INK + (230,), width=4)
        d.line([(xa, yb - 12), (xa, yb + 12)], fill=INK + (230,), width=4)
        d.line([(xb, yb - 12), (xb, yb + 12)], fill=INK + (230,), width=4)
        xr = xb + 70
        yt, ybo = strip_y0 - r_px - 8, strip_y0 + 10
        d.line([(xr, yt), (xr, ybo)], fill=INK + (230,), width=4)
        d.line([(xr - 12, yt), (xr + 12, yt)], fill=INK + (230,), width=4)
        d.line([(xr - 12, ybo), (xr + 12, ybo)], fill=INK + (230,), width=4)
        frame = over(np.asarray(ov, 'f4'), frame)
    elif shot == 'circle-reveal':
        # B1: full circle (wedges about the common apex) + radius line
        for j in range(N_WEDGES):
            xc, yc, ac = circle_apex(j)
            place_wedge(xc, yc, ac)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.line([(cx0, cy0), (cx0 + r_px * 0.92, cy0)], fill=INK + (255,), width=5)
        d.ellipse([cx0 - 6, cy0 - 6, cx0 + 6, cy0 + 6], fill=INK + (255,))
        frame = over(np.asarray(ov, 'f4'), frame)
    # endcard: quiet paper + centre plate
    elif shot == 'endcard':
        place_plate(sprites['seal'], 620, 520, s=1.0)

    # type layers (scored)
    items = [(L, lin if b.get('intent') == 'stillness' else u) for L in sprites['layers']
             if L.get('beat') == b.get('id')]
    if items:
        coeffs = (1 / camScale, 0, W / 2 - W / (2 * camScale) - camX / 100 * W, 0,
                  1 / camScale, H / 2 - H / (2 * camScale))
        frame = composite_type(frame, items, coeffs, (W, H))

    # vignette + grain seeded per frame (deterministic)
    vign = np.asarray(Image.new('L', (W, H), 0).point(lambda v: v), 'f4')
    yy, xx = np.mgrid[0:H, 0:W]
    rad = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = np.clip(1.0 - 0.32 * np.clip(rad - 0.55, 0, 1) ** 1.6, 0, 1)[..., None]
    frame = frame * vig
    rng = np.random.default_rng(SEED + i)
    frame += rng.normal(0, 2.1, frame.shape)
    return np.clip(frame, 0, 255)


def run(spec_path, out_dir):
    spec = json.load(open(spec_path))
    os.makedirs(out_dir, exist_ok=True)
    layers = spec.get('layers', [])
    r_px = 210
    half = math.pi / N_WEDGES
    wspr = wedge_sprite(r_px, half)
    wimg = Image.fromarray(np.clip(wspr, 0, 255).astype('u1'), 'RGBA')
    w0, h0 = wimg.size
    side = int(2 * math.hypot(w0, h0))
    pad_img = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    pad_img.paste(wimg, (side // 2 - w0 // 2, side // 2 - (h0 - 10)))  # apex -> centre
    # seal sprite for the endcard (simple engraved disc)
    seal = Image.new('RGBA', (360, 360), (0, 0, 0, 0))
    ds = ImageDraw.Draw(seal)
    ds.ellipse([8, 8, 352, 352], fill=PAPER + (255,), outline=INK + (255,), width=6)
    ds.ellipse([40, 40, 320, 320], outline=INK + (180,), width=3)
    sealA = np.zeros((360, 360, 4), 'f4')
    sa = np.asarray(seal, 'f4')
    sealA[..., :3] = sa[..., :3] * (sa[..., 3:4] / 255.0)
    sealA[..., 3] = sa[..., 3]
    sprites = {'wedge': wspr, 'wedge_pad': pad_img, 'seal': sealA, 'layers': layers}
    t0 = time.time()
    fi = 0
    for b in spec['beats']:
        n = int(round(b['dur_s'] * spec['fps']))
        shot = b['shot']
        for i in range(n):
            fr = scene_frame(i, n, b, sprites)
            Image.fromarray(fr.astype('u1')).save(os.path.join(out_dir, 'f%04d.png' % fi))
            if fi % 60 == 0:
                print(f"frame {fi} ({shot} {i}/{n}) {time.time()-t0:.0f}s", flush=True)
            fi += 1
    print(f'done {fi} frames {time.time()-t0:.0f}s')


if __name__ == '__main__':
    run(*sys.argv[1:3])
