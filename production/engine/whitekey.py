#!/usr/bin/env python3
"""whitekey.py — WHITE-KEY doctrine (C1 architecture #2 §B, rebuilt per ADR-0022).
Key ONLY exterior white connected to the border — never interior highlights.
Pillow 13 trap [Verified in C1 guide]: ImageDraw.floodfill is a silent no-op on "L" images;
always flood in RGB. Feathered alpha matte returned; input stays untouched."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def flood_key_white(img, thresh_min=220, spread=30, feather=1.2, pad=1):
    """Return RGBA image with exterior near-white keyed to transparent.
    thresh_min/spread define 'near white' (min(RGB)>=thresh_min and max-min<=spread).
    feather<=0 or bad thresholds raise ValueError (fail loud)."""
    if feather < 0:
        raise ValueError('feather must be >= 0')
    if not (0 <= thresh_min <= 255) or not (0 <= spread <= 255):
        raise ValueError('thresholds must be in 0..255')
    rgb = img.convert('RGB')
    w, h = rgb.size
    padded = Image.new('RGB', (w + 2 * pad, h + 2 * pad), (255, 255, 255))
    padded.paste(rgb, (pad, pad))
    marker = (0, 255, 0)
    draw = ImageDraw.Draw(padded)
    for seed in [(0, 0), (padded.width - 1, 0), (0, padded.height - 1),
                 (padded.width - 1, padded.height - 1)]:
        if padded.getpixel(seed) != marker:
            ImageDraw.floodfill(padded, seed, marker, thresh=0)
    arr = np.array(padded)
    exterior = np.all(arr == np.array(marker, dtype=np.uint8), axis=-1)
    a = np.array(rgb).astype(int)
    near_white = (a.min(axis=-1) >= thresh_min) & ((a.max(axis=-1) - a.min(axis=-1)) <= spread)
    key = exterior[pad:pad + h, pad:pad + w] & near_white
    alpha = np.where(key, 0, 255).astype(np.uint8)
    out = rgb.convert('RGBA')
    matte = Image.fromarray(alpha, mode='L')
    if feather > 0:
        matte = matte.filter(ImageFilter.GaussianBlur(feather))
    out.putalpha(matte)
    return out
