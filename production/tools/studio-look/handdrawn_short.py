#!/usr/bin/env python3
"""handdrawn_short.py — "The Spinning Coin: A Hand-Drawn Tale" (Short #2) renderer.
Real-2D-movie look: boiling ink line (jitter held on 2s), paper grain, hard cuts,
hand-drawn accents in RED (only acting element), static letters, stillness beat.

CLI contract (battery_chain compatible): handdrawn_short.py <spec.json> <out-dir> [--frames a-b]
→ <out-dir>/f%04d.png. Deterministic: every jitter = pure f(spec seed, frame).

Camera: velocity = quadratic through (0,entry),(0.5,mid),(1,exit); x(u) = ∫v (screen-widths
× dur/100). Seam law enforced at load via drafting_score (delta ≤ 0.9 pct/s, zero only still)."""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'engine'))
import drafting_score as DS  # noqa: E402

FONTS = '/home/user/.local/share/fonts'
FONT_FILES = {'lilita': 'LilitaOne-Regular.ttf', 'manrope': 'Manrope.ttf'}
DEPTH = {'plate': 0.85, 'accent': 1.25, 'type': 1.35}
RED = (196, 43, 28)
INK = (32, 28, 24)


def load_font(name, px):
    return ImageFont.truetype(os.path.join(FONTS, FONT_FILES[name]), px)


def cam_quadratic(entry, mid, exit_):
    """Return x(u) in screen-widths·dur/100 units (velocity quadratic through the 3 points)."""
    a = 4.0 * (entry - mid) + 2.0 * (exit_ - entry)
    b = (exit_ - entry) - a
    c = entry

    def x(u):
        return a * u ** 3 / 3.0 + b * u ** 2 / 2.0 + c * u
    return x


class Renderer:
    def __init__(self, spec_path):
        self.spec = json.load(open(spec_path))
        if self.spec.get('archetype') != 'field_journal_cinema':
            raise ValueError('spec-promise: archetype must be field_journal_cinema')
        self.fmt = self.spec['format']
        self.W, self.H, self.fps = self.fmt['w'], self.fmt['h'], self.fmt['fps']
        self.seed = self.spec['seed']
        self.boil = self.spec['boil']
        self.scenes = self.spec['scenes']
        self._validate()
        self.plates = {}
        for s in self.scenes:
            p = os.path.join(self.spec['plates_dir'], s['plate'])
            if not os.path.exists(p):
                raise FileNotFoundError('missing plate: %s' % p)
            self.plates[s['id']] = Image.open(p).convert('RGB')
        self.chip_cache = {}
        self.frame_offsets = []
        t = 0
        for s in self.scenes:
            n = int(round(s['dur_s'] * self.fps))
            self.frame_offsets.append((t, n))
            t += n
        self.total = t

    def _validate(self):
        beats = [{'intent': s['id'], 'dur_s': s['dur_s'], 'camera': s['camera']} for s in self.scenes]
        DS.validate_score({'beats': beats})
        v = DS.seam_audit(beats)
        if v:
            raise ValueError('SEAM LAW VIOLATIONS: %s' % v)

    # ── boil: hand-drawn line jitter, held on 2s ─────────────────────────
    def boiled(self, plate, frame):
        hold = frame // self.boil['hold_frames']
        rng = np.random.default_rng(self.seed * 7919 + hold)
        rot = float(rng.uniform(-self.boil['rot_deg'], self.boil['rot_deg']))
        shx = float(rng.uniform(-self.boil['shift_px'], self.boil['shift_px']))
        shy = float(rng.uniform(-self.boil['shift_px'], self.boil['shift_px']))
        sc = 1.0 + float(rng.uniform(-self.boil['scale'], self.boil['scale']))
        sw, sh = int(self.W * 1.25), int(self.H * 1.10)
        im = plate.resize((sw, sh), Image.LANCZOS)
        im = im.rotate(rot, resample=Image.BILINEAR, translate=(shx, shy))
        sc = sc * (self.W * 1.25 / sw)
        nw, nh = int(sw * sc), int(sh * sc)
        im = im.resize((nw, nh), Image.BILINEAR)
        cx, cy = (nw - sw) // 2, (nh - sh) // 2
        im = im.crop((cx, cy, cx + sw, cy + sh))
        return im

    # ── type: static letters (R5), cached chips ──────────────────────────
    def chips(self, scene):
        key = scene['id']
        if key in self.chip_cache:
            return self.chip_cache[key]
        W, H = self.W, self.H
        f_title = load_font('lilita', 96)
        f_sub = load_font('manrope', 44)
        img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        tw = d.textlength(scene['title'], font=f_title)
        if tw > W - 220:
            f_title = load_font('lilita', 72)
            tw = d.textlength(scene['title'], font=f_title)
        x = (W - tw) / 2
        y = H - 500
        for dx, dy in ((0, 5), (0, -5), (5, 0), (-5, 0)):
            d.text((x + dx, y + dy), scene['title'], font=f_title, fill=(20, 18, 16, 160))
        d.text((x, y), scene['title'], font=f_title, fill=(242, 236, 224, 255))
        sw_ = d.textlength(scene['sub'], font=f_sub)
        d.text(((W - sw_) / 2, y + 118), scene['sub'], font=f_sub, fill=(242, 236, 224, 235))
        self.chip_cache[key] = img
        return img

    # ── accents: RED-only acting element + ink doodles ───────────────────
    def accents(self, scene, u):
        W, H = self.W, self.H
        img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        cx, cy = W / 2, H * 0.44
        k = scene['accent']
        lw = 9
        if k == 'arrow_open':
            dx, dy, r = W * 0.13, H * 0.735, 130
            d.arc([dx - r, dy - r * 0.72, dx + r, dy + r * 0.72], 0, 360, fill=RED + (255,), width=lw)
            ax0, ay0 = W * 0.36, H * 0.645
            d.line([(ax0, ay0), (dx + r * 0.85, dy - r * 0.55)], fill=RED + (255,), width=lw)
            d.polygon([(dx + r * 0.85, dy - r * 0.55), (dx + r * 0.55, dy - r * 0.62),
                       (dx + r * 0.72, dy - r * 0.28)], fill=RED + (255,))
            for i in range(2):
                yy = H * 0.62 + i * 30
                d.arc([W * 0.05, yy - 14, W * 0.16, yy + 14], 200, 340, fill=INK + (130,), width=5)
        elif k == 'spin_arcs':
            for i, r in enumerate((330, 420, 510)):
                bb = [cx - r, cy - r * 0.72, cx + r, cy + r * 0.72]
                d.arc(bb, 200 + i * 8, 340 - i * 8, fill=RED + (255,), width=lw - i)
            for i in range(4):
                yy = cy + 250 + i * 40
                d.line([(cx - 120 - i * 24, yy), (cx - 40 - i * 10, yy)], fill=INK + (120,), width=5)
        elif k == 'sound_waves':
            for i in range(3):
                r = 260 + i * 130
                bb = [cx - r, cy - r * 0.8, cx + r, cy + r * 0.8]
                d.arc(bb, 215, 325, fill=RED + (235 - i * 55,), width=lw - i * 2)
            d.line([(cx - 380, cy + 330), (cx - 240, cy + 305)], fill=INK + (120,), width=5)
        elif k == 'spiral_path':
            pts = []
            for t in np.linspace(0, 1.0, 90):
                ang = t * 4.2 * math.pi
                rad = (1.0 - 0.72 * t) * 520
                pts.append((cx + rad * math.cos(ang), cy + rad * 0.72 * math.sin(ang)))
            n = max(2, int(len(pts) * min(1.0, u * 1.15)))
            d.line(pts[:n], fill=RED + (255,), width=10, joint='curve')
        elif k == 'big_ring':
            for i in range(2):
                r = 300 + i * 240 + u * 180
                bb = [cx - r, cy - r, cx + r, cy + r]
                d.arc(bb, 0, 360, fill=RED + (255 - i * 90,), width=lw + 2)
        elif k == 'wax_stamp':
            s = 1.35 - 0.35 * min(1.0, u * 2.2)
            r = int(330 * s)
            bb = [cx - r, cy - r * 1.02, cx + r, cy + r * 1.02]
            d.arc(bb, 0, 360, fill=RED + (255,), width=lw + 3)
            d.arc([bb[0] + 16, bb[1] + 16, bb[2] - 16, bb[3] - 16], 0, 360, fill=RED + (160,), width=5)
        return img

    # ── grade: vignette + paper grain (in-frame) ─────────────────────────
    def grade(self, im):
        w, h = im.size
        yy, xx = np.mgrid[0:h, 0:w]
        rad = np.sqrt(((xx - w / 2) / w) ** 2 + ((yy - h / 2) / h) ** 2)
        vig = 1.0 - 0.30 * np.clip(rad - 0.42, 0, 1) ** 1.5
        arr = np.asarray(im).astype(np.float32)
        arr *= vig[..., None]
        rng = np.random.default_rng(self.seed)
        tile = rng.uniform(0.985, 1.015, (h // 2, w // 2)).astype(np.float32)
        tile = np.kron(tile, np.ones((2, 2)))[:h, :w]
        arr *= tile[..., None]
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    def frame(self, idx):
        for si, (start, n) in enumerate(self.frame_offsets):
            if idx < start + n:
                scene = self.scenes[si]
                u = (idx - start) / max(1, n - 1)
                break
        else:
            raise IndexError('frame %d out of range' % idx)
        W, H = self.W, self.H
        base = Image.new('RGB', (W, H), (24, 22, 20))
        cam = scene['camera']
        still = cam['move'] in ('still', 'static')
        entry = 0.0 if still else float(cam.get('from', 0.0))
        exit_ = 0.0 if still else float(cam.get('exit_speed_pct_s', 0.0))
        mid = float(cam.get('mid', (entry + exit_) / 2.0))
        xof = cam_quadratic(entry, mid, exit_)
        zoom = 1.0 + 0.06 * u if cam['move'] == 'push_in' else 1.0
        if cam['move'] == 'still':
            zoom = 1.0
        dirn = {'truck_left': -1.0, 'truck_right': 1.0}.get(cam['move'], 0.0)
        shift = xof(u) * (W / 100.0) * (1.0 if dirn == 0 else dirn)
        boil = self.boiled(self.plates[scene['id']], idx)
        bw, bh = boil.size
        z = zoom * (1.0 + 0.12 * (DEPTH['plate'] - 0.85))
        zw, zh = int(bw * z), int(bh * z)
        layer = boil.resize((zw, zh), Image.BILINEAR)
        ox = int((zw - W) / 2 - shift * (1 - 0.15 * (DEPTH['plate'] - 1) * 4))
        oy = int((zh - H) / 2)
        base.paste(layer, (-ox, -oy))
        acc = self.accents(scene, u)
        ax = int(-shift * 0.35)
        base.paste(acc, (ax, 0), acc)
        chips = self.chips(scene)
        # F4 law: frame 0 / each seam's first frame = complete composition — no fade-from-zero.
        base.paste(chips, (int(-shift * 0.5), 0), chips)
        return self.grade(base)

    def render(self, out_dir, f0=0, f1=None):
        os.makedirs(out_dir, exist_ok=True)
        f1 = self.total if f1 is None else min(f1, self.total)
        for i in range(f0, f1):
            self.frame(i).save(os.path.join(out_dir, 'f%04d.png' % i))
        print('done %d frames (%d..%d)' % (f1 - f0, f0, f1 - 1))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    r = Renderer(args[0])
    f0, f1 = 0, None
    if '--frames' in sys.argv:
        v = sys.argv[sys.argv.index('--frames') + 1]
        f0, f1 = (int(x) for x in v.split('-'))
    print('spec-promise: short_version=%s archetype=field_journal_cinema total=%df' % (
        r.spec.get('short_version'), r.total))
    r.render(args[1], f0, f1)


if __name__ == '__main__':
    main()
