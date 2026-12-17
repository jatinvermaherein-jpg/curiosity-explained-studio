#!/usr/bin/env python3
"""solar_episode.py — FULL "How a Solar Panel Works" episode compositor (72 s / 2160 f @ 30).
Picture cut to the VO timing grid (docs/SOLAR-EPISODE-SCRIPT-VO-GRID.md) — VO-free
structural demo; owner narration drops in via the re-lock protocol later.
Pure functions of frame index — deterministic. Usage: python3 solar_episode.py <out-dir>
"""
import json, math, os, sys, time
import numpy as np
from PIL import Image
from d4_slice import paper_plate, parallax, over, shadow_of
from camera_demo import tilted_card
from solar_demo import tag

W, H, F, SEED = 1920, 1080, 30, 1914
AF = '/home/user/curiosity-explained-studio/production/asset-foundry/solar/'
EFR = '/home/user/curiosity-explained-studio/experiments/d4-slice/eframes/'


def sm(u):  # smoothstep
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def key_paper(img, tol=26):
    """Key a paper-background plate to RGBA: paper (~corner median) -> transparent."""
    a = np.asarray(img.convert('RGB'), 'f4')
    h, w = a.shape[:2]
    corner = np.median(np.concatenate([
        a[:12, :12].reshape(-1, 3), a[:12, -12:].reshape(-1, 3),
        a[-12:, :12].reshape(-1, 3), a[-12:, -12:].reshape(-1, 3)]), axis=0)
    dist = np.sqrt(((a - corner) ** 2).sum(-1))
    alpha = np.clip((dist - tol) / 18.0, 0, 1) * 255
    out = np.dstack([a, alpha])
    # trim to bbox of opaque content
    ys, xs = np.where(alpha > 24)
    if len(ys):
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        out = out[y0:y1, x0:x1]
    return Image.fromarray(np.clip(out, 0, 255).astype('u1'))


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    solar = Image.open('/home/user/d4-slice/solar-card.png').convert('RGBA')
    ch = int(H * 0.52)
    cw = int(ch * solar.size[0] / solar.size[1])
    solar = solar.resize((cw, ch), Image.BICUBIC)
    inv = key_paper(Image.open(AF + 'inverter-block.png'))
    invh = int(H * 0.46)
    invw = int(invh * inv.size[0] / inv.size[1])
    inv = inv.resize((invw, invh), Image.BICUBIC)
    house = Image.open(AF + 'house-bulb-vignette.png').convert('RGBA')
    hh = int(H * 0.72)
    hw = int(hh * house.size[0] / house.size[1])
    house = house.resize((hw, hh), Image.BICUBIC)
    sunearth = Image.open(AF + 'sun-earth-plate.png').convert('RGBA').resize((W, H), Image.BICUBIC)
    efiles = sorted(f for f in os.listdir(EFR) if f.endswith('.png'))
    ef = lambda i: Image.open(EFR + efiles[min(len(efiles) - 1, max(0, i))]).convert('RGBA')
    plate_rgba = np.dstack([paper_plate(), np.full((H, W), 255, 'f4')])
    plate = Image.fromarray(np.clip(plate_rgba, 0, 255).astype('u1'))
    desk = Image.fromarray(np.asarray(
        Image.open('/home/user/d4-slice/desk-fg.png').convert('RGBA').resize((W, 220), Image.BICUBIC), 'f4')) \
        if os.path.exists('/home/user/d4-slice/desk-fg.png') else None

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
    t_end = T('CURIOSITY EXPLAINED', 720, 110, 'LilitaOne-Regular.ttf', 52)

    # ---- shot table: (name, frames) locked to the VO grid ----
    shots = [
        ('sun-earth', 132), ('title-enter', 114), ('cutaway-push', 150),
        ('callout-glass', 126), ('callout-silicon', 126), ('tilt-breath', 132),
        ('zoom-through', 126), ('photon-strike', 132), ('current-caption', 114),
        ('callout-cables', 126), ('flow-arrows', 138), ('inverter', 126),
        ('house', 114), ('stillness', 126), ('breathing-motes', 132),
        ('eflow-recap', 144), ('endcard', 102),
    ]
    total = sum(n for _, n in shots)
    assert total == 2160, total

    def render(kind, i, n):
        u = i / max(1, n - 1)
        tt = i / F
        dx = 0.004 * W * math.sin(tt * 0.11 + SEED)
        dy = 0.003 * H * math.sin(tt * 0.083 + 2 * SEED)
        cam_s, cam_x, tilt, card_a = 1.08, 0.0, 0.25, 1.0
        src, tags, motes, arrows, breath = 'solar', [], False, False, 0.0
        subcut = 0
        if kind == 'sun-earth':
            e = sm(u)
            cam_s, cam_x = 1.02 + 0.08 * e, -0.3 + 0.6 * e
            src = 'sunearth'
            card_a = 0.0
        elif kind == 'title-enter':
            e = sm(u)
            tilt = (1.0 - e) * 0.9 + 0.12
            cam_s, cam_x = 1.04 + 0.08 * e, -1.2 + 1.8 * e
            tags.append((t_title, 420, 96, sm((u - 0.12) / 0.3)))
        elif kind == 'cutaway-push':
            e = sm(u)
            cam_s, cam_x = 1.12 + 0.13 * e, -0.8 + 1.6 * e
        elif kind == 'callout-glass':
            cam_s = 1.25 + 0.04 * u
            cam_x = 0.8 - 1.0 * u
            tags.append((t_glass, 360, 250, sm((u - 0.08) / 0.16)))
        elif kind == 'callout-silicon':
            cam_s = 1.29 + 0.03 * u
            cam_x = -0.2 + 1.0 * u
            tags.append((t_glass, 360, 250, 1.0))
            tags.append((t_silic, 330, 520, sm((u - 0.08) / 0.16)))
            motes = True
        elif kind == 'tilt-breath':
            cam_s = 1.32 + 0.02 * u
            cam_x = 0.8 - 1.2 * u
            breath = 0.004 * math.sin(2 * math.pi * 2.2 * tt)
            tags.append((t_silic, 330, 520, 1.0 - sm((u - 0.8) / 0.2)))
            motes = True
        elif kind == 'zoom-through':
            e = sm(u)
            cam_s = 1.34 + 1.15 * e
            cam_x = -0.4 + 0.7 * e
            card_a = max(0.0, 1.0 - 1.5 * max(0.0, u - 0.45))
            src = 'solar-zt'   # solar card + eflow rising underneath
        elif kind == 'photon-strike':
            e = sm(u)
            cam_s, cam_x = 1.06 + 0.10 * e, -0.3 + 0.5 * e
            src = 'eflow'
            tags.append((t_phot, 380, 840, sm((u - 0.10) / 0.18)))
        elif kind == 'current-caption':
            cam_s = 1.16 - 0.04 * u
            cam_x = 0.2 - 0.5 * u
            src = 'eflow'
            tags.append((t_cap, 330, 850, sm((u - 0.08) / 0.16)))
        elif kind == 'callout-cables':
            e = sm(u)
            cam_s, cam_x = 1.14 + 0.10 * e, 1.0 - 1.8 * e   # counter-cut: reverse drift
            tags.append((t_cables, 1150, 640, sm((u - 0.10) / 0.16)))
        elif kind == 'flow-arrows':
            cam_s = 1.24 + 0.05 * u
            cam_x = -0.8 + 1.4 * u
            arrows = True
            tags.append((t_flow, 330, 850, sm((u - 0.12) / 0.18)))
        elif kind == 'inverter':
            e = sm(u)
            cam_s, cam_x = 1.08 + 0.08 * e, -0.4 + 0.7 * e
            src = 'inverter'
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
            tags.append((t_still, 300, 820, sm((u - 0.15) / 0.2)))
        elif kind == 'breathing-motes':
            cam_s = 1.08 + 0.004 * math.sin(2 * math.pi * 2.2 * tt)
            cam_x = 0.0
            motes = True
            tags.append((t_still, 300, 820, 1.0 - sm((u - 0.75) / 0.25)))
        elif kind == 'eflow-recap':
            seg = min(2, i * 3 // n)         # 3 sub-cuts
            subcut = seg
            vi = (i - seg * (n // 3)) / max(1, n // 3 - 1)
            speeds = [1.5, 1.2, 1.5]         # entry = 0.8x previous exit at seams
            cam_x = [-1.5 + speeds[0] * 2 * sm(vi), -0.9 + speeds[1] * 2 * sm(vi), -1.5 + speeds[2] * 2 * sm(vi)][seg]
            cam_s = [1.10, 1.14, 1.10][seg]
            src = 'eflow-seg'
        elif kind == 'endcard':
            e = sm(u)
            cam_s = 1.06 + 0.03 * e
            cam_x = 0.0
            tags.append((t_end, 600, 120, sm((u - 0.10) / 0.3)))
        # breathing multiplier on card scale
        cam_s *= (1.0 + breath)
        s_p, x_p = parallax(cam_s, cam_x, 1.0)
        s_c, x_c = parallax(cam_s, cam_x, 1.25)
        s_f, x_f = parallax(cam_s, cam_x, 1.6)
        pl_src = plate
        if src in ('sunearth',):
            pl_src = sunearth
        pl = np.asarray(pl_src.transform((W, H), Image.AFFINE,
            (1 / s_p, 0, W / 2 - W / (2 * s_p) - x_p / 100 * W + dx / 30, 0,
             1 / s_p, H / 2 - H / (2 * s_p) - dy * 0.8 / 3), Image.BICUBIC), 'f4')
        card = np.zeros((H, W, 4), 'f4')
        y0, x0 = (H - ch) // 2 - 30, (W - cw) // 2 + 40
        if src == 'eflow':
            pu = ((i // 2) * 2) / max(1, n - 1)     # on-twos
            if kind == 'photon-strike':
                ep = 1 + int(pu * 59)               # draw-on phase (frame 0 is blank by design)
            else:                                   # current-caption continues where S8 ended
                ep = 60 + int(pu * 44)
            s = np.asarray(ef(ep).resize((cw, ch), Image.BICUBIC), 'f4')
            card[y0:y0 + ch, x0:x0 + cw] = s
        elif src == 'eflow-seg':
            seg_ranges = [(2, 34), (38, 72), (76, 104)]
            a, b = seg_ranges[subcut]
            vi = (i - subcut * (n // 3)) / max(1, n // 3 - 1)
            ep = int(a + (b - a) * sm(vi))
            s = np.asarray(ef(ep).resize((cw, ch), Image.BICUBIC), 'f4')
            card[y0:y0 + ch, x0:x0 + cw] = s
        elif src == 'solar-zt':
            card[y0:y0 + ch, x0:x0 + cw] = np.asarray(tilted_card(solar, 0.12), 'f4')
            # eflow rises underneath as we pass through
            er = np.asarray(ef(int(min(1.0, u * 1.4) * (len(efiles) - 1))).resize((cw, ch), Image.BICUBIC), 'f4')
            er[..., 3] *= min(1.0, max(0.0, (u - 0.35) / 0.35))
            reg = card[y0:y0 + ch, x0:x0 + cw]
            card[y0:y0 + ch, x0:x0 + cw] = np.where(reg[..., 3:4] > 8, reg, er)
            if card_a < 1.0:
                card[..., 3] *= card_a
        elif src == 'inverter':
            iy0, ix0 = (H - invh) // 2 - 20, (W - invw) // 2 + 40
            card[iy0:iy0 + invh, ix0:ix0 + invw] = np.asarray(inv, 'f4')
        elif src == 'house':
            hy0, hx0 = (H - hh) // 2 - 10, (W - hw) // 2
            card[hy0:hy0 + hh, hx0:hx0 + hw] = np.asarray(house, 'f4')
        else:
            card[y0:y0 + ch, x0:x0 + cw] = np.asarray(tilted_card(solar, tilt), 'f4')
        if card_a <= 0.0:
            card[:] = 0.0
        if motes:  # deterministic electron shimmer in the cell band
            rng = np.random.RandomState(SEED)
            for k in range(14):
                mx = int(x0 + cw * (0.25 + 0.5 * ((k * 0.37 + tt * 0.05) % 1.0)))
                my = int(y0 + ch * (0.52 + 0.13 * math.sin(k * 2.1 + tt * (1.2 + 0.13 * k))))
                if 2 <= mx < W - 2 and 2 <= my < H - 2:
                    r = 3 + int(2 * abs(math.sin(k + tt * 2)))
                    yy, xx = np.mgrid[my - r:my + r + 1, mx - r:mx + r + 1]
                    m = ((yy - my) ** 2 + (xx - mx) ** 2) <= r * r
                    reg = card[my - r:my + r + 1, mx - r:mx + r + 1]
                    reg[..., 3] = np.maximum(reg[..., 3], m * 200)
                    reg[..., 0] = np.where(m, 250, reg[..., 0])
                    reg[..., 1] = np.where(m, 240, reg[..., 1])
                    reg[..., 2] = np.where(m, 200, reg[..., 2])
        if arrows:  # flow arrows along the cell band (depth-layer, deterministic)
            phase = (tt * 0.35) % 1.0
            for k in range(6):
                ax = int(x0 + cw * ((0.12 + k * 0.15 + phase * 0.15) % 1.0))
                ay = int(y0 + ch * 0.58)
                for w2 in range(46):
                    xx = ax + w2
                    if x0 + 4 < xx < x0 + cw - 4 and ay + 6 < y0 + ch - 4:
                        card[ay:ay + 3, xx:xx + 2, :3] = (150, 60, 40)
                        card[ay:ay + 3, xx:xx + 2, 3] = 235
                for hh2 in range(12):
                    card[ay - hh2:ay - hh2 + 2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, :3] = (150, 60, 40)
                    card[ay - hh2:ay - hh2 + 2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, 3] = 235
                    card[ay + 3 + hh2:ay + 5 + hh2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, :3] = (150, 60, 40)
                    card[ay + 3 + hh2:ay + 5 + hh2, ax + 46 + hh2 // 2:ax + 48 + hh2 // 2, 3] = 235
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

    outs, tlog, fidx = [], [], 0
    for kind, n in shots:
        for i in range(n):
            t0 = time.time()
            frame = render(kind, i, n)
            p = f'{out_dir}/f{fidx:04d}.png'
            Image.fromarray(np.clip(frame, 0, 255).astype('u1')).save(p)
            outs.append(p)
            tlog.append(round(time.time() - t0, 3))
            fidx += 1
            if fidx % 120 == 0:
                print(f'  {fidx}/2160 ({kind}) {tlog[-1]}s/f', flush=True)
    json.dump({'frames': len(outs), 'fps': F, 'shots': shots,
               'mean_s_per_frame': round(float(np.mean(tlog)), 3)},
              open(f'{out_dir}/episode-result.json', 'w'))
    print('done', len(outs), 'frames')


if __name__ == '__main__':
    main(sys.argv[1])
