import os as _os
from pathlib import Path as _Path
#!/usr/bin/env python3
"""type_layers.py — STEP 2b first-class TYPE LAYERS (STUDIO-LOOK).
Type/tags become scored layers instead of per-demo hardcoded placements.
Contract: docs/STUDIO-LOOK-STEP2B-TYPE-LAYERS-SPEC.md.

- render_type_layer(spec, progress, frame_size) -> (H,W,4) PREMULTIPLIED f4 full-frame layer.
- composite_type(frame, items, coeffs, frame_size) -> frame with type layers over()ed.
- Fonts pinned by filename from /home/user/.local/share/fonts (LilitaOne titles, Manrope body).
- Type is NEVER hatched (engraving = plates only) — enforced here and in layer-check.mjs.
- Arrow glyphs auto-map: '->' renders as '→'.
- Fade law: a = clamp((progress - in.u) / in.dur) (eased per in.ease), times out fade;
  progress = speed-integral u normally, BEAT-LINEAR on stillness beats (caller decides).
- Deterministic: pure function of (spec, progress); PIL rasterisation pinned by host PIL.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT_DIR = next((d for d in (_os.environ.get('STUDIO_FONTS'),
    str(_Path(__file__).resolve().parents[2] / 'kits/airplane-remotion-kit/public/fonts'),
    str(_Path.home() / '.local/share/fonts'), '/home/user/.local/share/fonts')
    if d and _os.path.isfile(_os.path.join(d, 'LilitaOne-Regular.ttf'))), '/home/user/.local/share/fonts')
PINNED_FONTS = ('LilitaOne-Regular.ttf', 'Manrope.ttf')


def tag(text, w, h, font_file, size, ink=(58, 40, 24), bg=(244, 236, 214, 232), border_px=3):
    """Low-level type rasteriser (moved verbatim from solar_demo — pixel identity kept).
    Returns straight RGBA f4 (w, h, 4)."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 10, fill=bg, outline=(58, 40, 24, 200), width=border_px)
    fnt = ImageFont.truetype(os.path.join(FONT_DIR, font_file), size)
    d.text((w / 2, h / 2), text, font=fnt, fill=ink, anchor='mm')
    return np.asarray(im, 'f4')


def arrows(text):
    """Arrow glyph auto-map: '->' renders as '→' (binding)."""
    return text.replace('->', '\u2192')


def _ease(p, name):
    p = min(1.0, max(0.0, p))
    if name == 'smoothstep':
        return p * p * (3 - 2 * p)
    return p  # linear (default clamp)


def _ink(spec):
    if 'ink' in spec:
        return tuple(spec['ink'])
    fill = spec.get('fill', '#3A2818')
    if isinstance(fill, str) and fill.startswith('#'):
        h = fill[1:]
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (58, 40, 24)


def layer_alpha(spec, progress):
    """Fade law: in ramp x out hold-and-fade, eased per spec."""
    ins = spec.get('in', {'u': 0.0, 'dur': 0.25})
    a = _ease((progress - float(ins.get('u', 0.0))) / max(1e-9, float(ins.get('dur', 0.25))),
              ins.get('ease', 'smoothstep'))
    outs = spec.get('out')
    if outs:
        a *= 1.0 - _ease((progress - float(outs.get('u', 1.0))) / max(1e-9, float(outs.get('dur', 0.15))),
                         outs.get('ease', 'smoothstep'))
    return min(1.0, max(0.0, a))


def validate_type_spec(spec):
    """Raise ValueError on contract violations (font pin, hatch law)."""
    if spec.get('kind') != 'type':
        raise ValueError(f'kind must be type, got {spec.get("kind")}')
    if spec.get('font') not in PINNED_FONTS:
        raise ValueError(f'font not pinned: {spec.get("font")} (pinned: {PINNED_FONTS})')
    for key in ('hatch', 'hatch_mode', 'hatch_px'):
        if key in spec or key in (spec.get('motion') or {}):
            raise ValueError(f'type layers are NEVER hatched (found {key})')
    box = spec.get('box')
    if not (isinstance(box, (list, tuple)) and len(box) == 4):
        raise ValueError('box must be [x, y, w, h]')
    if box[2] <= 0 or box[3] <= 0:
        raise ValueError('box w/h must be positive')


def render_type_layer(spec, frame_size=(1920, 1080), progress=1.0):
    """Render one scored type layer -> (H, W, 4) PREMULTIPLIED f4, full frame.
    Tag canvas = exactly (box w, h); placed at box (x, y); faded per the fade law."""
    validate_type_spec(spec)
    x, y, w, h = [int(v) for v in spec['box']]
    W, H = frame_size
    canvas = tag(arrows(spec['text']), w, h, spec['font'], int(spec['size_px']),
                 ink=_ink(spec),
                 bg=tuple(spec.get('bg', (244, 236, 214, 232))),
                 border_px=int(spec.get('border_px', 3)))
    a = layer_alpha(spec, progress)
    out = np.zeros((H, W, 4), 'f4')
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return out
    src = canvas[y0 - y:y1 - y, x0 - x:x1 - x]
    al = (src[..., 3:4] / 255.0) * a
    out[y0:y1, x0:x1, :3] = src[..., :3] * al          # premultiplied
    out[y0:y1, x0:x1, 3:4] = src[..., 3:4] * a
    return out


def composite_type(frame, items, coeffs, frame_size=(1920, 1080)):
    """Composite scored type layers onto an RGB f4 frame.
    items: [(spec, progress)]; coeffs: the PIL AFFINE 6-tuple of the layer's
    FULL-FRAME depth group (type rides group parallax at its depth — never per-sprite box).
    Composited with over() AFTER cards of the same depth (caller order)."""
    from d4_slice import over
    W, H = frame_size
    for spec, prog in items:
        if prog is None or prog <= 0.0:
            continue
        lay = render_type_layer(spec, frame_size, prog)
        if lay[..., 3].max() <= 0:
            continue
        lay_img = Image.fromarray(np.clip(lay, 0, 255).astype('u1')).transform(
            (W, H), Image.AFFINE, coeffs, Image.BICUBIC)
        frame = over(np.asarray(lay_img, 'f4'), frame)
    return frame
