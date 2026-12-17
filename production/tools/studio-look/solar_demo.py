#!/usr/bin/env python3
"""solar_demo.py — first full graded episode demo: "How a solar panel works" (VO-free structural demo).
Chain: score.solar-demo.json -> score-compile.py (velocity-matched) -> this compositor (raw frames) ->
look_pass_ffmpeg.py grade -> chain-grade encode. Deterministic (seeded; run twice -> identical).
usage: python3 solar_demo.py <motion-spec.json> <solar-card.png> <eflow-dir> <out-dir>"""
import json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from d4_slice import paper_plate, parallax, over, shadow_of
from camera_demo import find_coeffs, tilted_card

W, H, SEED = 1920, 1080, 1914
F = 30
FONT_DIR = '/home/user/.local/share/fonts'


def tag(text, w, h, font_file, size, ink=(58, 40, 24), bg=(244, 236, 214, 232)):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 10, fill=bg, outline=(58, 40, 24, 200), width=3)
    fnt = ImageFont.truetype(os.path.join(FONT_DIR, font_file), size)
    d.text((w / 2, h / 2), text, font=fnt, fill=ink, anchor='mm')
    return np.asarray(im, 'f4')


def vpos(u, knots):
    v = 0.0
    for k in range(len(knots) - 1):
        if knots[k][0] <= u <= knots[k + 1][0]:
            fr = (u - knots[k][0]) / max(1e-9, knots[k + 1][0] - knots[k][0])
            v = knots[k][1] + (knots[k + 1][1] - knots[k][1]) * fr
    return v


def u_profile(dur, knots, n):
    """cumulative integral of v -> normalized position 0..1 per frame."""
    vs = [abs(vpos(i / (n - 1), knots)) for i in range(n)]
    cum = np.cumsum([(vs[i] + vs[i + 1]) / 2 for i in range(n - 1)])
    tot = max(1e-9, float(cum[-1]) if len(cum) else 1.0)
    return [0.0] + [float(c) / tot for c in cum]


def run(spec_path, solar_png, eflow_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    spec = json.load(open(spec_path))
    plate_rgba = np.dstack([paper_plate(), np.full((H, W), 255, 'f4')])
    plate = Image.fromarray(np.clip(plate_rgba, 0, 255).astype('u1'))
    solar = Image.open(solar_png).convert('RGBA')
    ch = int(H * 0.52)
    cw = int(ch * solar.size[0] / solar.size[1])
    solar = solar.resize((cw, ch), Image.BICUBIC)
    efiles = sorted(f for f in os.listdir(eflow_dir) if f.endswith('.png'))
    title_tag = tag('HOW A SOLAR PANEL WORKS', 1080, 130, 'LilitaOne-Regular.ttf', 62)
    c1 = tag('GLASS COVER', 380, 84, 'Manrope.ttf', 40)
    c2 = tag('SILICON CELLS', 420, 84, 'Manrope.ttf', 40)
    c3 = tag('ELECTRONS  ->  CURRENT', 560, 84, 'Manrope.ttf', 40)
    cap = tag('PHOTONS KNOCK ELECTRONS LOOSE - THE CURRENT FLOWS', 1160, 96, 'Manrope.ttf', 40)
    end = tag('CURIOSITY EXPLAINED', 720, 110, 'LilitaOne-Regular.ttf', 52)
    desk = Image.new('RGBA', (W, 150), (58, 36, 22, 255))
    desk = desk.filter(ImageFilter.GaussianBlur(3))
    outs, tlog = [], []
    t_start = 0.0
    for b in spec['beats']:
        dur = b['t'][1] - b['t'][0]
        n = int(round(dur * F))
        cam = b['camera']
        us = u_profile(dur, cam.get('v_profile', [[0, 0], [1, 0]]), n)
        sc0, sc1 = cam.get('scale', [1.05, 1.05])
        xs_from, xs_to = cam.get('x_from', 0.0), cam.get('x_pct', 0.0)
        for i in range(n):
            t0 = time.time()
            f = len(outs)
            u = us[i]
            cam_s = sc0 + (sc1 - sc0) * u
            cam_x = xs_from + (xs_to - xs_from) * u
            tloc = i / F
            dx = 0.004 * W * math.sin(tloc * 0.11 + SEED)
            dy = 0.003 * H * math.sin(tloc * 0.083 + 2 * SEED)
            s_p, x_p = parallax(cam_s, cam_x, 1.0)
            s_c, x_c = parallax(cam_s, cam_x, 1.25)
            s_f, x_f = parallax(cam_s, cam_x, 1.6)
            pl = np.asarray(plate.transform((W, H), Image.AFFINE,
                (1 / s_p, 0, W / 2 - W / (2 * s_p) - x_p / 100 * W, 0, 1 / s_p, H / 2 - H / (2 * s_p) - dy * 0.8), Image.BICUBIC), 'f4')
            card = np.zeros((H, W, 4), 'f4')
            y0, x0 = (H - ch) // 2 - 30, (W - cw) // 2 + 40
            shot = b.get('shot', '')
            if shot == 'eflow-caption':
                src = np.asarray(Image.open(os.path.join(eflow_dir, efiles[min(len(efiles) - 1, int(u * (len(efiles) - 1)))]))
                                 .convert('RGBA').resize((cw, ch), Image.BICUBIC), 'f4')
                card[y0:y0 + ch, x0:x0 + cw] = src
            elif shot == 'endcard':
                card[y0:y0 + ch, x0:x0 + cw] = np.asarray(solar, 'f4')
            else:
                tilt = (1.0 - u) if shot == 'solar-title' else 0.25
                card[y0:y0 + ch, x0:x0 + cw] = np.asarray(tilted_card(solar, tilt), 'f4')
            cardw = np.asarray(Image.fromarray(np.clip(card, 0, 255).astype('u1')).transform(
                (W, H), Image.AFFINE, (1 / s_c, 0, W / 2 - W / (2 * s_c) - x_c / 100 * W, 0, 1 / s_c, H / 2 - H / (2 * s_c) - dy * 1.2), Image.BICUBIC), 'f4')
            sh, off = shadow_of(cardw[..., 3])
            shf = np.zeros((H, W, 4), 'f4')
            shf[off[1]:, off[0]:] = sh[:H - off[1], :W - off[0]]
            frame = over(shf, pl[..., :3])
            frame = over(cardw, frame)
            # tags (depth 1.25 group transform for parallax coherence)
            lin = i / max(1, n - 1)  # linear beat progress (u is flat-zero on stillness beats)

            def place(timg, px, py, appear=0.0, sp=0.25, prog=None):
                v = u if prog is None else prog
                a = min(1.0, max(0.0, (v - appear) / sp))
                if a <= 0:
                    return
                t = np.zeros((H, W, 4), 'f4')
                th, tw = timg.shape[:2]
                t[py:py + th, px:px + tw] = timg * a
                tw2 = np.asarray(Image.fromarray(np.clip(t, 0, 255).astype('u1')).transform(
                    (W, H), Image.AFFINE, (1 / s_c, 0, W / 2 - W / (2 * s_c) - x_c / 100 * W, 0, 1 / s_c, H / 2 - H / (2 * s_c) - dy * 1.2), Image.BICUBIC), 'f4')
                nonlocal frame
                frame = over(tw2, frame)
            if shot == 'solar-title':
                place(title_tag, 420, 96, 0.12, 0.3)
            elif shot == 'solar-callouts':
                place(c1, 360, 250, 0.12, 0.15)
                place(c2, 330, 520, 0.35, 0.15)
                place(c3, 1050, 780, 0.58, 0.15)
            elif shot == 'eflow-caption':
                place(cap, 330, 700, 0.15, 0.2)
            elif shot == 'endcard':
                place(end, 600, 120, 0.10, 0.3, prog=lin)
            fgw = np.asarray(Image.fromarray(np.asarray(desk)).transform(
                (W, H), Image.AFFINE, (1 / s_f, 0, W / 2 - W / (2 * s_f) - x_f / 100 * W, 0, 1, 0), Image.BICUBIC), 'f4')
            fg = np.zeros((H, W, 4), 'f4')
            fg[H - 150:] = fgw[:150]
            frame = over(fg, frame)
            p = f'{out_dir}/f{f:04d}.png'
            Image.fromarray(np.clip(frame, 0, 255).astype('u1')).save(p)
            outs.append(p)
            tlog.append(time.time() - t0)
        t_start += dur
    import hashlib
    h = hashlib.sha256()
    for p in outs:
        h.update(open(p, 'rb').read())
    res = {'frames': len(outs), 'ms_per_frame': round(1000 * sum(tlog) / len(tlog), 1),
           'output_sha256': h.hexdigest(), 'beats': [(b['id'], b.get('shot')) for b in spec['beats']]}
    json.dump(res, open(f'{out_dir}/solar-result.json', 'w'), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    run(*sys.argv[1:5])
