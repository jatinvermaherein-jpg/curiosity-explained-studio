import os as _os
D4SLICE = _os.environ.get('STUDIO_D4_SLICE', '/home/user/d4-slice')
#!/usr/bin/env python3
"""motion_demo.py — motion-review items 5-8 proof reel (CGD-3).
Beats: M1 zoom-through · M2 counter-cut · M3 motion blur (sub-frame taps) ·
M4 on-twos pose stepping · M5 speech-breathing. Pure functions of frame index —
deterministic. Usage: python3 motion_demo.py <out-dir>
"""
import json, math, os, sys, time
import numpy as np
from PIL import Image
from d4_slice import paper_plate, parallax, over, shadow_of
from camera_demo import tilted_card
from solar_demo import u_profile
from type_layers import composite_type

W, H, F, SEED = 1920, 1080, 30, 1914
FONT_DIR = '/home/user/.local/share/fonts/'


def eased(u):
    return u * u * (3 - 2 * u)


def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    solar = Image.open((D4SLICE + '/solar-card.png')).convert('RGBA')
    ch = int(H * 0.52)
    cw = int(ch * solar.size[0] / solar.size[1])
    solar = solar.resize((cw, ch), Image.BICUBIC)
    efiles = sorted(f for f in os.listdir(
        '/home/user/curiosity-explained-studio/experiments/d4-slice/eframes') if f.endswith('.png'))
    ep = lambda i: os.path.join(
        '/home/user/curiosity-explained-studio/experiments/d4-slice/eframes',
        efiles[min(len(efiles) - 1, max(0, i))])
    plate_rgba = np.dstack([paper_plate(), np.full((H, W), 255, 'f4')])
    plate = Image.fromarray(np.clip(plate_rgba, 0, 255).astype('u1'))
    desk = Image.open((D4SLICE + '/desk-fg.png')).convert('RGBA').resize((W, 220), Image.BICUBIC) \
        if os.path.exists((D4SLICE + '/desk-fg.png')) else None

    # STEP 2b: tags come from score.motion-demo.json layers[] (score-only placements)
    _score_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'score.motion-demo.json')
    _score = json.load(open(_score_path))
    layers_by_beat = {L['beat']: L for L in _score.get('layers', [])}

    # ---- beat table: (name, frames, shot fn) ----
    beats = [
        ('zoom-through', 120),
        ('counter-cut', 120),
        ('motion-blur', 120),
        ('on-twos', 120),
        ('breathing', 120),
    ]
    total = sum(b[1] for b in beats)
    outs, tlog = [], []
    fidx = 0

    def scene_frame(beat, i, n, blur_taps=1):
        """Composite one frame for a beat; blur_taps>1 averages sub-frame samples."""
        u = i / max(1, n - 1)
        samples = []
        taps = [0.0] if blur_taps == 1 else np.linspace(-0.45, 0.45, blur_taps) / F
        for dt_ in taps:
            tt = i / F + dt_
            samples.append(scene_at(beat, tt, u, i, n))
        return np.mean(samples, axis=0)

    def scene_at(beat, tt, u, i, n):
        # drift micro-motion (always on, deterministic)
        dx = 0.004 * W * math.sin(tt * 0.11 + SEED)
        dy = 0.003 * H * math.sin(tt * 0.083 + 2 * SEED)
        cam_s, cam_x, card_a = 1.08, 0.0, 1.0
        card_src = 'solar'
        pose_step = i  # frame-accurate by default
        if beat == 'zoom-through':
            e = eased(u)
            cam_s = 1.02 + 1.55 * e            # push THROUGH the card plane
            cam_x = -0.4 + 0.8 * e
            card_a = max(0.0, 1.0 - 1.6 * max(0.0, u - 0.55))   # dissolve as we pass
        elif beat == 'counter-cut':
            half = n // 2
            if i < half:                       # shot A: rightward
                v = eased(i / max(1, half - 1))
                cam_s, cam_x = 1.06 + 0.10 * v, -1.3 + 2.2 * v
            else:                              # HARD CUT, shot B: leftward (velocity reversal)
                v = eased((i - half) / max(1, n - half - 1))
                cam_s, cam_x = 1.16 - 0.08 * v, 0.9 - 1.9 * v
        elif beat == 'motion-blur':
            e = eased(u)
            cam_x = -1.6 + 3.4 * e             # fast lateral move
            cam_s = 1.10
        elif beat == 'on-twos':
            pose_step = (i // 2) * 2           # poses quantized to 15 fps
            cam_s = 1.08
            cam_x = -0.2 + 0.4 * eased(u)      # camera stays smooth at 30
            card_src = 'eflow'
        elif beat == 'breathing':
            cam_s = 1.08 + 0.004 * math.sin(2 * math.pi * 2.2 * tt)  # breath
            cam_x = 0.0
        s_p, x_p = parallax(cam_s, cam_x, 1.0)
        s_c, x_c = parallax(cam_s, cam_x, 1.25)
        pl = np.asarray(plate.transform((W, H), Image.AFFINE,
            (1 / s_p, 0, W / 2 - W / (2 * s_p) - x_p / 100 * W + dx / 30, 0,
             1 / s_p, H / 2 - H / (2 * s_p) - dy * 0.8 / 3), Image.BICUBIC), 'f4')
        card = np.zeros((H, W, 4), 'f4')
        y0, x0 = (H - ch) // 2 - 30, (W - cw) // 2 + 40
        if beat == 'on-twos':
            pu = pose_step / max(1, n - 1)
            src = np.asarray(Image.open(ep(int(pu * (len(efiles) - 1))))
                             .convert('RGBA').resize((cw, ch), Image.BICUBIC), 'f4')
            card[y0:y0 + ch, x0:x0 + cw] = src
        else:
            card[y0:y0 + ch, x0:x0 + cw] = np.asarray(tilted_card(solar, 0.25), 'f4')
        if card_a < 1.0:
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
        # STEP 2b: beat tag from score layer, top-left, fades per fade law
        L = layers_by_beat.get(beat)
        if L is not None:
            coeffs = (1 / s_c, 0, W / 2 - W / (2 * s_c) - x_c / 100 * W, 0,
                      1 / s_c, H / 2 - H / (2 * s_c) - dy * 1.2 / 3)
            frame = composite_type(frame, [(L, u)], coeffs, (W, H))
        return frame

    for beat, n in beats:
        taps = 5 if beat == 'motion-blur' else 1
        for i in range(n):
            t0 = time.time()
            frame = scene_frame(beat, i, n, blur_taps=taps)
            p = f'{out_dir}/f{fidx:04d}.png'
            Image.fromarray(np.clip(frame, 0, 255).astype('u1')).save(p)
            outs.append(p)
            tlog.append(round(time.time() - t0, 3))
            fidx += 1
            if fidx % 60 == 0:
                print(f'  {fidx}/{total} ({beat}) {tlog[-1]}s/f', flush=True)
    json.dump({'frames': len(outs), 'fps': F, 'beats': [(b, n) for b, n in beats],
               'mean_s_per_frame': round(float(np.mean(tlog)), 3)},
              open(f'{out_dir}/motion-result.json', 'w'))
    print('done', len(outs), 'frames')


if __name__ == '__main__':
    main(sys.argv[1])
