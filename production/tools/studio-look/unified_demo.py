#!/usr/bin/env python3
"""unified_demo.py — ⑨ unified engine RUNTIME: renders a unified.py program.

Generic scene archetypes on the memory-safe region engine (ADR-0018, 2D/2.5D):
  title        plate + hero sprite + title/caption type (camera carries motion)
  chain        1–4 stage boxes + labels + directional arrows (mechanism beat)
  diagram      hero sprite + annotation arrows + labels
  consequence  expanding rings / wave fronts + stacked labels
  endcard      seal + title/sub (stillness — camera speed 0)

Usage: python3 unified_demo.py <spec.json|program.json> <out-dir>   (f%04d.png per frame)
Accepts the short-spec OR the unified.py-emitted program (key-compatible).
Deterministic (seed from spec). Types via type_layers; plates via d4_slice.
"""
import gc, json, math, os, sys, time
import numpy as np
from PIL import Image, ImageDraw
from d4_slice import paper_plate, over
from type_layers import render_type_layer, layer_alpha
from ww1_demo import hatch_fill
from mri_demo import sm, vpos, region_over, blit, pad_pivot, label_raster, _rgba, bed_bar

W, H = 1920, 1080
INK = (58, 40, 24)
PAPER = (241, 231, 206)
RED = (173, 64, 50)


def hatch_box(w, h, r=18):
    mask = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(mask).rounded_rectangle([4, 4, w - 4, h - 4], r, fill=(255, 255, 255, 255))
    base = Image.new('RGBA', (w, h), PAPER + (255,))
    layer = Image.alpha_composite(
        base, Image.composite(hatch_fill(mask), Image.new('RGBA', (w, h), (0, 0, 0, 0)), mask.split()[3]))
    ImageDraw.Draw(layer).rounded_rectangle([4, 4, w - 4, h - 4], r, outline=INK + (255,), width=6)
    a = np.asarray(layer, 'f4')
    mk = np.asarray(mask, 'f4')[..., 3:4] / 255.0
    out = np.zeros((h, w, 4), 'f4')
    out[..., :3] = a[..., :3] * mk
    out[..., 3:4] = mk * 255
    return out


def arrow_sprite(size=160, direction='up', color=RED):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c, t = size // 2, size // 6
    if direction == 'up':
        d.line([(c, size - 20), (c, 30)], fill=color + (255,), width=t)
        d.polygon([(c, 8), (c - t, 46), (c + t, 46)], fill=color + (255,))
    else:  # right
        d.line([(20, c), (size - 30, c)], fill=color + (255,), width=t)
        d.polygon([(size - 8, c), (size - 46, c - t), (size - 46, c + t)], fill=color + (255,))
    return _rgba(img)


def ring_sprite(rmax=520, rings=4):
    size = rmax * 2
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for k in range(rings):
        r = int(rmax * (0.30 + 0.70 * k / rings))
        d.ellipse([rmax - r, rmax - r, rmax + r, rmax + r],
                  outline=RED + (int(220 * (1 - k * 0.18)),), width=12)
    return _rgba(img)


def seal_sprite():
    img = Image.new('RGBA', (360, 360), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([8, 8, 352, 352], fill=PAPER + (255,), outline=INK + (255,), width=6)
    d.ellipse([40, 40, 320, 320], outline=INK + (180,), width=3)
    return _rgba(img)


def build_sp(spec):
    sp = {
        'base_plate': paper_plate().astype('u1'),
        'sealpad': pad_pivot(seal_sprite(), (180, 180)),
        'arrow_up': pad_pivot(arrow_sprite(160, 'up'), (80, 80)),
        'arrow_right': pad_pivot(arrow_sprite(160, 'right'), (80, 80)),
        'ringpad': pad_pivot(ring_sprite(), (520, 520)),
        'boxes': [pad_pivot(hatch_box(w, h), (w // 2, h // 2)) for (w, h) in
                  [(300, 120), (300, 120), (300, 120), (300, 120)]],
        'layers': spec.get('scenes', []),
    }
    return sp


def scene_frame(i, n, scene, sp, spec):
    u = i / max(1, n - 1)
    cam = scene.get('camera', {})
    cfrom, cto = cam.get('from', [1.05, 0]), cam.get('to', [1.05, 0])
    camScale = vpos(u, [(0, cfrom[0]), (1, cto[0])])
    camX = vpos(u, [(0, cfrom[1]), (1, cto[1])])
    frame = sp['base_plate'].astype('f4')
    art = scene.get('art', {})
    arch = scene['archetype']

    if arch == 'title':
        hero = art.get('hero', 'arrow_right')
        blit(frame, sp.get(hero + 'pad', sp['arrow_right']), 700, 560, 0.0, shadow=True)

    elif arch == 'chain':
        stages = art.get('stages', [])
        for k, st in enumerate(stages):
            x0 = 250 + k * 380
            t_in = sm((u - 0.04 - k * 0.22) / 0.10)
            if t_in <= 0.003:
                continue
            blit(frame, sp['boxes'][min(k, 3)], x0 + 150, 470, 0.0, shadow=True)
            ov = Image.new('RGBA', (320, 150), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            d.text((24, 18), st.get('n', ''), fill=INK + (255,))
            region_over(frame, _rgba(ov) * t_in, x0 - 10, 400)
            lab = label_raster(st.get('label', ''), size=24, width=330)
            region_over(frame, lab * t_in, x0 + 150 - lab.shape[1] // 2, 640 - lab.shape[0] // 2)
            if k < len(stages) - 1:
                t_arr = sm((u - 0.16 - k * 0.22) / 0.10)
                if t_arr > 0.003:
                    region_over(frame, sp['arrow_right'] * t_arr, x0 + 310, 400)
        hero = art.get('hero')
        if hero:
            blit(frame, sp.get(hero + 'pad', sp['arrow_up']), 300, 260, 0.0, shadow=True)

    elif arch == 'diagram':
        hero = art.get('hero', 'arrow_up')
        blit(frame, sp.get(hero + 'pad', sp['arrow_up']), 760, 520, 0.0, shadow=True)
        for k, arr in enumerate(art.get('arrows', [])):
            t = sm((u - 0.2 - k * 0.18) / 0.12)
            if t > 0.003:
                region_over(frame, sp['arrow_up' if arr.get('dir') == 'up' else 'arrow_right'] * t,
                            arr.get('x', 500), arr.get('y', 300))

    elif arch == 'consequence':
        hero = art.get('hero', 'arrow_up')
        blit(frame, sp.get(hero + 'pad', sp['arrow_up']), 380, 620, 0.0, shadow=True)
        t = sm(u)
        r = 1.0 + 1.2 * t
        ov = Image.new('RGBA', (1300, 900), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for k in range(4):
            rr = int((90 + k * 110) * (0.5 + t))
            if rr < 640:
                d.arc([650 - rr, 430 - rr, 650 + rr, 430 + rr], -95, 95,
                      fill=RED + (int(215 * max(0.0, 1 - t * 0.8) * (1 - k * 0.22)),), width=11)
        region_over(frame, _rgba(ov), 250, 80)
        for k, txt in enumerate(art.get('labels', [])):
            lab = label_raster(txt, size=32, width=760)
            a = sm((u - 0.12 - k * 0.16) / 0.12)
            if a > 0.003:
                region_over(frame, lab * a, 1420 - lab.shape[1] // 2, 330 + k * 170)

    else:  # endcard
        blit(frame, sp['sealpad'], 960, 470, 0.0)

    # type layers (letters NEVER animate per-letter — whole-block fade/slide only)
    for L in scene.get('type', []):
        u_in = L.get('in', {}).get('u', 0.1)
        a = sm((u - u_in) / max(1e-3, L.get('in', {}).get('dur', 0.25)))
        if a <= 0.003:
            continue
        lay = render_type_layer({'kind': 'type', **L, 'beat': '__all__'}, (W, H), u)
        x, y, w, h = [int(v) for v in L['box']]
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(W, x + w), min(H, y + h)
        if x1 <= x0 or y1 <= y0:
            continue
        sub = lay[y0:y1, x0:x1]
        if sub[..., 3].max() <= 0:
            continue
        region_over(frame, sub * a, x0, y0)
        del lay, sub

    return frame, camScale, camX


def run(spec_path, out_dir):
    spec = json.load(open(spec_path))
    os.makedirs(out_dir, exist_ok=True)
    rng = np.random.default_rng(spec.get('seed', 0))
    xs = np.arange(W, dtype='f4') / (W / 2) - 1.0
    ys = np.arange(H, dtype='f4') / (H / 2) - 1.0
    rad = np.sqrt(xs[None, :] ** 2 + ys[:, None] ** 2).astype('f4')
    vig = np.clip(1.0 - 0.32 * np.clip(rad - 0.55, 0, 1) ** 1.6, 0, 1)[..., None].astype('f4')
    noise = np.empty((4, H, W, 1), 'f4')
    for k in range(4):
        noise[k, ..., 0] = rng.standard_normal((H, W), 'f4') * np.float32(2.1)
    sp = build_sp(spec)
    sp['vig'] = vig
    sp['noise'] = noise
    gc.collect()
    t0 = time.time()
    fi = 0
    for scene in spec['scenes']:
        n = int(round(scene['dur_s'] * spec.get('fps', 30)))
        for i in range(n):
            fr, cs, cx = scene_frame(i, n, scene, sp, spec)
            fr *= vig
            fr += noise[fi % 4]
            np.clip(fr, 0, 255, out=fr)
            Image.fromarray(fr.astype('u1')).save(os.path.join(out_dir, 'f%04d.png' % fi))
            if fi % 60 == 0:
                print(f"frame {fi} ({scene['id']} {i}/{n}) {time.time()-t0:.0f}s", flush=True)
            fi += 1
        gc.collect()
    print(f'done {fi} frames {time.time()-t0:.0f}s')


if __name__ == '__main__':
    run(*sys.argv[1:3])
