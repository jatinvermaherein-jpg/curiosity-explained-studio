#!/usr/bin/env python3
"""coin_short.py — "THE SPINNING COIN" renderer (first Short through FIELD JOURNAL CINEMA).

Usage: python3 coin_short.py <coin-short-2026-12.json> <out-dir>   (f%04d.png per frame)
Contract (docs/VISUAL-DIRECTION.md): 2.5D paper stack · parallax 0.85/1.0/1.25/1.35 ·
red ONLY the acting element · type blocks never per-letter · ONE grade pass (vignette+grain
here; look_pass_ffmpeg adds the film grade) · determinism f(frame): seeded noise tiles only.
Camera: x-motion integral of the DECLARED speed profile (seam contract = rendered truth);
zoom = vpos(from/to). Stillness only where the spec declares it.
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import type_layers as TL

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.abspath(os.path.join(HERE, '..', '..', 'assets', 'coin-short-2026-12'))

PAPER = (245, 234, 212)
INK = (58, 40, 24)
DEEP = (48, 43, 38)
RED = (173, 64, 50)
SAGE = (86, 108, 91)

DEPTH = {'plate': 0.85, 'props': 1.0, 'mech': 1.25, 'type': 1.35}


# ---------- helpers (mirrors unified_demo semantics) ----------
def sm(t):
    t = 0.0 if t < 0 else (1.0 if t > 1 else t)
    return t * t * (3 - 2 * t)


def vpos(u, pts):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if u <= x1 or (x1, y1) == pts[-1]:
            t = (u - x0) / max(1e-9, x1 - x0)
            return y0 + (y1 - y0) * sm(t)
    return pts[-1][1]


def rgba(a):
    return np.clip(a, 0, 255).astype('u1')


def region_over(frame, lay, x, y):
    """frame f4 (H,W,3) += premultiplied-ish RGBA u1/f4 overlay at (x,y)."""
    H, W = frame.shape[:2]
    lh, lw = lay.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + lw), min(H, y + lh)
    if x1 <= x0 or y1 <= y0:
        return
    sub = lay[y0 - y:y1 - y, x0 - x:x1 - x].astype('f4')
    a = sub[..., 3:4] / 255.0
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + sub[..., :3] * a


# ---------- asset prep ----------
def key_white(img):
    """Flood-fill near-white from the borders -> alpha 0 (cut-out)."""
    img = img.convert('RGB')
    w, h = img.size
    mask = Image.new('L', (w, h), 255)
    flood = img.copy()
    seeds = [(2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3),
             (w // 2, 2), (w // 2, h - 3), (2, h // 2), (w - 3, h // 2)]
    for s in seeds:
        ImageDraw.floodfill(flood, s, (255, 0, 255), thresh=12)
    fa = np.asarray(flood)
    ma = np.array(mask)
    ma[(fa[..., 0] == 255) & (fa[..., 1] == 0) & (fa[..., 2] == 255)] = 0
    out = img.convert('RGBA')
    out.putalpha(Image.fromarray(ma))
    return out


def with_shadow(sprite, off=0.022, blur=0.030, alpha=105):
    w, h = sprite.size
    ab = sprite.getchannel('A').filter(
        ImageFilter.GaussianBlur(max(2, int(min(w, h) * blur))))
    sh = Image.new('RGBA', (w, h), (30, 25, 20, 255))
    sh.putalpha(ab.point(lambda p: int(p * alpha / 255)))
    canvas = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    canvas.alpha_composite(sh, (int(w * off), int(h * off * 1.3)))
    canvas.alpha_composite(sprite)
    return canvas


def load_sprite(name, target_w):
    img = key_white(Image.open(os.path.join(ASSETS, name)))
    scale = target_w / img.size[0]
    img = img.resize((target_w, max(1, int(img.size[1] * scale))), Image.LANCZOS)
    return with_shadow(img)


def plate_canvas(W, H, margin=1.20):
    img = Image.open(os.path.join(ASSETS, 'plate_workbench.png')).convert('RGB')
    tw, th = int(W * margin), int(H * margin)
    sc = max(tw / img.size[0], th / img.size[1])
    img = img.resize((int(img.size[0] * sc), int(img.size[1] * sc)), Image.LANCZOS)
    x0 = (img.size[0] - tw) // 2
    y0 = (img.size[1] - th) // 2
    return img.crop((x0, y0, x0 + tw, y0 + th))


def layer_paste(frame, img, cx, cy, xoff_px, zoom):
    """Paste RGBA layer (PIL or ndarray) centered at (cx,cy) with camera zoom + depth x-offset."""
    if not isinstance(img, Image.Image):
        img = Image.fromarray(rgba(img) if img.dtype != np.uint8 else img)
    w, h = img.size
    nw, nh = max(2, int(w * zoom)), max(2, int(h * zoom))
    if (nw, nh) != (w, h):
        img = img.resize((nw, nh), Image.LANCZOS)
    region_over(frame, np.asarray(img), int(cx * zoom + (1 - zoom) * 540) - nw // 2 + xoff_px,
                int(cy * zoom + (1 - zoom) * 960) - nh // 2)


# ---------- programmatic mechanism graphics (diagram vocabulary) ----------
def rings_overlay(cx, cy, u, n=4, grow=0.26, fade=0.55, width=10):
    ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for k in range(n):
        t = (u / grow + k / n) % 1.0
        r = int(120 + t * 620)
        if r < 660:
            d.ellipse([cx - r, cy - r, cx + r, cy + r],
                      outline=RED + (int(215 * (1 - t) * fade * 2 / 1.2),), width=width)
    return np.asarray(ov)


def dashed_arc(cx, cy, rx, ry, a0, a1, segs=16, color=INK, width=5, alpha=170, dash=0.55):
    ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for k in range(segs):
        if (k / segs) > dash and k % 2 == 1:
            continue
        t0 = a0 + (a1 - a0) * k / segs
        t1 = a0 + (a1 - a0) * (k + 0.8) / segs
        d.arc([cx - rx, cy - ry, cx + rx, cy + ry], t0, t1,
              fill=color + (alpha,), width=width)
    return np.asarray(ov)


def arrow_overlay(x0, y0, x1, y1, color=RED, width=12, alpha=230):
    ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.line([x0, y0, x1, y1], fill=color + (alpha,), width=width)
    ang = math.atan2(y1 - y0, x1 - x0)
    hl = 34
    for s in (2.6, -2.6):
        d.line([x1, y1, x1 - hl * math.cos(ang + s), y1 - hl * math.sin(ang + s)],
               fill=color + (alpha,), width=width)
    return np.asarray(ov)


def ticks_overlay(cx, cy, count, r0, r1, u, span=180, color=INK, alpha=160, width=5):
    ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for k in range(count):
        ang = math.radians(-span / 2 + span * (k + 0.5) / count + 180 * u * 0.15)
        x0, y0 = cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)
        x1, y1 = cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)
        d.line([x0, y0, x1, y1], fill=color + (alpha,), width=width)
    return np.asarray(ov)


# ---------- camera: declared speed profile = rendered truth ----------
def cam_state(u, n, scene, fps):
    e = float(scene.get('entry_speed_pct_s', 0.0))
    x = float(scene.get('exit_speed_pct_s', e))
    dur = n / max(1, fps)
    v = e + (x - e) * u                       # pct/s
    dist = (e * u + (x - e) * u * u / 2.0) * dur / 100.0   # screen widths
    direction = 1.0
    cf, ct = scene.get('camera', {}).get('from', [1, 0]), scene.get('camera', {}).get('to', [1, 0])
    if len(ct) > 1 and len(cf) > 1 and ct[1] != cf[1]:
        direction = math.copysign(1.0, ct[1] - cf[1])
    elif scene.get('camera', {}).get('move') == 'truck_left':
        direction = -1.0
    zoom = vpos(u, [(0.0, cf[0]), (1.0, ct[0])])
    xoff = direction * dist   # screen widths of camera travel
    return zoom, xoff, v


# ---------- per-scene art ----------
def scene_art(sc, u, sp, zoom, xoff):
    """Returns list of (layer_name, RGBA np, cx, cy) sprites + overlays for this u."""
    art = sc.get('art', {})
    hero = art.get('hero', '')
    out = []

    def ov_png(img):
        out.append(('mech', np.asarray(img), 540, 960))

    # --- S1 hook: drawer opens, coin spins on velvet
    if hero == 'coin_spin':
        t_open = sm(u / 0.36)
        dy = int((1 - t_open) * 900)
        out.append(('props', sp['drawer'], 540, 1290 + dy))
        wob = math.sin(u * 46.0) * 2.2
        out.append(('mech', sp['coin_spin'], 540, 1150 + dy))
        if u > 0.36:
            g = sm((u - 0.36) / 0.2)
            ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            for k in range(3):
                rr = int(240 + k * 66 + 18 * math.sin(u * 20 + k))
                d.arc([540 - rr, 1150 - rr, 540 + rr, 1150 + rr], -205, 25,
                      fill=RED + (int(150 * g * (1 - k * 0.25)),), width=7)
            ov_png(ov.rotate(wob, center=(540, 1150)))

    # --- S2 question: wobble begins, red axis
    elif hero == 'coin_wobble' and sc['id'] == 'S2-question':
        out.append(('mech', sp['coin_wobble'], 540, 1000))
        wob = math.sin(u * 30.0) * (6 + 8 * u)
        ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for k in range(9):
            yy = 700 + k * 68
            d.line([540, yy, 540, yy + 34], fill=RED + (200,), width=6)
        ov_png(ov.rotate(wob, center=(540, 1000)))

    # --- S3 energy: red rings leak off the edge
    elif hero == 'coin_rings':
        out.append(('mech', sp['coin_wobble'], 540, 980))
        ov_png(Image.fromarray(rings_overlay(540, 980, u)))
        ov_png(Image.fromarray(ticks_overlay(540, 980, 10 + int(8 * u), 330, 388, u)))

    # --- S4 trade: tilt grows, precession dashed arc + red trade arrow
    elif hero == 'coin_precession':
        tilt = -8 - 27 * sm(u)
        rot = sp['coin_wobble'].rotate(tilt, resample=Image.BICUBIC, expand=True)
        out.append(('mech', np.asarray(rot), 540, 950))
        ov_png(Image.fromarray(dashed_arc(540, 1150, 330, 96, 200, 340, segs=18)))
        if u > 0.18:
            a = sm((u - 0.18) / 0.16)
            ov = arrow_overlay(300, 700, 300, 700 + int(300 * a), RED, 12)
            ov_png(Image.fromarray(ov))
            ov_png(Image.fromarray(ticks_overlay(540, 950, 12 + int(14 * u), 300, 350, u * 1.4)))

    # --- S5 roll: the last run along the table line
    elif hero == 'coin_roll':
        x = 180 + 720 * sm(u)
        ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.line([120, 1120, 1020, 1120], fill=INK + (120,), width=5)
        d.line([120, 1120, x + 60, 1120], fill=RED + (215,), width=9)
        ov_png(ov)
        out.append(('mech', sp['coin_roll'], int(x), 1040))
        streaks = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        ds = ImageDraw.Draw(streaks)
        for k in range(4):
            ds.line([x - 150 - k * 60, 1010 + k * 16, x - 60 - k * 60, 1010 + k * 16],
                    fill=INK + (110 - k * 22,), width=5)
        ov_png(streaks)

    # --- S6 stillness: hum highest, one red ring breathes
    elif hero == 'coin_hum':
        rot = sp['coin_wobble'].rotate(-62, resample=Image.BICUBIC, expand=True)
        out.append(('mech', np.asarray(rot), 540, 1000))
        r = int(368 + 10 * math.sin(u * 6.0))
        ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.arc([540 - r, 1000 - r, 540 + r, 1000 + r], -215, 35, fill=RED + (165,), width=8)
        ov_png(ov)

    # --- S7 payoff: impact ring, then the death
    elif hero == 'coin_impact':
        out.append(('mech', sp['coin_rest'], 540, 1060))
        t = sm(u / 0.28)
        if t < 1.0:
            ov = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            r = int(180 + 700 * t)
            if r < 880:
                d.ellipse([540 - r, 1060 - r // 2, 540 + r, 1060 + r // 2],
                          outline=RED + (int(230 * (1 - t)),), width=14)
            for k in range(10):
                ang = math.radians(k * 36)
                r0, r1 = 150 + 620 * t, 210 + 660 * t
                d.line([540 + r0 * math.cos(ang), 1060 + r0 * 0.5 * math.sin(ang),
                        540 + r1 * math.cos(ang), 1060 + r1 * 0.5 * math.sin(ang)],
                       fill=RED + (int(200 * (1 - t)),), width=9)
            ov_png(ov)

    # --- S8 seal: drawer closes + stamp + wax seal
    elif hero == 'wax_seal':
        t_close = sm(u / 0.145)
        dy = int(t_close * 980)
        out.append(('props', sp['drawer'], 540, 1290 + dy))
        if u < 0.145:
            out.append(('mech', sp['coin_rest'], 540, 1150 + dy))
        t_stamp = 0.0
        if u >= 0.20:
            t_stamp = sm((u - 0.20) / 0.12)
        if t_stamp > 0:
            s = 1.35 - 0.35 * min(1.0, (u - 0.20) / 0.03)
            seal = sp['wax_seal']
            nw = int(seal.size[0] * s / sp['seal_scale'])
            im = seal.resize((nw, int(seal.size[1] * s / sp['seal_scale'])), Image.LANCZOS)
            out.append(('mech', np.asarray(im), 540, 900))
    return out


# ---------- type (blocks only — letters NEVER animate) ----------
def fit_size(text, font_file, box_w, want):
    draw = ImageDraw.Draw(Image.new('RGB', (8, 8)))
    size = int(want)
    while size > 22:
        f = ImageFont.truetype(os.path.join(TL.FONT_DIR, font_file), size)
        if draw.textlength(TL.arrows(text), font=f) <= box_w - 56:
            return size
        size -= 3
    return size


def cache_type_chips(scene):
    chips = []
    for L in scene.get('type', []):
        x, y, w, h = [int(v) for v in L['box']]
        size = fit_size(L['text'], L['font'], w, L['size_px'])
        chip = TL.tag(TL.arrows(L['text']), w, h, L['font'], size,
                      ink=TL._ink({'kind': 'type', 'fill': L.get('fill', '#3A2818')}),
                      bg=tuple(L.get('bg', (244, 236, 214, 232))),
                      border_px=int(L.get('border_px', 3))).astype('f4')
        u_in = L.get('in', {}).get('u', 0.1)
        dur = max(1e-3, L.get('in', {}).get('dur', 0.25))
        chips.append((chip, x, y, u_in, dur))
    return chips


def type_overlay(chips, u, W, H):
    lay = np.zeros((H, W, 4), 'f4')
    for chip, x, y, u_in, dur in chips:
        a = sm((u - u_in) / dur)
        if a <= 0.003:
            continue
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(W, x + chip.shape[1]), min(H, y + chip.shape[0])
        if x1 <= x0 or y1 <= y0:
            continue
        sub = chip[y0 - y:y1 - y, x0 - x:x1 - x]
        al = (sub[..., 3:4] / 255.0) * a
        lay[y0:y1, x0:x1, :3] = lay[y0:y1, x0:x1, :3] * (1 - al) + sub[..., :3] * al
        lay[y0:y1, x0:x1, 3:4] = lay[y0:y1, x0:x1, 3:4] * (1 - al) + sub[..., 3:4] * a
    return lay


# ---------- main render ----------
def run(spec_path, out_dir):
    spec = json.load(open(spec_path))
    # Playbook law 1 (spec promise): these metadata keys are read, not decorative.
    archetype = spec.get('archetype')
    if archetype != 'field_journal_cinema':
        raise ValueError('spec archetype must be field_journal_cinema, got %r' % (archetype,))
    print('spec-promise: short_version=%s archetype=%s' % (spec.get('short_version'), archetype))
    W, H = spec['size']
    fps = spec.get('fps', 30)
    os.makedirs(out_dir, exist_ok=True)
    rng = np.random.default_rng(spec.get('seed', 0))
    xs = np.arange(W, dtype='f4') / (W / 2) - 1.0
    ys = np.arange(H, dtype='f4') / (H / 2) - 1.0
    rad = np.sqrt(xs[None, :] ** 2 + ys[:, None] ** 2).astype('f4')
    vig = np.clip(1.0 - 0.32 * np.clip(rad - 0.55, 0, 1) ** 1.6, 0, 1)[..., None].astype('f4')
    noise = np.empty((4, H, W, 1), 'f4')
    for k in range(4):
        noise[k, ..., 0] = rng.standard_normal((H, W), 'f4') * np.float32(2.1)

    plate = plate_canvas(W, H)
    sp = {
        'drawer': load_sprite('drawer_open.png', 1000),
        'velvet': load_sprite('velvet_bed.png', 760),
        'coin_spin': load_sprite('coin_spin.png', 500),
        'coin_wobble': load_sprite('coin_wobble.png', 500),
        'coin_roll': load_sprite('coin_roll.png', 400),
        'coin_rest': load_sprite('coin_rest.png', 500),
        'wax_seal': load_sprite('wax_seal.png', 420),
        'seal_scale': 1.0,
    }
    chips = {sc['id']: cache_type_chips(sc) for sc in spec['scenes']}
    fi = 0
    import time
    t0 = time.time()
    for scene in spec['scenes']:
        n = int(round(scene['dur_s'] * fps))
        for i in range(n):
            u = i / max(1, n - 1)
            zoom, xoff_w, _ = cam_state(u, n, scene, fps)
            xoff = -xoff_w * W  # camera right = content left

            frame = np.zeros((H, W, 3), 'f4')
            # PLATE (depth 0.85)
            pw, ph = plate.size
            nw, nh = int(pw * zoom), int(ph * zoom)
            pim = plate.resize((nw, nh), Image.LANCZOS) if (nw, nh) != (pw, ph) else plate
            px = (W - nw) // 2 + int(xoff * DEPTH['plate'])
            py = (H - nh) // 2
            region_over(frame, np.asarray(pim.convert('RGBA')), px, py)

            # scene art (props/mech at their depths)
            for lname, img, cx, cy in scene_art(sc=scene, u=u, sp=sp, zoom=zoom, xoff=xoff):
                layer_paste(frame, img, cx, cy, int(xoff * DEPTH[lname]), zoom)

            # TYPE (depth 1.35)
            tl = type_overlay(chips[scene['id']], u, W, H)
            if tl[..., 3].max() > 0:
                region_over(frame, rgba(tl), int(xoff * DEPTH['type']), 0)

            # GRADE: vignette + seeded grain (ONE pass; look_pass_ffmpeg adds film grade)
            frame *= vig
            frame += noise[fi % 4]
            np.clip(frame, 0, 255, out=frame)
            Image.fromarray(frame.astype('u1')).save(os.path.join(out_dir, 'f%04d.png' % fi))
            if fi % 60 == 0:
                print(f"frame {fi} ({scene['id']} {i}/{n}) {time.time() - t0:.0f}s", flush=True)
            fi += 1
    print(f'done {fi} frames {time.time() - t0:.0f}s')


if __name__ == '__main__':
    run(*sys.argv[1:3])
