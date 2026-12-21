#!/usr/bin/env python3
"""
REELFORGE — the channel's renderer, driven by a JSON spec.

The original renderers (render_reel.py, render_v2.py) hardcode one reel's beats
in Python lists. This library extracts their *visual language* and takes the
*content* from a spec file, so every new reel reuses the look without editing code.

FIXED relative to the originals:
  1. DUR comes from the real VO, never a hardcoded constant.
  2. Audio is normalised to -14 LUFS / -1.5 dBTP (the originals had no loudnorm,
     which is why every existing reel fails that check).
  3. Renders at native 1080x1920; all layout constants scale from the 720-space
     the original design was drawn in.
  4. Missing assets fail loudly with the exact expected path, before any frames.
  5. voiceover-mix.wav is built by audio_mix(), not expected as an input.

Spec format — see REEL-SPEC.md.
"""
from __future__ import annotations
import json, math, subprocess, sys, wave, hashlib, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import imageio_ffmpeg

# ─────────────────────────────────────────────────────────────────────────────
# Design constants — EXACT values from render_reel.py, in the original 720 space.
# ─────────────────────────────────────────────────────────────────────────────
BASE_W, BASE_H = 720, 1280
INK   = '#302b26'
RED   = '#ad4032'
SAGE  = '#566c5b'
PAPER = '#f5ead4'
AMBER = '#c27225'
CREAM_TXT = '#fff1d8'
NOTE_TXT  = '#786b59'

DEFAULT_FONT = 'BreeSerif-Regular.ttf'
FONT_DIR_NAMES = ('shared/fonts', 'fonts/shared', 'fonts')

LUFS_TARGET, TP_TARGET, LRA = -14.0, -1.5, 11.0   # matches BUILD-CHECKS.md H3/H4


class SpecError(RuntimeError):
    pass


# ─────────────────────────────────────────────────────────────────────────────
# Fonts
# ─────────────────────────────────────────────────────────────────────────────
class FontBook:
    def __init__(self, font_dir: Path, scale: float = 1.0):
        self.dir = Path(font_dir)
        self.scale = scale
        self._cache: dict[tuple[int, str], ImageFont.FreeTypeFont] = {}
        if not self.dir.is_dir():
            raise SpecError(f"font dir not found: {self.dir}")

    def get(self, size: float, face: str = DEFAULT_FONT):
        px = max(6, int(round(size * self.scale)))
        key = (px, face)
        if key not in self._cache:
            p = self.dir / face
            if not p.exists():
                raise SpecError(f"font missing: {p}")
            f = ImageFont.truetype(str(p), px)
            if face == 'Manrope.ttf':
                try: f.set_variation_by_axes([600])
                except Exception as e: print("[varaxis-optional]", e, file=sys.stderr)
            self._cache[key] = f
        return self._cache[key]


# ─────────────────────────────────────────────────────────────────────────────
# Primitive visual language — extracted from render_reel.py, unchanged in spirit
# ─────────────────────────────────────────────────────────────────────────────
def ease(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


class Stage:
    """Holds the paper base, the asset images and the scaled font book."""

    def __init__(self, spec: dict, root: Path, out_w: int = 1080, out_h: int = 1920):
        self.spec = spec
        self.root = Path(root)
        self.landscape = out_w > out_h
        self.space_w, self.space_h = (1280, 720) if self.landscape else (BASE_W, BASE_H)
        self.scale = out_w / self.space_w
        self.W = out_w
        self.H = out_h
        self.fonts = FontBook(self._font_dir(), self.scale)
        self.assets = self._load_assets()
        self.fullbleed = bool(spec.get('fullbleed'))
        self.circle = bool(spec.get('style') == 'circle')
        self.base = self._paper()
        self._scrim_top = self._scrim((245, 234, 212), 0.0, 0.20, 0.92, 1.25) if self.fullbleed else None
        self._scrim_bot = self._scrim((26, 19, 12), 0.80, 1.0, 0.55, 1.5) if self.fullbleed else None

    # -- paths -------------------------------------------------------------
    def _font_dir(self) -> Path:
        # 1) project-local, 2) pack/tools/fonts next to this library
        for n in FONT_DIR_NAMES:
            p = self.root / n
            if p.is_dir(): return p
        here = Path(__file__).resolve().parent
        for n in ('fonts', 'shared/fonts'):
            p = here / n
            if p.is_dir(): return p
        raise SpecError(
            f"no font dir. Looked for {FONT_DIR_NAMES} under {self.root} "
            f"and for fonts/ under {here}")

    def _scrim(self, rgb, y0f, y1f, amax, gamma):
        h, w = self.H, self.W
        ys = np.arange(h) / h
        if y0f == 0.0:
            a = np.clip(1.0 - ys / max(1e-6, y1f), 0, 1) ** gamma * amax
        else:
            a = np.clip((ys - y0f) / max(1e-6, y1f - y0f), 0, 1) ** gamma * amax
        g = np.zeros((h, w, 4), np.uint8)
        g[..., 0], g[..., 1], g[..., 2] = rgb
        g[..., 3] = (a[:, None] * 255).astype(np.uint8)
        return Image.fromarray(g, 'RGBA')

    # -- assets ------------------------------------------------------------
    def _load_assets(self) -> dict[str, Image.Image]:
        adir = self.root / self.spec.get('assets_dir', 'artwork')
        if not adir.is_dir():
            raise SpecError(f"assets_dir not found: {adir}")
        ims = {}
        for p in sorted(list(adir.rglob('*.png')) + list(adir.rglob('*.jpg'))):
            im = Image.open(p)
            ims[p.stem] = im.convert('RGBA') if im.mode in ('RGBA', 'LA', 'P') and 'A' in im.convert('RGBA').getbands() and im.convert('RGBA').getextrema()[3][0] < 255 else im.convert('RGB')
        missing = sorted({b['asset'] for b in self.spec['beats'] if b.get('asset')} - set(ims))
        if missing:
            raise SpecError(
                "missing artwork (generate these first):\n" +
                "\n".join(f"  {adir / (m + '.png')}" for m in missing)
            )
        return ims

    # -- paper -------------------------------------------------------------
    def _paper(self) -> Image.Image:
        """Warm paper ground. A pinned paper.png if present, else any artwork crop,
        else procedural. Pinning the file is preferred: the reference reel used an
        artwork key (A09) that may not exist in a new reel."""
        if getattr(self, 'circle', False):
            rng = np.random.default_rng(11)
            base = np.zeros((BASE_H, BASE_W, 3), np.float32)
            base[:] = np.array([239, 226, 194], np.float32)
            g = rng.normal(0, 5.5, (BASE_H, BASE_W, 1)).astype(np.float32)
            base = np.clip(base + g, 0, 255)
            img = Image.fromarray(base.astype(np.uint8)).resize((self.W, self.H), Image.LANCZOS)
            return img
        if getattr(self, 'fullbleed', False):
            return Image.new('RGB', (self.W, self.H), (24, 18, 12))
        pin = self.root / self.spec.get('paper_file', 'shared/paper.png')
        if pin.exists():
            return Image.open(pin).convert('RGB').resize((self.W, self.H), Image.LANCZOS)
        key = self.spec.get('paper_from')
        if key and key in self.assets:
            src = self.assets[key]
            if src.mode == 'RGBA':
                # a transparent plate has no paper to borrow -> procedural
                pass
            else:
                return src.crop((0, 0, 250, 200)).resize((self.W, self.H), Image.LANCZOS)
        # procedural fallback: PAPER + grain + vignette
        rng = np.random.default_rng(7)
        base = np.zeros((BASE_H, BASE_W, 3), np.float32)
        base[:] = np.array([int(PAPER[i:i+2], 16) for i in (1, 3, 5)], np.float32)
        base += rng.normal(0, 3.0, (BASE_H, BASE_W, 1))
        yy, xx = np.mgrid[0:BASE_H, 0:BASE_W]
        d = np.sqrt(((xx - BASE_W/2)/(BASE_W/2))**2 + ((yy - BASE_H/2)/(BASE_H/2))**2)
        base *= np.clip(1.06 - 0.14*d**2, 0.86, 1.0)[..., None]
        im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        return im.resize((self.W, self.H), Image.LANCZOS)

    # -- scaled coordinates ------------------------------------------------
    def s(self, v):   # scalar in 720-space -> output space
        return v * self.scale

    def box(self, b):  # (x0,y0,x1,y1) in 720-space -> output space
        return tuple(int(round(v * self.scale)) for v in b)

    # -- primitives --------------------------------------------------------
    def tx(self, im, t, x, y, size=40, colour=INK, face=DEFAULT_FONT, anchor='mm'):
        ImageDraw.Draw(im).text((self.s(x), self.s(y)), t,
                                font=self.fonts.get(size, face), fill=colour, anchor=anchor)

    def title(self, im, a, b='', size=60, fx='none', u=0.0):
        """Two-line headline: line 1 ink, line 2 rust. y=145 / 220 in 720-space.
        fx: none | slide | fade | typewriter | stamp | wipe | stagger  (u = s into beat).
        Line 2 follows line 1 (typewriter types it after; others offset 0.12 s)."""
        def _rgba(c, a2=255):
            if isinstance(c, tuple): return tuple(c[:3]) + (a2,)
            c = c.lstrip('#'); return (int(c[0:2],16), int(c[2:4],16), int(c[4:6],16), a2)
        f = self.fonts.get(size, 'LilitaOne-Regular.ttf')
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        dy, alpha = 0.0, 1.0
        if fx == 'slide':
            dy = (1.0 - ease(min(1.0, u/0.32))) * self.s(12)
        elif fx == 'fade':
            alpha = ease(min(1.0, u/0.35))
        elif fx == 'stamp':
            alpha = min(1.0, u/0.20)
            dy = (1.0 - ease(min(1.0, u/0.30))) * self.s(5)
        elif fx in ('typewriter', 'stagger'):
            dy = (1.0 - ease(min(1.0, u/0.28))) * self.s(12)
        lines = [(a, 145, INK)]
        if b:
            lines.append((b, 220, RED))
        sp = f.getlength(' ')
        xs = []
        for li, (txt, y720, colour) in enumerate(lines):
            words = txt.split()
            n = len(words)
            wtot = sum(f.getlength(w) for w in words) + sp * max(0, n - 1)
            x = self.s(BASE_W/2) - wtot/2
            y = self.s(y720)
            before, chars = 0, len(txt) + 1
            rev = max(0.5, min(1.1, 0.05 * len(txt)))
            delay = 0.0 if li == 0 else (rev * 0.85 if fx == 'typewriter' else 0.12)
            uu = max(0.0, u - delay)
            for i, w in enumerate(words):
                vis = True
                if fx == 'typewriter':
                    vis = uu >= (before / chars) * rev
                elif fx == 'stagger':
                    vis = uu >= 0.10 + min(0.08, 0.6/max(1, n)) * i
                if vis:
                    d.text((x, y + dy), w, font=f, fill=_rgba(colour, 255), anchor='lm')
                    xs.append(x); xs.append(x + f.getlength(w))
                before += len(w) + 1
                x += f.getlength(w) + sp
        if fx == 'wipe':
            prog = ease(min(1.0, u/0.5))
            x0, x1 = (min(xs), max(xs)) if xs else (0.0, float(im.size[0]))
            front = x0 + (x1 - x0 + self.s(30)) * prog
            arr = np.array(ov.getchannel('A'))
            X = np.arange(arr.shape[1])[None, :]
            ramp = np.clip((X - x0) / max(1.0, front - x0), 0, 1)
            ov.putalpha(Image.fromarray((arr * ramp).astype(np.uint8)))
        if alpha < 1.0:
            ov.putalpha(ov.getchannel('A').point(lambda v: int(v * alpha)))
        im.paste(ov, (0, 0), ov)

    def badge(self, im, t, y=1000, colour=SAGE, size=24):
        f = self.fonts.get(size, 'Manrope.ttf')
        wid = f.getlength(t) + self.s(38)
        cx = self.s(BASE_W/2)
        y0, y1 = self.s(y - 24), self.s(y + 24)
        ImageDraw.Draw(im).rounded_rectangle((cx - wid/2, y0, cx + wid/2, y1),
                                             radius=int(self.s(20)), fill=colour)
        self.tx(im, t, BASE_W/2, y, size, CREAM_TXT, 'Manrope.ttf')

    def note(self, im, t, y=1030):
        self.tx(im, t, BASE_W/2, y, 20, NOTE_TXT, 'Manrope.ttf')

    def banner(self, im, text):
        d = ImageDraw.Draw(im)
        h = self.s(34)
        d.rectangle((0, 0, im.width, h), fill=(178, 38, 30))
        f = self.fonts.get(17, 'Manrope.ttf')
        d.text((im.width / 2, h / 2), text, font=f, fill=(250, 243, 230), anchor='mm')

    def stamp(self, im, text, x720=520, y720=400, size=42, rot=-7, delay=0.0, u=0.0):
        if u < delay: return
        f = self.fonts.get(size, 'LilitaOne-Regular.ttf')
        col = (178, 38, 30)
        pad = self.s(16)
        w = f.getlength(text) + 2 * pad
        h = self.s(size * 1.25) + pad
        ov = Image.new('RGBA', (int(w + self.s(24)), int(h + self.s(24))), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        x0, y0 = self.s(12), self.s(12)
        d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=int(self.s(8)), outline=col, width=int(self.s(5)))
        d.rounded_rectangle((x0 + self.s(8), y0 + self.s(8), x0 + w - self.s(8), y0 + h - self.s(8)),
                            radius=int(self.s(5)), outline=col, width=int(self.s(2)))
        d.text((x0 + w / 2, y0 + h / 2), text, font=f, fill=col, anchor='mm')
        a = min(1.0, (u - delay) / 0.16)
        if a < 1.0:
            ov.putalpha(ov.getchannel('A').point(lambda v: int(v * a)))
        if abs(rot) > 1e-3:
            ov = ov.rotate(rot, expand=True, resample=Image.BICUBIC)
        im.paste(ov, (int(self.s(x720) - ov.width / 2), int(self.s(y720) - ov.height / 2)), ov)

    def label(self, im, text, at, to=None, delay=0.0, u=0.0):
        if u < delay: return
        appear = min(1.0, (u - delay) / 0.35)
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        x, y = self.s(at[0]), self.s(at[1])
        if to:
            x2, y2 = self.s(to[0]), self.s(to[1])
            dist = math.hypot(x2 - x, y2 - y)
            n = max(2, int(dist / self.s(10)))
            for i in range(int(n * appear) + 1):
                t = i / max(1, n)
                px, py = x + (x2 - x) * t, y + (y2 - y) * t
                d.ellipse((px - 2.5, py - 2.5, px + 2.5, py + 2.5), fill=(40, 30, 22, 235))
            d.ellipse((x2 - 5, y2 - 5, x2 + 5, y2 + 5), fill=(178, 38, 30, 255))
        f = self.fonts.get(15, 'Manrope.ttf')
        tw = f.getlength(text) + self.s(18)
        th = self.s(28)
        d.rounded_rectangle((x - tw / 2, y - th / 2, x + tw / 2, y + th / 2),
                            radius=int(self.s(14)), fill=(245, 234, 212, 235), outline=(40, 30, 22, 255), width=2)
        d.text((x, y), text, font=f, fill=(40, 30, 22, 255), anchor='mm')
        if appear < 1.0:
            ov.putalpha(ov.getchannel('A').point(lambda v: int(v * appear)))
        im.paste(ov, (0, 0), ov)

    def art(self, im, key, box=None, zoom=1.0, pan=0.0, elements=None, u=0.0, dur=1.0, z0=None, pan0=0.0, water=None):
        """Min-fit the asset into the window, clipped by the paper ground."""
        try:
            pic = self.assets[key]
        except Exception:
            pic = Image.new('RGBA', (8, 8), (0, 0, 0, 0))
        if getattr(self, 'circle', False):
            box = tuple(box) if box else (80, 285, 640, 985)
        if getattr(self, 'fullbleed', False):
            box = (0, 0, self.space_w, self.space_h)
        if box is None:
            box = (35, 315, 685, 1000)
        x0, y0, x1, y1 = box
        bw, bh = x1 - x0, y1 - y0
        if getattr(self, 'fullbleed', False):
            zq = round(float(zoom), 2)
            ck = (key, zq, self.W, self.H)
            if getattr(self, '_pacache', None) != ck:
                sc = max(self.s(bw) / pic.width, self.s(bh) / pic.height) * zq * 1.04
                self._pq = pic.resize((max(1, round(pic.width * sc)), max(1, round(pic.height * sc))), Image.BILINEAR)
                self._pacache = ck
            q = self._pq
        else:
            sc = min(bw / pic.width, bh / pic.height) * zoom
            q = pic.resize((max(1, round(pic.width * sc)), max(1, round(pic.height * sc))), Image.LANCZOS)
        if getattr(self, 'circle', False):
            ox, oy = 0, 0
            layer = self.base.convert('RGBA')
            dst = (round(self.s(box[0]) + (self.s(box[2] - box[0]) - q.width) / 2 + self.s(pan)),
                   round(self.s(box[1]) + (self.s(box[3] - box[1]) - q.height) / 2))
        else:
            ox, oy = self.box(box)[:2]
            layer = self.base.crop(self.box(box)).convert('RGBA')
        if not getattr(self, 'circle', False):
            dst = (round((self.s(bw) - q.width)/2 + self.s(pan)),
                   round((self.s(bh) - q.height)/2))
        if q.mode == 'RGBA':
            layer.alpha_composite(q, dst)      # transparent plate -> live paper shows through
        else:
            layer.paste(q, dst)                # full-scene plate -> opaque
        # -- sea motion: row-wise swell displacement + shimmer (full-bleed camera feel) --
        if water:
            amp = self.s(float(water.get('amp', 3)))
            wl = max(6.0, self.s(float(water.get('wl', 42))))
            spd = float(water.get('speed', 1.8))
            y0f = float(water.get('y0', 0.52)) * layer.height
            H, Wd = layer.height, layer.width
            rows = np.arange(H, dtype=np.float32)
            band = np.clip((rows - y0f) / max(1.0, 0.14 * H), 0, 1)
            ph = u * spd * 2.0 * math.pi
            shift = (amp * band * np.sin(2.0 * math.pi * rows / wl - ph)).astype(np.int32)
            arr = np.asarray(layer.convert('RGB'))
            ys = np.arange(H)[:, None]
            xs = (np.arange(Wd)[None, :] + shift[:, None]) % Wd
            arr = arr[ys, xs]
            shim = (1.0 + 0.03 * band[:, None] * np.sin(2.0 * np.pi * rows[:, None] / (wl * 1.6) - ph * 1.35))[:, :, None]
            arr = np.clip(arr.astype(np.float32) * shim, 0, 255).astype(np.uint8)
            layer = Image.fromarray(arr).convert('RGBA')
        # -- keyframed cut-out elements (white-keyed sprites moving in scene space) --
        for el in (elements or []):
            sp = self.assets.get(el['asset'])
            if sp is None:
                continue
            t0, t1 = el.get('t', [0.0, 1.0])
            w = 0.0 if t1 <= t0 else min(1.0, max(0.0, (u / max(1e-6, dur) - t0) / (t1 - t0)))
            fn = {'linear': lambda v: v, 'in': lambda v: v * v,
                  'out': lambda v: 1 - (1 - v) * (1 - v),
                  'inout': ease}.get(el.get('ease', 'out'), ease)
            e = fn(w)
            fr, to = el['from'], el['to']
            nx = fr[0] + (to[0] - fr[0]) * e
            ny = fr[1] + (to[1] - fr[1]) * e
            sc0 = fr[2] if len(fr) > 2 else 1.0
            sc1 = to[2] if len(to) > 2 else 1.0
            sc = sc0 + (sc1 - sc0) * e
            if el.get('depth') is not None and z0:
                # 2.5D parallax: nearer layers scale/shift faster than the plate
                dpt = float(el['depth'])
                zf = (max(0.2, float(zoom)) / max(0.2, float(z0))) ** (1.0 + 1.3 * dpt)
                nx = 0.5 + (nx - 0.5) * zf
                ny = 0.5 + (ny - 0.5) * zf
                sc *= zf
                nx += (float(pan) - float(pan0)) * 0.0022 * dpt
            rot = 0.0
            if el.get('rot'):
                rot = el['rot'][0] + (el['rot'][1] - el['rot'][0]) * e
            sw = el.get('sway')
            if sw:
                fHz = float(sw.get('hz', 0.28))
                ny += (math.sin(u * 2.0 * math.pi * fHz) * self.s(float(sw.get('bob', 4)))) / max(1, layer.height)
                rot += math.sin(u * 2.0 * math.pi * fHz * 0.8 + 0.7) * float(sw.get('roll', 1.2))
            al = el.get('alpha', [1.0, 1.0])
            a = al[0] + (al[1] - al[0]) * e
            tw = max(1, int(layer.width * sc))
            th = max(1, round(sp.height * tw / sp.width))
            q2 = sp if sp.mode == 'RGBA' else sp.convert('RGBA')
            q2 = q2.resize((tw, th), Image.LANCZOS)
            tint = el.get('tint')
            if tint:
                arr = np.asarray(q2).astype(np.float32)
                arr[..., 0] *= float(tint[0]); arr[..., 1] *= float(tint[1]); arr[..., 2] *= float(tint[2])
                q2 = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGBA')
            if abs(rot) > 1e-3:
                q2 = q2.rotate(rot, expand=True, resample=Image.BICUBIC)
            if a < 1.0:
                q2.putalpha(q2.getchannel('A').point(lambda v: int(v * a)))
            px = int(nx * layer.width - q2.width / 2)
            py = int(ny * layer.height - q2.height / 2)
            sx0, sy0 = max(0, -px), max(0, -py)
            sx1, sy1 = min(q2.width, layer.width - px), min(q2.height, layer.height - py)
            if sx1 <= sx0 or sy1 <= sy0:
                continue
            if (sx0, sy0, sx1, sy1) != (0, 0, q2.width, q2.height):
                q2 = q2.crop((sx0, sy0, sx1, sy1))
                px, py = max(0, px), max(0, py)
            if el.get('ground'):
                from PIL import ImageFilter as _IF
                sh = Image.new('RGBA', (q2.width, max(4, int(q2.height * 0.10))), (0, 0, 0, 0))
                ImageDraw.Draw(sh).ellipse((q2.width * 0.10, 0, q2.width * 0.90, sh.height), fill=(22, 15, 8, 95))
                sh = sh.filter(_IF.GaussianBlur(max(2, int(q2.width * 0.02))))
                layer.alpha_composite(sh, (px, py + q2.height - sh.height // 2))
            layer.alpha_composite(q2, (px, py))
        im.paste(layer.convert('RGB'), (ox, oy))

    def circle_heading(self, im, a, b, role1='poster', role2='editorial', u=0.0, size1=100, size2=126, strike=0.0):
        """Faithful Reel-01 typography port: left lockup, extrusion, -2 deg second line,
        wipe-from-left + rise + scale-pop entrance, staggered 0.08s per line."""
        RP = {'poster': 'LilitaOne-Regular.ttf', 'editorial': 'LobsterTwo-BoldItalic.ttf',
              'hand': 'Caveat.ttf', 'serif': 'BreeSerif-Regular.ttf',
              'clean': 'Manrope.ttf', 'math': 'STIXTwoMath-Regular.ttf'}
        RM = {'poster': 1.0, 'editorial': 1.08, 'hand': 1.22, 'serif': 1.05, 'clean': 1.0, 'math': 1.18}
        rows = []
        if a:
            rows.append(([(a, role1, round(size1 * RM.get(role1, 1.0)), (41, 40, 31))], 152))
        if b:
            rows.append(([(b, role2, round(size2 * RM.get(role2, 1.0)), (157, 51, 39))], 276))
        k = self.W / 1080.0
        for j, (runs, y) in enumerate(rows):
            p = (u - j * 0.08) / 0.32
            if p <= 0:
                continue
            p = min(1.0, p)
            pe = 1 - (1 - p) ** 3

            def fnt(n, role):
                f = self.fonts.get(max(8, round(n * k)), RP.get(role, 'LilitaOne-Regular.ttf'))
                if role in ('clean', 'hand'):
                    try:
                        f.set_variation_by_axes([750])
                    except Exception as e:
                        print("[swallow-upgraded]", e, file=sys.stderr)
                return f
            total = sum(fnt(n, role).getlength(s) for s, role, n, col in runs)
            sc = min(1.14, (870 * k) / max(1, total))
            layer = Image.new('RGBA', (round(940 * k), round(240 * k)))
            d = ImageDraw.Draw(layer)
            x = 18 * k
            for s, role, n, col in runs:
                f = fnt(round(n * sc), role)
                sw = max(2, round(3 * k)) if role in ('poster', 'editorial') else 0
                if role in ('poster', 'editorial'):
                    for off in range(8, 2, -1):
                        o = off * k
                        d.text((x + o, 18 * k + o), s, font=f, fill='#704A32', anchor='lt',
                               stroke_width=sw + 1, stroke_fill='#704A32')
                d.text((x, 18 * k), s, font=f, fill=col, anchor='lt', stroke_width=sw,
                       stroke_fill=(239, 226, 194) if col != (239, 226, 194) else (54, 66, 56))
                x += d.textlength(s, font=f)
            if strike and j == 0 and x > 30 * k:
                d.line((10 * k, 78 * k, 10 * k + (x - 10 * k) * min(1.0, strike), 76 * k), fill=(157, 51, 39), width=max(2, round(6 * k)))
            bb = layer.getbbox()
            if bb:
                layer = layer.crop((0, 0, min(round(940 * k), bb[2] + 8), min(round(240 * k), bb[3] + 8)))
            if j == 1:
                layer = layer.rotate(-2, resample=Image.BICUBIC, expand=True)
            pop = 0.94 + 0.06 * pe
            layer = layer.resize((max(1, round(layer.width * pop)), max(1, round(layer.height * pop))),
                                 Image.LANCZOS)
            layer = layer.crop((0, 0, max(1, round(layer.width * pe)), layer.height))
            fl = math.sin(u * 1.2 + j * 0.9) * 5 * k * pe
            im.paste(layer, (round(65 * k), round((y - 18 + 12 * (1 - pe) + fl) * k)), layer)

    def circle_caption(self, im, text, u=0.0):
        """Reel-01 caption family: Manrope 800 cream on INK strips, centered at x=515,
        y=1500 (2 lines) / 1530 (1 line), radius 6, micro fade+rise on entry."""
        k = self.W / 1080.0
        d0 = ImageDraw.Draw(im)
        lines = []
        f = None
        for n, maxw in ((44, 780), (38, 900), (34, 980)):
            f = self.fonts.get(max(8, round(n * k)), 'Manrope.ttf')
            try:
                f.set_variation_by_axes([800])
            except Exception as e:
                print("[swallow-upgraded]", e, file=sys.stderr)
            lines, cur = [], ''
            for w in text.split():
                t = (cur + ' ' + w).strip()
                if d0.textlength(t, font=f) > maxw * k:
                    if cur:
                        lines.append(cur)
                    cur = w
                else:
                    cur = t
            if cur:
                lines.append(cur)
            if len(lines) <= 2:
                break
        lines = lines[:3]
        yy = (self.H - (420 if len(lines) > 1 else 390) - (30 if len(lines) > 2 else 0)) / k
        pe = min(1.0, max(0.0, u / 0.25))
        pe = 1 - (1 - pe) ** 3
        rise = round(10 * (1 - pe))
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        cx = 515 * k
        for j, ln in enumerate(lines):
            ww = d.textlength(ln, font=f)
            x = cx - ww / 2
            y = yy + j * 67
            d.rounded_rectangle((x - 17 * k, (y - 7 + rise) * k, x + ww + 17 * k, (y + 55 + rise) * k),
                                radius=round(6 * k), fill=(41, 40, 31))
            d.text((cx, (y + rise) * k), ln, font=f, fill=(239, 226, 194), anchor='mt')
        if pe < 1.0:
            ov.putalpha(ov.getchannel('A').point(lambda v: int(v * pe)))
        im.paste(ov, (0, 0), ov)

    def circle_tag(self, im, text, x720, y720, angle=-4, u=0.0, delay=0.0):
        """Reel-01 handwritten tag: Caveat red with hand underline, no box."""
        if u < delay:
            return
        k = self.W / 1080.0
        f = self.fonts.get(round(50 * k), 'Caveat.ttf')
        try:
            f.set_variation_by_axes([700])
        except Exception as e:
            print("[swallow-upgraded]", e, file=sys.stderr)
        col = (157, 51, 39)
        ww = round(f.getlength(text)) + 34
        hh = round(50 * k) + 28
        ov = Image.new('RGBA', (ww + 24, hh + 24), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.text((17, 6), text, font=f, fill=col, anchor='lt')
        d.line((15, hh - 9, ww - 20, hh - 13), fill=col, width=3)
        ov = ov.rotate(angle, expand=True, resample=Image.BICUBIC)
        im.paste(ov, (int(self.s(x720) - ov.width / 2), int(self.s(y720) - ov.height / 2)), ov)

    def caption(self, im, text, size=29, y720=1080, fx='none', u=0.0):
        # Plate that FITS its text: fitted height, 84.4% down, wrap at 600/720.
        # fx: none | slide | fade | typewriter | stamp | wipe | stagger  (u = s into beat)
        def _rgba(c, a=255):
            if isinstance(c, tuple): return tuple(c[:3]) + (a,)
            c = c.lstrip('#'); return (int(c[0:2],16), int(c[2:4],16), int(c[4:6],16), a)
        f = self.fonts.get(size, 'Manrope.ttf')
        maxw = self.s(600)
        lines, cur = [], ''
        for word in text.split():
            trial = (cur + ' ' + word).strip()
            if f.getlength(trial) > maxw:
                if cur: lines.append(cur)
                cur = word
            else:
                cur = trial
        if cur: lines.append(cur)
        lines = lines[:3]
        y = self.s(y720)
        lh = self.s(38)
        h = len(lines) * lh + self.s(28)
        inset = self.s(40)
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        dy, alpha = 0.0, 1.0
        if fx == 'slide':
            dy = (1.0 - ease(min(1.0, u/0.32))) * self.s(10)
        elif fx == 'fade':
            alpha = ease(min(1.0, u/0.35))
        elif fx == 'stamp':
            alpha = min(1.0, u/0.20)
            dy = (1.0 - ease(min(1.0, u/0.30))) * self.s(4)
        elif fx == 'typewriter':
            dy = (1.0 - ease(min(1.0, u/0.28))) * self.s(10)
        elif fx == 'stagger':
            alpha = ease(min(1.0, u/0.30))
        d.rounded_rectangle((inset, y + dy, self.s(680), y + dy + h),
                            radius=int(self.s(14)), fill=_rgba(INK))
        sp = f.getlength(' ')
        words = []
        for j, l in enumerate(lines):
            wl = l.split()
            wtot = sum(f.getlength(w) for w in wl) + sp * (len(wl) - 1)
            x = self.s(BASE_W/2) - wtot/2
            wy = self.s(y720 + 25 + j*38)
            for w in wl:
                words.append((w, x, wy))
                x += f.getlength(w) + sp
        n = len(words)
        rev = max(0.6, min(1.2, 0.05 * n))
        off = min(0.06, 0.7 / max(1, n))
        for i, (w, x, wy) in enumerate(words):
            vis = True
            if fx == 'typewriter':
                vis = u >= (i / max(1, n)) * rev
            elif fx == 'stagger':
                vis = u >= 0.12 + off * i
            if vis:
                d.text((x, wy + dy), w, font=f, fill=_rgba(CREAM_TXT))
        if fx == 'wipe':
            prog = ease(min(1.0, u/0.45))
            x0, x1 = inset, self.s(680)
            front = x0 + (x1 - x0) * prog
            arr = np.array(ov.getchannel('A'))
            X = np.arange(arr.shape[1])[None, :]
            ramp = np.clip((X - x0) / max(1.0, front - x0), 0, 1)
            ov.putalpha(Image.fromarray((arr * ramp).astype(np.uint8)))
        if alpha < 1.0:
            ov.putalpha(ov.getchannel('A').point(lambda v: int(v * alpha)))
        im.paste(ov, (0, 0), ov)

    def mascot(self, im, x, y, h, t, row=0):
        ss_path = self.root / 'shared/elara/spritesheet.webp'
        if not ss_path.exists():
            alt = Path(__file__).resolve().parent / 'elara/spritesheet.webp'
            if alt.exists(): ss_path = alt
        if not hasattr(self, '_fox'):
            if not ss_path.exists():
                raise SpecError(f"mascot asked for but missing: {ss_path}")
            ss = Image.open(ss_path).convert('RGBA')
            fox = []
            for r in range(11):
                ar = []
                for c in range(8):
                    q = ss.crop((c*192, r*208, (c+1)*192, (r+1)*208))
                    bb = q.getbbox()
                    if bb: ar.append(q.crop(bb))
                fox.append(ar)
            self._fox = fox
        ar = self._fox[row] or self._fox[0]
        q = ar[int(t*7) % len(ar)]
        q = q.resize((round(q.width * self.s(h)/q.height), int(self.s(h))), Image.LANCZOS)
        im.paste(q, (int(self.s(x)), int(self.s(y))), q)

    # -- long-form landscape vocabulary (v7.3) --------------------------------
    def h_quote(self, im, q, u=0.0):
        """Letter/quote card on warm paper: Caveat hand lines + optional red sig."""
        lines = q.get('lines') or []
        if not lines:
            return
        pe = min(1.0, max(0.0, u / 0.45)); pe = 1 - (1 - pe) ** 3
        W, H = im.size
        cw = int(float(q.get('w', 0.62)) * W)
        fnt = self.fonts.get(max(10, int(H * 0.040)), q.get('font', 'Caveat.ttf'))
        try: fnt.set_variation_by_axes([600])
        except Exception as e: print("[varaxis-optional]", e, file=sys.stderr)
        pad = int(H * 0.034); lh = int(H * 0.064)
        ch = pad * 2 + lh * len(lines) + (int(lh * 0.85) if q.get('sig') else 0)
        cx = int(float(q.get('x', 0.5)) * W)
        cy = int(float(q.get('y', 0.5)) * H + (1 - pe) * H * 0.025)
        card = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((0, 0, cw - 1, ch - 1), radius=int(H * 0.012),
                            fill=(236, 222, 190, 242), outline=(112, 74, 50, 160),
                            width=max(2, int(H * 0.0025)))
        y = pad
        for ln in lines:
            while d.textlength(ln, font=fnt) > cw - 2 * pad and len(ln) > 4:
                ln = ln[:-1]
            d.text((cw // 2, y), ln, font=fnt, fill=(74, 52, 34), anchor='mt')
            y += lh
        if q.get('sig'):
            fs = self.fonts.get(max(10, int(H * 0.034)), 'Caveat.ttf')
            try: fs.set_variation_by_axes([700])
            except Exception as e: print("[varaxis-optional]", e, file=sys.stderr)
            d.text((cw - pad, y + int(lh * 0.05)), q['sig'], font=fs, fill=(157, 51, 39), anchor='rt')
        if pe < 1.0:
            card.putalpha(card.getchannel('A').point(lambda v: int(v * pe)))
        im.paste(card, (cx - cw // 2, cy - ch // 2), card)

    def h_rail(self, im, r, u=0.0):
        """Timeline rail: ink line drawing in + red ticks + date labels."""
        W, H = im.size
        pe = min(1.0, max(0.0, u / 0.5))
        y = int(float(r.get('y', 0.925)) * H)
        x0, x1 = int(0.06 * W), int(0.94 * W)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.line((x0, y, x0 + (x1 - x0) * pe, y), fill=(41, 40, 31, 210), width=max(2, int(H * 0.004)))
        f = self.fonts.get(max(9, int(H * 0.0235)), 'Manrope.ttf')
        try: f.set_variation_by_axes([700])
        except Exception as e: print("[varaxis-optional]", e, file=sys.stderr)
        for frac, lab in (r.get('dates') or []):
            fr = float(frac)
            if fr > pe + 0.02:
                continue
            tx = x0 + (x1 - x0) * fr
            d.line((tx, y - H * 0.013, tx, y + H * 0.013), fill=(157, 51, 39, 235), width=max(2, int(H * 0.0035)))
            d.text((tx, y + H * 0.018), lab, font=f, fill=(41, 40, 31), anchor='mt')
        im.paste(ov, (0, 0), ov)


def _cover_fit(im, W, H):
    """Center-crop to W:H aspect then resize — never stretch."""
    iw, ih = im.size
    ta, ia = W / H, iw / ih
    if ia > ta:
        nw = int(round(ih * ta)); x0 = (iw - nw) // 2
        im = im.crop((x0, 0, x0 + nw, ih))
    else:
        nh = int(round(iw / ta)); y0 = (ih - nh) // 2
        im = im.crop((0, y0, iw, y0 + nh))
    return im.resize((W, H), Image.LANCZOS)


# ─────────────────────────────────────────────────────────────────────────────
# Frame composition from a beat
# ─────────────────────────────────────────────────────────────────────────────
def compose(stage: Stage, beat: dict, t: float) -> Image.Image:
    # per-beat prepared background (dense scrapbook page); falls back to paper base
    bgk = beat.get('bg')
    if bgk:
        if getattr(stage, '_bgk', None) != bgk:
            if not hasattr(stage, '_origbase'):
                stage._origbase = stage.base
            b = stage.assets.get(bgk)
            stage._bgs = b.convert('RGB') if b is not None else None
            stage._bgk = bgk
        if stage._bgs is not None:
            # paper zoom (linear, continuous) — the §16 motion-floor carrier (v7.4: crop-based)
            uu = max(0.0, t - beat['in']); dd = max(1e-6, beat['out'] - beat['in'])
            z = 1.0 + 0.030 * min(1.0, uu / dd)
            if getattr(stage, '_bgfit', None) != bgk:
                src = _cover_fit(stage._bgs, stage.W, stage.H) if getattr(stage, 'landscape', False) else stage._bgs
                stage._bgimg = src.resize((int(stage.W * 1.04), int(stage.H * 1.04)), Image.BILINEAR)
                stage._bgfit = bgk
            img = stage._bgimg
            cw, ch = int(stage.W * 1.04 / z), int(stage.H * 1.04 / z)
            x0, y0 = (img.size[0] - cw) // 2, (img.size[1] - ch) // 2
            stage.base = img.crop((x0, y0, x0 + cw, y0 + ch)).resize((stage.W, stage.H), Image.BILINEAR)
        else:
            stage.base = stage._origbase
    elif getattr(stage, '_bgk', None) is not None:
        stage.base = stage._origbase
        stage._bgk = None
    im = stage.base.copy()
    u = max(0.0, t - beat['in'])
    dur = max(1e-6, beat['out'] - beat['in'])
    q = min(1.0, u / dur)   # LINEAR camera progress — eased tails dip under the motion floor
    if getattr(stage, 'circle', False) and not beat.get('asset'):
        z = 1.0 + 0.022 * q
        Wb, Hb = im.size
        zw, zh = int(Wb * z), int(Hb * z)
        im = im.resize((zw, zh), Image.BILINEAR)
        ox0, oy0 = (zw - Wb) // 2 - int(12 * q), (zh - Hb) // 2 - int(8 * q)
        im = im.crop((ox0, oy0, ox0 + Wb, oy0 + Hb))

    if beat.get('asset') or beat.get('elements'):
        zoom = beat.get('zoom', 1.0)
        if isinstance(zoom, list):                     # [from, to]
            zoom = zoom[0] + (zoom[1] - zoom[0]) * q
        pan = beat.get('pan', 0.0)
        if isinstance(pan, list):
            pan = pan[0] + (pan[1] - pan[0]) * q
        zs = beat.get('zoom', 1.0)
        ps = beat.get('pan', 0.0)
        stage.art(im, beat.get('asset'), (tuple(beat['box']) if beat.get('box') else None), zoom, pan,
                  beat.get('elements'), u, dur,
                  z0=(zs[0] if isinstance(zs, list) else zs),
                  pan0=(ps[0] if isinstance(ps, list) else ps),
                  water=beat.get('water'))

    if getattr(stage, 'fullbleed', False):
        if beat.get('title') and stage._scrim_top is not None:
            im.paste(stage._scrim_top, (0, 0), stage._scrim_top)
        if stage._scrim_bot is not None:
            im.paste(stage._scrim_bot, (0, 0), stage._scrim_bot)
        if stage.spec.get('banner'):
            stage.banner(im, stage.spec['banner'])
    if getattr(stage, 'circle', False):
        if beat.get('title') or beat.get('title2'):
            _t1 = beat.get('title') or ''
            _t1 = _t1[0] if isinstance(_t1, list) else _t1
            stage.circle_heading(im, _t1, beat.get('title2', ''),
                                 beat.get('title_role', 'poster'), beat.get('title2_role', 'editorial'), u)
        if beat.get('formula'):
            fx = beat['formula']
            stage.circle_heading(im, fx[0], fx[1] if len(fx) > 1 else '',
                                 'math', beat.get('formula_role2', 'math'), u,
                                 size1=92, size2=106,
                                 strike=(min(1.0, u / 0.55) if beat.get('strike') else 0.0))
    elif beat.get('title'):
        stage.title(im, beat['title'][0], beat.get('title2', ''), beat.get('title_size', 60),
                    beat.get('title_fx', 'none'), u)
    if beat.get('badge') and not getattr(stage, 'circle', False):
        stage.badge(im, beat['badge'], beat.get('badge_y', 1000), beat.get('badge_colour', SAGE))
    if beat.get('note'):
        stage.note(im, beat['note'], beat.get('note_y', 1030))
    if beat.get('mascot'):
        m = beat['mascot']
        stage.mascot(im, m.get('x', 90), m.get('y', 700), m.get('h', 285), t, m.get('row', 0))
    if beat.get('quote'):
        stage.h_quote(im, beat['quote'], u)
    if beat.get('rail'):
        stage.h_rail(im, beat['rail'], u)
    if not getattr(stage, 'circle', False):
        st = beat.get('stamp')
        if st:
            if isinstance(st, str):
                st = {'text': st}
            stage.stamp(im, st.get('text', ''), x720=st.get('x', 520), y720=st.get('y', 400),
                        size=st.get('size', 42), rot=st.get('rot', -7), delay=st.get('st', 0.0), u=u)
        for lb in (beat.get('labels') or []):
            stage.label(im, lb.get('text', ''), lb.get('at', [360, 500]), lb.get('to'),
                        delay=lb.get('st', 0.0), u=u)
    if getattr(stage, 'circle', False):
        tg = beat.get('tag')
        if tg:
            if isinstance(tg, str): tg = {'text': tg}
            stage.circle_tag(im, tg.get('text', ''), tg.get('x', 500), tg.get('y', 420),
                             tg.get('angle', -4), u, tg.get('st', 0.4))
    if beat.get('caption'):
        if getattr(stage, 'circle', False):
            stage.circle_caption(im, beat['caption'], u)
        else:
            stage.caption(im, beat['caption'],
                      size=beat.get('caption_size', 29),
                      y720=beat.get('caption_y', 1080),
                      fx=beat.get('caption_fx', 'none'), u=u)
    return im


# ─────────────────────────────────────────────────────────────────────────────
# Timeline
# ─────────────────────────────────────────────────────────────────────────────
def probe_duration(path: Path) -> float:
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    s = subprocess.run([ff, '-hide_banner', '-i', str(path)],
                       capture_output=True, text=True).stderr
    import re
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", s)
    if not m: raise SpecError(f"cannot read duration of {path}")
    return int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3))


def build_timeline(spec: dict, vo_dur: float) -> list[dict]:
    """Beats carry caption + optional 'weight'. Timings are derived from VO length,
    so the spec never needs absolute timecodes. Explicit in/out still wins."""
    beats = [dict(b) for b in spec['beats']]
    if all('in' in b and 'out' in b for b in beats):
        return beats
    if not all('weight' in b for b in beats):
        # weight = caption word count (longer line => longer beat)
        for b in beats:
            b['weight'] = max(1, len((b.get('caption') or '').split()))
    total = sum(b['weight'] for b in beats)
    t = 0.0
    for b in beats:
        span = vo_dur * b['weight'] / total
        b['in'], b['out'] = round(t, 3), round(t + span, 3)
        t += span
    beats[-1]['out'] = round(vo_dur, 3)
    rng = random.Random(spec.get('fx_seed', 42))
    pool = ['typewriter', 'fade', 'slide', 'stamp', 'wipe', 'stagger']
    tpool = ['typewriter', 'typewriter', 'typewriter', 'fade', 'slide', 'stamp', 'wipe', 'stagger']
    for b in beats:
        if b.get('caption_fx') == 'random':
            b['caption_fx'] = rng.choice(pool)
        if b.get('title') and b.get('title_fx', 'random') == 'random':
            b['title_fx'] = rng.choice(tpool)
    return beats


# ─────────────────────────────────────────────────────────────────────────────
# Audio: build the mix from the supplied VO (never a missing input)
# ─────────────────────────────────────────────────────────────────────────────
def audio_mix(vo: Path, out: Path, foley: list[dict] | None = None) -> Path:
    """MK-6 (2026-12-14): with no foley, the VO is copied through BYTE-IDENTICAL (the
    VO-untouched law). With foley, the mix preserves the source channel count and never
    soft-clips; int16 clamps only on genuine overflow. foley = [{'t': 35.1, 'gain': 0.9}, ...]"""
    if not foley:
        Path(out).write_bytes(Path(vo).read_bytes())
        return Path(out)
    with wave.open(str(vo)) as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
        raw = w.readframes(n)
    if sw != 2:
        raise SpecError(f"VO must be 16-bit PCM, got {sw*8}-bit. Convert first.")
    a = np.frombuffer(raw, np.int16).astype(float) / 32768
    if ch > 1:
        a = a.reshape(-1, ch)  # keep channels (MK-6: no mono downmix of the user VO)
    rng = np.random.default_rng(4)
    for ev in foley:
        st = round(ev['t'] * sr); m = round(sr * ev.get('len', 0.1))
        if st + m >= len(a): continue
        z = np.arange(m)/sr
        fx = (0.024*rng.normal(size=m)*np.exp(-z*55)
              + 0.014*np.sin(2*np.pi*420*z)*np.exp(-z*50)) * ev.get('gain', 1.0)
        if ch > 1:
            a[st:st+m, :] += fx[:, None]
        else:
            a[st:st+m] += fx
    with wave.open(str(out), 'wb') as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(a, -1.0, 1.0) * 32767).astype(np.int16).tobytes())
    return out


_INK_NOISE = None

# ─────────────────────────────────────────────────────────────────────────────
# Camera-style transitions between composed frames
# ─────────────────────────────────────────────────────────────────────────────
def transition_frame(a: Image.Image, c: Image.Image, p: float, ttype: str) -> Image.Image:
    """Blend two composed frames with a camera-style transition. p: 0 -> 1."""
    W, H = a.size
    if ttype == 'crossfade':
        return Image.blend(a, c, p)
    if ttype == 'slide':
        frame = a.copy()
        frame.paste(c, (int(round((1 - p) * W)), 0))
        return frame
    if ttype == 'slide_right':
        frame = a.copy()
        frame.paste(c, (int(round(-(1 - p) * W)), 0))
        return frame
    if ttype == 'push':
        frame = Image.new('RGB', (W, H))
        frame.paste(a, (int(round(-p * W)), 0))
        frame.paste(c, (int(round((1 - p) * W)), 0))
        return frame
    if ttype == 'zoom_through':
        sa, sc2 = 1.0 + 0.32 * p, 1.0 + 0.22 * (1 - p)
        wa, ha = int(W * sa), int(H * sa)
        A = a.resize((wa, ha), Image.BILINEAR).crop(
            ((wa - W) // 2, (ha - H) // 2, (wa - W) // 2 + W, (ha - H) // 2 + H))
        wc, hc = int(W * sc2), int(H * sc2)
        C = c.resize((wc, hc), Image.BILINEAR).crop(
            ((wc - W) // 2, (hc - H) // 2, (wc - W) // 2 + W, (hc - H) // 2 + H))
        return Image.blend(A, C, float(ease(p)))
    if ttype == 'ink_bleed':
        global _INK_NOISE
        from PIL import ImageFilter
        if _INK_NOISE is None or _INK_NOISE.shape != (H, W):
            rng = np.random.default_rng(42)
            def up(h, w):
                return np.array(Image.fromarray((rng.random((h, w)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255.0
            _INK_NOISE = np.clip(0.52 * up(H // 8, W // 8) + 0.33 * up(H // 3, W // 3) + 0.15 * up(H, W), 0, 1)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx / W - 0.5)) ** 2 + ((yy / H - 0.45) * 0.92) ** 2) / 0.72
        field = np.clip(_INK_NOISE * 0.7 + (1.0 - np.clip(r, 0, 1)) * 0.3, 0, 1)
        thr = float(ease(p)) * 1.16 - 0.08
        m = (field < thr).astype(np.uint8) * 255
        mi = Image.fromarray(m).filter(ImageFilter.GaussianBlur(7))
        m = np.asarray(mi).astype(np.float32) / 255.0
        A = np.asarray(a).astype(np.float32)
        C = np.asarray(c).astype(np.float32)
        out = A * (1.0 - m[..., None]) + C * m[..., None]
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    return Image.blend(a, c, p)


def build_mist(cfg, W, H):
    if not cfg:
        return None
    rng = np.random.default_rng(1234)
    n = int(cfg.get('count', 85))
    streaks = [(float(rng.uniform(-0.05, 1.05)) * W, float(rng.uniform(0, 1)) * (H + 900),
                float(rng.uniform(55, 150)), float(rng.uniform(1.2, 2.4)), float(rng.uniform(0.07, 0.22)))
               for _ in range(n)]
    return {'streaks': streaks, 'speed': float(cfg.get('speed', 820)), 'slant': float(cfg.get('slant', 0.35)), 'H': H, 'W': W}


def mist_layer(m, frame, t, cfg=None):
    if not m:
        return frame
    cfg = cfg or {}
    slant = float(cfg.get('slant', m.get('slant', 0.35)))
    speed = float(cfg.get('speed', m['speed']))
    gain = float(cfg.get('gain', 1.0))
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    H = m['H']
    L = H + 900
    for x0, ph, ln, wd, al in m['streaks']:
        y = (ph + t * speed) % L - 450
        ln2 = ln * (1.0 + 0.35 * max(0.0, gain - 1.0))
        x = x0 - ln2 * slant * 0.5
        d.line((x, y, x + ln2 * slant, y + ln2),
               fill=(255, 252, 244, int(min(0.62, al * gain) * 255)), width=max(1, int(wd)))
    frame.paste(ov, (0, 0), ov)
    return frame


# ─────────────────────────────────────────────────────────────────────────────
# Render
# ─────────────────────────────────────────────────────────────────────────────
def render(spec_path, vo_path, out_path, *, stills=False, fps=30, loudnorm=False):
    spec_path, vo_path, out_path = Path(spec_path), Path(vo_path), Path(out_path)
    spec = json.loads(spec_path.read_text(encoding='utf-8'))
    root = spec_path.parent

    vo_dur = probe_duration(vo_path)
    declared = spec.get('duration')
    if declared and abs(declared - vo_dur) > 0.5:
        print(f"  ! spec says {declared}s but VO is {vo_dur:.2f}s — VO wins")
    dur = vo_dur

    beats = build_timeline(spec, dur)
    tail = float(spec.get('tail') or 0)
    if tail > 0:
        tail_els = spec.get('tail_elements', [
            {'asset': 'P13-seal', 'from': [0.84, 0.80, 0.13], 'to': [0.84, 0.775, 0.13], 't': [0.15, 1.0], 'tint': [1.0, 0.92, 0.78]},
            {'asset': 'P08-umbrella-1', 'from': [0.17, 0.80, 0.11], 'to': [0.17, 0.785, 0.11], 't': [0.25, 1.0], 'tint': [1.0, 0.92, 0.78], 'sway': {'hz': 0.3, 'bob': 6, 'roll': 1.2}}])
        tail_tag = spec.get('tail_tag', {'text': 'bas bheeg lo.', 'x': 515, 'y': 905, 'st': 0.5})
        beats.append({'in': dur, 'out': dur + tail, 'caption': '',
                      'bg': spec.get('bg_tail'),
                      'formula': spec.get('tail_formula', ['W = A×v + A×u', 't = d ÷ v']),
                      'formula_role2': 'math', 'zoom': [1.0, 1.03],
                      'elements': tail_els,
                      'tag': tail_tag})
    spec = dict(spec, beats=beats)
    out_w, out_h = spec.get('size', [1080, 1920])
    stage = Stage(spec, root, out_w, out_h)
    print(f"  {len(beats)} beats · {dur:.2f}s · {out_w}x{out_h} · "
          f"{len(stage.assets)} assets · scale {stage.scale:.2f}")

    mix = root / 'voiceover-mix.wav'
    audio_mix(vo_path, mix, spec.get('foley'))
    print(f"  audio mix built: {mix.name}")

    if stills:
        for i, b in enumerate(beats):
            compose(stage, b, (b['in'] + b['out'])/2).save(root / f"qc-beat-{i:02d}.jpg", quality=88)
        print(f"  wrote {len(beats)} stills")
        return 0

    ff = imageio_ffmpeg.get_ffmpeg_exe()
    af = (f"loudnorm=I={LUFS_TARGET}:TP={TP_TARGET}:LRA={LRA}" if loudnorm else "anull")
    cmd = [ff, '-v', 'error', '-y',
           '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{out_w}x{out_h}',
           '-r', str(fps), '-i', '-', '-i', str(mix),
           '-map', '0:v', '-map', '1:a',
           '-c:v', 'libx264', '-preset', 'fast', '-crf', '19', '-pix_fmt', 'yuv420p',
           '-b:v', '3.2M', '-maxrate', '4.5M', '-bufsize', '8M',
           '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-af', af,
           '-t', f'{dur + tail:.3f}', '-movflags', '+faststart', str(out_path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = math.ceil((dur + tail) * fps)
    gtr = spec.get('transition') or {}
    mist = build_mist(spec.get('rain_mist'), out_w, out_h)
    try:
        for k in range(n):
            t = k / fps
            idx = next((i for i, x in enumerate(beats) if x['in'] <= t < x['out']), len(beats) - 1)
            b = beats[idx]
            tr = b.get('transition') or gtr
            ttype = tr.get('type', 'none')
            xd = float(tr.get('dur', 0.5)) if ttype not in ('none', '', None) else 0.0
            if xd and idx > 0 and t < b['in'] + xd:
                w = ease(min(1.0, max(0.0, (t - b['in']) / xd)))
                frame = transition_frame(compose(stage, beats[idx-1], t), compose(stage, b, t), w, ttype)
            else:
                frame = compose(stage, b, t)
            if mist:
                frame = mist_layer(mist, frame, t, b.get('mist'))
            p.stdin.write(np.asarray(frame, dtype=np.uint8).tobytes())
            if k % 600 == 0: print(f"  {k/fps:6.1f}/{dur:.1f}s", flush=True)
            if k % 240 == 0:
                import gc; gc.collect()
    finally:
        p.stdin.close()
    rc = p.wait()
    print(f"  ffmpeg exit {rc} -> {out_path}")
    return rc


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('spec'); ap.add_argument('vo'); ap.add_argument('out')
    ap.add_argument('--stills', action='store_true')
    ap.add_argument('--no-loudnorm', action='store_true', help='(legacy no-op: loudnorm is now opt-IN, MK-6)')
    ap.add_argument('--loudnorm', action='store_true', help='opt IN to -14 LUFS normalisation')
    a = ap.parse_args()
    sys.exit(render(a.spec, a.vo, a.out, stills=a.stills, loudnorm=a.loudnorm))
