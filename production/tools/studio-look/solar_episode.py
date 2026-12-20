import os as _os
D4SLICE = _os.environ.get('STUDIO_D4_SLICE', '/home/user/d4-slice')
#!/usr/bin/env python3
"""solar_episode.py — v2 PARTS+ASSEMBLY "How a Solar Panel Works" episode (72 s / 2160 f @ 30).

v2 rebuild per owner direction 2026-12-17: every visual is a generated part from the
28-piece library (AF-008..037, production/asset-foundry/solar/parts/); the panel ASSEMBLES
from its parts (S3), then the story dives into silicon and walks the electron path.
Shot table + type tags stay locked to docs/SOLAR-EPISODE-SCRIPT-VO-GRID.md — VO-free
structural picture; owner narration re-locks later (-c:a copy, audio never processed).
Pure functions of frame index — deterministic. Usage: python3 solar_episode.py <out-dir> [--probe]
(v1 generator preserved at git 5c45442; v1 deliverable sha b1ed1234c0bb533a…)
"""
import json, math, os, sys, time
import numpy as np
from PIL import Image
from d4_slice import paper_plate, parallax, over, shadow_of
from camera_demo import tilted_card
from solar_demo import tag

W, H, F, SEED = 1920, 1080, 30, 1914
AF = '/home/user/curiosity-explained-studio/production/asset-foundry/solar/'
P = AF + 'parts/'


def sm(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def key_paper(img, tol=26):
    """Key a paper-background plate to RGBA: paper (~corner median) -> transparent."""
    a = np.asarray(img.convert('RGB'), 'f4')
    corner = np.median(np.concatenate([
        a[:12, :12].reshape(-1, 3), a[:12, -12:].reshape(-1, 3),
        a[-12:, :12].reshape(-1, 3), a[-12:, -12:].reshape(-1, 3)]), axis=0)
    dist = np.sqrt(((a - corner) ** 2).sum(-1))
    alpha = np.clip((dist - tol) / 6.0, 0, 1) * 255
    alpha[alpha < 76] = 0.0  # hard cut: kill cream-texture ghosts
    out = np.dstack([a, alpha])
    ys, xs = np.where(alpha > 24)
    if len(ys):
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        out = out[y0:y1, x0:x1]
    return Image.fromarray(np.clip(out, 0, 255).astype('u1'))


def paste(card, spr, cx, cy, a=1.0):
    """Alpha-over sprite (RGBA f4/u1) onto card canvas, centred at (cx, cy)."""
    if a <= 0.003:
        return
    s = np.asarray(spr, 'f4')
    sh, sw = s.shape[:2]
    x0, y0 = int(round(cx - sw / 2)), int(round(cy - sh / 2))
    x1, y1 = x0 + sw, y0 + sh
    sx0, sy0 = max(0, -x0), max(0, -y0)
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0:
        return
    src = s[sy0:sy0 + (y1 - y0), sx0:sx0 + (x1 - x0)]
    reg = card[y0:y1, x0:x1]
    al = (src[..., 3:4] / 255.0) * a
    reg[..., :3] = reg[..., :3] * (1 - al) + src[..., :3] * al
    reg[..., 3:4] = reg[..., 3:4] * (1 - al) + 255.0 * al


def glow(card, cx, cy, r, strength, color):
    y0, y1 = max(0, cy - r), min(H, cy + r)
    x0, x1 = max(0, cx - r), min(W, cx + r)
    if y1 <= y0 or x1 <= x0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1]
    d2 = (yy - cy) ** 2 + (xx - cx) ** 2
    m = np.clip(1 - d2 / float(r * r), 0, 1) ** 2 * strength
    reg = card[y0:y1, x0:x1]
    reg[..., :3] = reg[..., :3] * (1 - m[..., None]) + np.array(color, 'f4') * m[..., None]
    reg[..., 3] = np.maximum(reg[..., 3], m * 255)


def main(out_dir, probe=False):
    os.makedirs(out_dir, exist_ok=True)

    def part(f, h_frac, tol=26):
        src = f if os.path.isabs(f) else P + f
        im = key_paper(Image.open(src), tol)
        h = int(H * h_frac)
        w = max(4, int(h * im.size[0] / max(1, im.size[1])))
        return np.asarray(im.resize((w, h), Image.BICUBIC), 'f4')

    # ---- 28-part library at placement sizes (h = fraction of frame height) ----
    pr = {}
    pr['hero'] = part('assembled-panel-hero.png', 0.60)
    pr['glass'] = part('tempered-glass.png', 0.42, tol=10)
    pr['eva'] = part('eva-encapsulant.png', 0.34, tol=8)
    pr['wafer'] = part('silicon-wafer.png', 0.38)
    pr['busbars'] = part('silver-busbar-grid.png', 0.36)
    pr['backsheet'] = part('backsheet.png', 0.38, tol=10)
    pr['frame'] = part('aluminum-frame.png', 0.52)
    pr['ingot'] = part('silicon-ingot.png', 0.34)
    pr['lattice'] = part('silicon-lattice.png', 0.72)
    pr['ntype'] = part('ntype-slab.png', 0.46)
    pr['ptype'] = part('ptype-slab.png', 0.46)
    pr['junction'] = part('pn-junction.png', 0.58)
    pr['pair'] = part('electron-hole-pair.png', 0.74)
    pr['photon'] = part('photon.png', 0.16, tol=14)
    pr['electron'] = part('electron.png', 0.10, tol=14)
    pr['heat'] = part('heat-phonon.png', 0.36)
    pr['jbox'] = part('junction-box.png', 0.42)
    pr['mc4'] = part('dc-cable-mc4.png', 0.36)
    pr['wire'] = part('copper-wire-flow.png', 0.62)
    pr['invint'] = part('inverter-internals.png', 0.56)
    pr['sine'] = part('ac-sine-wave.png', 0.30, tol=12)
    pr['battery'] = part('battery.png', 0.30)
    pr['ctrl'] = part('charge-controller.png', 0.32)
    pr['meter'] = part('breaker-meter.png', 0.36)
    pr['pole'] = part('transformer-pole.png', 0.40)
    pr['roof'] = part('roof-mount.png', 0.34)
    pr['bulb'] = part('led-bulb.png', 0.26, tol=12)
    pr['multi'] = part('multimeter.png', 0.26)
    pr['sunspec'] = part('sun-spectrum.png', 0.52, tol=12)

    sunearth = Image.open(AF + 'sun-earth-plate.png').convert('RGBA').resize((W, H), Image.BICUBIC)
    hero_pil = Image.open(P + 'assembled-panel-hero.png').convert('RGBA')
    hh0 = int(H * 0.60)
    hero_pil = hero_pil.resize((int(hh0 * hero_pil.size[0] / hero_pil.size[1]), hh0), Image.BICUBIC)
    house = part(AF + 'house-bulb-vignette.png', 0.72) if os.path.exists(AF + 'house-bulb-vignette.png') else None
    plate_rgba = np.dstack([paper_plate(), np.full((H, W), 255, 'f4')])
    plate = Image.fromarray(np.clip(plate_rgba, 0, 255).astype('u1'))
    desk = Image.fromarray(np.asarray(
        Image.open((D4SLICE + '/desk-fg.png')).convert('RGBA').resize((W, 220), Image.BICUBIC), 'f4')) \
        if os.path.exists((D4SLICE + '/desk-fg.png')) else None

    T = lambda txt, w, h, f, s: tag(txt, w, h, f, s)
    t_title = T('HOW A SOLAR PANEL WORKS', 1080, 130, 'LilitaOne-Regular.ttf', 62)
    t_glass = T('GLASS COVER', 380, 84, 'Manrope.ttf', 40)
    t_silic = T('SILICON CELLS', 420, 84, 'Manrope.ttf', 40)
    t_elec = T('ELECTRONS -> CURRENT', 560, 84, 'Manrope.ttf', 40)
    t_cables = T('DC OUT -> INVERTER', 560, 84, 'Manrope.ttf', 40)
    t_ac = T('DC -> AC FOR YOUR HOME', 620, 84, 'Manrope.ttf', 40)
    t_cap = T('PHOTONS KNOCK ELECTRONS LOOSE - THE CURRENT FLOWS', 1160, 96, 'Manrope.ttf', 40)
    t_phot = T('ONE PHOTON -> ONE LOOSE ELECTRON', 760, 84, 'Manrope.ttf', 40)
    t_flow = T('THE FLOW IS DIRECT CURRENT', 720, 84, 'Manrope.ttf', 40)
    t_home = T('FROM A BULB TO A CITY BLOCK', 720, 84, 'Manrope.ttf', 40)
    t_still = T('NO MOVING PARTS. JUST PHYSICS.', 860, 96, 'Manrope.ttf', 42)
    t_grown = T('GROWN -> SLICED -> DOPED', 620, 84, 'Manrope.ttf', 40)
    t_end = T('CURIOSITY EXPLAINED', 720, 110, 'LilitaOne-Regular.ttf', 52)

    # ---- shot table: (name, frames) locked to the VO grid ----
    shots = [
        ('sun-earth', 132), ('title-enter', 114), ('assembly', 150),
        ('callout-glass', 126), ('callout-silicon', 126), ('tilt-breath', 132),
        ('zoom-through', 126), ('photon-strike', 132), ('current-caption', 114),
        ('callout-cables', 126), ('flow-arrows', 138), ('inverter', 126),
        ('house', 114), ('stillness', 126), ('breathing-motes', 132),
        ('eflow-recap', 144), ('endcard', 102),
    ]
    total = sum(n for _, n in shots)
    assert total == 2160, total

    # exploded stack order bottom->top: backsheet, eva, wafer(+busbars), eva, glass; frame around
    STACK = [('backsheet', -0.115), ('eva', -0.058), ('wafer', 0.0), ('eva', 0.058), ('glass', 0.115)]

    def stack_card(card, explode, alphas=None, busbar=True):
        cx, cy = int(W * 0.50), int(H * 0.50)
        for k, (nm, off) in enumerate(STACK):
            a = 1.0 if alphas is None else alphas.get(nm if nm != 'eva' else 'eva', 1.0)
            paste(card, pr[nm], cx, int(cy + off * H * explode), a)
            if nm == 'wafer' and busbar:
                paste(card, pr['busbars'], cx, int(cy + off * H * explode), a * 0.95)

    def render(kind, i, n):
        u = i / max(1, n - 1)
        tt = i / F
        dx = 0.004 * W * math.sin(tt * 0.11 + SEED)
        dy = 0.003 * H * math.sin(tt * 0.083 + 2 * SEED)
        cam_s, cam_x, tilt = 1.08, 0.0, 0.25
        card_a = 1.0
        tags, motes, arrows, breath, flash = [], False, False, 0.0, None
        src = 'hero'
        if kind == 'sun-earth':
            e = sm(u)
            cam_s, cam_x = 1.02 + 0.08 * e, -0.3 + 0.6 * e
            src = 'sunearth'
        elif kind == 'title-enter':
            e = sm(u)
            tilt = (1.0 - e) * 0.9 + 0.12
            cam_s, cam_x = 1.04 + 0.08 * e, -1.2 + 1.8 * e
            tags.append((t_title, 420, 96, sm((u - 0.12) / 0.3)))
        elif kind == 'assembly':
            e = sm(u)
            cam_s, cam_x = 1.05 + 0.12 * e, -0.5 + 1.0 * e
            src = 'assembly'
        elif kind == 'callout-glass':
            cam_s = 1.25 + 0.04 * u
            cam_x = 0.8 - 1.0 * u
            src = 'exploded'
            tags.append((t_glass, 360, 250, sm((u - 0.08) / 0.16)))
        elif kind == 'callout-silicon':
            cam_s = 1.29 + 0.03 * u
            cam_x = -0.2 + 1.0 * u
            src = 'exploded-si'
            tags.append((t_glass, 360, 250, 1.0))
            tags.append((t_silic, 330, 520, sm((u - 0.08) / 0.16)))
            tags.append((t_grown, 300, 620, sm((u - 0.30) / 0.2)))
        elif kind == 'tilt-breath':
            cam_s = 1.32 + 0.02 * u
            cam_x = 0.8 - 1.2 * u
            breath = 0.004 * math.sin(2 * math.pi * 2.2 * tt)
            src = 'lattice'
            tags.append((t_silic, 330, 520, 1.0 - sm((u - 0.8) / 0.2)))
            motes = True
        elif kind == 'zoom-through':
            e = sm(u)
            cam_s = 1.34 + 1.15 * e
            cam_x = -0.4 + 0.7 * e
            src = 'zoomthrough'
        elif kind == 'photon-strike':
            e = sm(u)
            cam_s, cam_x = 1.06 + 0.10 * e, -0.3 + 0.5 * e
            src = 'pair'
            tags.append((t_phot, 380, 840, sm((u - 0.10) / 0.18)))
        elif kind == 'current-caption':
            cam_s = 1.16 - 0.04 * u
            cam_x = 0.2 - 0.5 * u
            src = 'pair2'
            tags.append((t_cap, 330, 850, sm((u - 0.08) / 0.16)))
        elif kind == 'callout-cables':
            e = sm(u)
            cam_s, cam_x = 1.14 + 0.10 * e, 1.0 - 1.8 * e   # counter-cut: reverse drift
            src = 'cables'
            tags.append((t_cables, 1150, 640, sm((u - 0.10) / 0.16)))
        elif kind == 'flow-arrows':
            cam_s = 1.24 + 0.05 * u
            cam_x = -0.8 + 1.4 * u
            src = 'wire'
            arrows = True
            tags.append((t_flow, 330, 850, sm((u - 0.12) / 0.18)))
        elif kind == 'inverter':
            e = sm(u)
            cam_s, cam_x = 1.08 + 0.08 * e, -0.4 + 0.7 * e
            src = 'inv'
            tags.append((t_ac, 330, 860, sm((u - 0.10) / 0.18)))
        elif kind == 'house':
            e = sm(u)
            cam_s, cam_x = 1.06 + 0.10 * e, 0.3 - 0.6 * e
            src = 'house'
            tags.append((t_home, 330, 860, sm((u - 0.10) / 0.18)))
        elif kind == 'stillness':
            e = sm(u)
            cam_s = 1.30 - 0.22 * e          # settle back
            cam_x = -0.3 + 0.3 * e           # rest at 0
            tilt = 0.12 + 0.10 * e
            src = 'still'
            tags.append((t_still, 300, 820, sm((u - 0.15) / 0.2)))
        elif kind == 'breathing-motes':
            cam_s = 1.08 + 0.004 * math.sin(2 * math.pi * 2.2 * tt)
            cam_x = 0.0
            src = 'still'
            motes = True
            tags.append((t_still, 300, 820, 1.0 - sm((u - 0.75) / 0.25)))
        elif kind == 'eflow-recap':
            seg = min(2, i * 3 // n)         # 3 sub-cuts
            vi = (i - seg * (n // 3)) / max(1, n // 3 - 1)
            speeds = [1.5, 1.2, 1.5]         # entry = 0.8x previous exit at seams
            cam_x = [-1.5 + speeds[0] * 2 * sm(vi), -0.9 + speeds[1] * 2 * sm(vi), -1.5 + speeds[2] * 2 * sm(vi)][seg]
            cam_s = [1.10, 1.14, 1.10][seg]
            src = ('recap0', 'recap1', 'recap2')[seg]
        elif kind == 'endcard':
            e = sm(u)
            cam_s = 1.06 + 0.03 * e
            cam_x = 0.0
            src = 'still'
            tags.append((t_end, 600, 120, sm((u - 0.10) / 0.3)))
        cam_s *= (1.0 + breath)
        s_p, x_p = parallax(cam_s, cam_x, 1.0)
        s_c, x_c = parallax(cam_s, cam_x, 1.25)
        s_f, x_f = parallax(cam_s, cam_x, 1.6)

        pl_src = sunearth if src == 'sunearth' else plate
        pl = np.asarray(pl_src.transform((W, H), Image.AFFINE,
            (1 / s_p, 0, W / 2 - W / (2 * s_p) - x_p / 100 * W + dx / 30, 0,
             1 / s_p, H / 2 - H / (2 * s_p) - dy * 0.8 / 3), Image.BICUBIC), 'f4')

        card = np.zeros((H, W, 4), 'f4')
        if src == 'hero':
            hc = np.zeros((H, W, 4), 'f4')
            hy0, hx0 = (H - hero_pil.size[1]) // 2 - 20, (W - hero_pil.size[0]) // 2 + 30
            hc[hy0:hy0 + hero_pil.size[1], hx0:hx0 + hero_pil.size[0]] = np.asarray(tilted_card(hero_pil, tilt), 'f4')
            card = hc
        elif src == 'sunearth':
            for k in range(3):
                t = (u * 1.15 + k * 0.33) % 1.0
                px = int(W * (0.18 + 0.52 * t))
                py = int(H * (0.16 + 0.36 * t) + 40 * math.sin(k * 2.0 + t * 3))
                paste(card, pr['photon'], px, py, 0.9)
        elif src == 'assembly':
            # staggered fly-in -> hold at slab gaps -> converge -> snap to hero
            cvg = sm((u - 0.72) / 0.10)
            for k, (nm, off) in enumerate(STACK):
                u_k = 0.04 + 0.085 * k
                m = sm((u - u_k) / 0.34)
                a = min(1.0, max(0.0, (u - u_k) / 0.10))
                ex = (0.35 + 0.65 * (1.0 - m)) * (1.0 - cvg)
                yoff = off * H * ex
                xoff = (k - 2) * 26 * (1.0 - m)
                paste(card, pr[nm], int(W * 0.50 + xoff), int(H * 0.50 + yoff), a)
                if nm == 'wafer':
                    paste(card, pr['busbars'], int(W * 0.50 + xoff), int(H * 0.50 + yoff), a * 0.95)
            fm = sm((u - 0.50) / 0.26)
            fr = np.asarray(Image.fromarray(np.clip(pr['frame'], 0, 255).astype('u1')).resize(
                (int(pr['frame'].shape[1] * 0.72), int(pr['frame'].shape[0] * 0.72)), Image.BICUBIC), 'f4')
            paste(card, fr, int(W * 0.70 + 340 * (1 - fm)), int(H * 0.30), min(1.0, max(0.0, (u - 0.50) / 0.10)))
            # snap: crossfade to assembled hero
            snap = sm((u - 0.84) / 0.08)
            if snap > 0:
                for k, (nm, off) in enumerate(STACK):
                    paste(card, pr[nm], int(W * 0.50), int(H * 0.50), 1.0 - snap)
                paste(card, pr['busbars'], int(W * 0.50), int(H * 0.50), (1.0 - snap) * 0.95)
                paste(card, fr, int(W * 0.70), int(H * 0.30), 1.0 - snap)
                paste(card, pr['hero'], int(W * 0.50), int(H * 0.50), snap)
            if 0.82 <= u <= 0.94:
                flash = (u, 0.85, 0.94)
        elif src == 'exploded' or src == 'exploded-si':
            al = {'backsheet': 0.30, 'eva': 0.30, 'wafer': 0.30, 'glass': 0.30}
            hi = 'glass' if src == 'exploded' else 'wafer'
            al[hi] = 1.0
            if src == 'exploded-si':
                al['glass'] = 0.45
            stack_card(card, 1.0, alphas=al, busbar=(hi == 'wafer'))
            if src == 'exploded-si':
                paste(card, pr['ingot'], int(W * 0.78), int(H * 0.60), 1.0)
        elif src == 'lattice':
            paste(card, pr['lattice'], int(W * 0.50), int(H * 0.50), 1.0)
        elif src == 'zoomthrough':
            hero_a = max(0.0, 1.0 - 2.2 * max(0.0, u - 0.38))
            paste(card, pr['hero'], int(W * 0.50), int(H * 0.50), hero_a)
            join = sm((u - 0.42) / 0.26)
            below = np.zeros((H, W, 4), 'f4')
            paste(below, pr['ntype'], int(W * (0.30 + 0.12 * join)), int(H * 0.50), join)
            paste(below, pr['ptype'], int(W * (0.70 - 0.12 * join)), int(H * 0.50), join)
            dive = sm((u - 0.62) / 0.26)
            if dive > 0:
                paste(below, pr['junction'], int(W * 0.50), int(H * 0.50), dive)
            bmask = np.clip(1.0 - card[..., 3:4] / 255.0, 0, 1)
            card[..., :3] = card[..., :3] * (1 - bmask) + below[..., :3] * bmask
            card[..., 3:4] = np.maximum(card[..., 3:4], below[..., 3:4])
        elif src in ('pair', 'pair2'):
            paste(card, pr['pair'], int(W * 0.50), int(H * 0.50), 1.0)
            if src == 'pair2':
                paste(card, pr['heat'], int(W * 0.22), int(H * 0.42), 0.85)
                # electron sprite drifts out along the baked trail direction
                dr = sm(u)
                paste(card, pr['electron'], int(W * (0.58 + 0.30 * dr)), int(H * (0.42 - 0.20 * dr)), 1.0 - 0.4 * dr)
        elif src == 'cables':
            paste(card, pr['jbox'], int(W * 0.32), int(H * 0.52), 1.0)
            paste(card, pr['mc4'], int(W * 0.72), int(H * 0.52), 1.0)
            paste(card, pr['battery'], int(W * 0.10), int(H * 0.80), 0.85)
            paste(card, pr['ctrl'], int(W * 0.90), int(H * 0.24), 0.85)
            ph = (tt * 0.22) % 1.0
            for k in range(7):
                ex = int(W * (0.38 + 0.28 * ((k / 7.0 + ph) % 1.0)))
                paste(card, pr['electron'], ex, int(H * 0.52), 0.9)
        elif src == 'wire':
            paste(card, pr['wire'], int(W * 0.50), int(H * 0.50), 1.0)
            paste(card, pr['multi'], int(W * 0.88), int(H * 0.72), 0.9)
        elif src == 'inv':
            paste(card, pr['invint'], int(W * 0.50), int(H * 0.50), 1.0)
            paste(card, pr['sine'], int(W * 0.80), int(H * 0.20), 0.95)
            paste(card, pr['battery'], int(W * 0.12), int(H * 0.78), 0.8)
            paste(card, pr['ctrl'], int(W * 0.88), int(H * 0.78), 0.8)
            # stage spotlight sweep L->R across the internals (two passes)
            sweep = (u * 2.0) % 1.0
            bx = int(W * (0.16 + 0.68 * sweep))
            band = np.zeros((H, W, 4), 'f4')
            for ox in range(-70, 71):
                x = bx + ox
                if 0 <= x < W:
                    a = (1 - abs(ox) / 70.0) ** 2 * 0.16
                    band[:, x, :3] = 255.0
                    band[:, x, 3] = a * 255
            reg = card
            al = band[..., 3:4] / 255.0
            reg[..., :3] = reg[..., :3] * (1 - al) + 255.0 * al
        elif src == 'house':
            if house is not None:
                paste(card, house, int(W * 0.46), int(H * 0.52), 1.0)
            paste(card, pr['bulb'], int(W * 0.80), int(H * 0.30), 1.0)
            glow(card, int(W * 0.80), int(H * 0.30), int(H * 0.22), 0.20, (255, 244, 200))
            paste(card, pr['meter'], int(W * 0.12), int(H * 0.30), 0.9)
        elif src == 'still':
            paste(card, pr['hero'], int(W * 0.50), int(H * 0.50), 1.0)
            paste(card, pr['pole'], int(W * 0.12), int(H * 0.34), 0.85)
            paste(card, pr['roof'], int(W * 0.88), int(H * 0.72), 0.85)
            paste(card, pr['meter'], int(W * 0.14), int(H * 0.74), 0.7)
        elif src == 'recap0':
            paste(card, pr['pair'], int(W * 0.50), int(H * 0.50), 1.0)
        elif src == 'recap1':
            paste(card, pr['wire'], int(W * 0.50), int(H * 0.50), 1.0)
        elif src == 'recap2':
            paste(card, pr['invint'], int(W * 0.50), int(H * 0.50), 1.0)

        if flash is not None:
            fu, f0, f1 = flash
            fa = max(0.0, 1 - abs(fu - (f0 + f1) / 2) / ((f1 - f0) / 2))
            if fa > 0:
                glow(card, int(W * 0.50), int(H * 0.50), int(H * 0.24), 0.32 * fa, (255, 252, 240))

        if motes:
            for k in range(14):
                mx = int(W * (0.25 + 0.5 * ((k * 0.37 + tt * 0.05) % 1.0)))
                my = int(H * (0.52 + 0.13 * math.sin(k * 2.1 + tt * (1.2 + 0.13 * k))))
                if 2 <= mx < W - 2 and 2 <= my < H - 2:
                    r = 3 + int(2 * abs(math.sin(k + tt * 2)))
                    yy, xx = np.mgrid[my - r:my + r + 1, mx - r:mx + r + 1]
                    m = ((yy - my) ** 2 + (xx - mx) ** 2) <= r * r
                    reg = card[my - r:my + r + 1, mx - r:mx + r + 1]
                    reg[..., 3] = np.maximum(reg[..., 3], m * 200)
                    reg[..., 0] = np.where(m, 250, reg[..., 0])
                    reg[..., 1] = np.where(m, 240, reg[..., 1])
                    reg[..., 2] = np.where(m, 200, reg[..., 2])
        if arrows:
            phase = (tt * 0.35) % 1.0
            for k in range(6):
                ax = int(W * 0.50 - 320 + k * 110 + phase * 60)
                ay = int(H * 0.52 + 40)
                for w2 in range(46):
                    xx = ax + w2
                    if 0 < xx < W:
                        card[ay:ay + 3, xx:xx + 2, :3] = (150, 60, 40)
                        card[ay:ay + 3, xx:xx + 2, 3] = 235
                for hh2 in range(12):
                    if 0 < ax + 46 + hh2 // 2 < W:
                        card[ay - hh2:ay - hh2 + 2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, :3] = (150, 60, 40)
                        card[ay - hh2:ay - hh2 + 2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, 3] = 235
                        card[ay + 3 + hh2:ay + 5 + hh2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, :3] = (150, 60, 40)
                        card[ay + 3 + hh2:ay + 5 + hh2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, 3] = 235

        if card_a <= 0.0:
            card[:] = 0.0
        elif card_a < 1.0:
            card[..., 3] *= card_a

        cardw = np.asarray(Image.fromarray(np.clip(card, 0, 255).astype('u1')).transform(
            (W, H), Image.AFFINE,
            (1 / s_c, 0, W / 2 - W / (2 * s_c) - x_c / 100 * W + dx / 20, 0,
             1 / s_c, H / 2 - H / (2 * s_c) - dy * 1.2 / 3), Image.BICUBIC), 'f4')
        sh, off = shadow_of(cardw[..., 3])
        shf = np.zeros((H, W, 4), 'f4')
        shf[off[1]:, off[0]:] = sh[:H - off[1], :W - off[0]]
        frame = over(shf, pl[..., :3])
        frame = over(cardw, frame)
        for tg, px, py, a in tags:
            if a <= 0:
                continue
            t = np.zeros((H, W, 4), 'f4')
            th, tw = tg.shape[:2]
            py2 = min(py, H - th - 4)
            t[py2:py2 + th, px:px + tw] = tg * a
            tw2 = np.asarray(Image.fromarray(np.clip(t, 0, 255).astype('u1')).transform(
                (W, H), Image.AFFINE,
                (1 / s_c, 0, W / 2 - W / (2 * s_c) - x_c / 100 * W, 0,
                 1 / s_c, H / 2 - H / (2 * s_c) - dy * 1.2 / 3), Image.BICUBIC), 'f4')
            frame = over(tw2, frame)
        if desk is not None:
            fgw = np.asarray(desk.transform((W, H), Image.AFFINE,
                (1 / s_f, 0, W / 2 - W / (2 * s_f) - x_f / 100 * W, 0, 1, 0), Image.BICUBIC), 'f4')
            fg = np.zeros((H, W, 4), 'f4')
            fg[H - 150:] = fgw[:150]
            frame = over(fg, frame)
        return frame

    # probe indices: one mid-frame per key shot (+ assembly snap + S1/S2)
    PROBES = [66, 189, 321, 374, 500, 620, 830, 870, 972, 1120, 1250, 1373, 1500, 1650, 1800, 2109]
    outs, tlog, fidx = [], [], 0
    t0_all = time.time()
    for kind, n in shots:
        for i in range(n):
            if probe and fidx not in PROBES:
                fidx += 1
                continue
            t0 = time.time()
            frame = render(kind, i, n)
            p = f'{out_dir}/f{fidx:04d}.png'
            Image.fromarray(np.clip(frame, 0, 255).astype('u1')).save(p)
            outs.append(p)
            tlog.append(round(time.time() - t0, 3))
            fidx += 1
            if fidx % 120 == 0:
                print(f'  {fidx}/2160 ({kind}) {tlog[-1]}s/f', flush=True)
    json.dump({'frames': len(outs), 'fps': F, 'shots': shots, 'probe': probe,
               'mean_s_per_frame': round(float(np.mean(tlog)), 3) if tlog else 0,
               'wall_s': round(time.time() - t0_all, 1)},
              open(f'{out_dir}/episode-result.json', 'w'))
    print('done', len(outs), 'frames')


if __name__ == '__main__':
    main(sys.argv[1], probe='--probe' in sys.argv)
