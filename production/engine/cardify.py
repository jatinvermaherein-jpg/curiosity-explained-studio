import os as _os
PRODUCTIONS = _os.environ.get('STUDIO_PRODUCTIONS', '/home/user/productions')
#!/usr/bin/env python3
"""Card-ify diagram sprites: re-cut clean (no baked shadow) + paper backing -> opaque
pinned-diagram cards. Staged swaps = cover trick (later card hides earlier)."""
from PIL import Image, ImageFilter, ImageDraw
import numpy as np

A = (PRODUCTIONS + '/wrinkly-fingers/artwork')

def key_white(im):
    im = im.convert('RGBA')
    arr = np.asarray(im, np.float32)
    mn = arr[..., :3].min(axis=2)
    a = np.clip((248.0 - mn) / 43.0, 0, 1) * 255
    out = arr.copy(); out[..., 3] = a
    return Image.fromarray(out.astype(np.uint8))

def cardify(sheet, box, name, pad=6, cw=None, ch=None):
    x0, y0, x1, y1 = box
    sp = key_white(sheet.crop((max(0, x0 - pad), max(0, y0 - pad), x1 + pad, y1 + pad)))
    bb = sp.getbbox()
    if bb: sp = sp.crop(bb)
    w, h = sp.size
    # FIXED canvas per family -> staged swaps fully cover each other
    W = cw or (w + 48)
    H = ch or (h + 48)
    card = Image.new('RGBA', (W, H), (245, 234, 212, 255))
    d = ImageDraw.Draw(card)
    d.rectangle((1, 1, W - 2, H - 2), outline=(112, 74, 50, 170), width=3)
    card.paste(sp, ((W - w) // 2, (H - h) // 2), sp)
    m = card.getchannel('A').filter(ImageFilter.GaussianBlur(8))
    sh = Image.new('RGBA', card.size, (30, 24, 18, 0))
    sh.putalpha(m.point(lambda v: int(v * 0.28)))
    canvas = Image.new('RGBA', (card.width + 16, card.height + 16), (0, 0, 0, 0))
    canvas.paste(sh, (10, 10), sh)
    canvas.paste(card, (0, 0), card)
    canvas.save(f'{A}/{name}.png')
    print(name, canvas.size)

P6 = Image.open(f'{A}/P6b-nerve-vessel-sheet.png')
VW, VH = 500, 420   # vessel family fixed canvas
SW, SH = 560, 380   # surface family fixed canvas
cardify(P6, (60, 280, 455, 580),   'SP-vessel-1c', cw=VW, ch=VH)
cardify(P6, (500, 285, 835, 575),  'SP-vessel-2c', cw=VW, ch=VH)
cardify(P6, (850, 290, 1155, 570), 'SP-vessel-3c', cw=VW, ch=VH)
cardify(P6, (1175, 295, 1455, 565),'SP-vessel-4c', cw=VW, ch=VH)
cardify(P6, (55, 615, 505, 1010),  'SP-surface-1c', cw=SW, ch=SH)
cardify(P6, (535, 615, 995, 1010), 'SP-surface-2c', cw=SW, ch=SH)
cardify(P6, (1025, 615, 1495, 1010),'SP-surface-3c', cw=SW, ch=SH)
print('CARDIFY DONE')
