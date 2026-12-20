import os as _os
PRODUCTIONS = _os.environ.get('STUDIO_PRODUCTIONS', '/home/user/productions')
#!/usr/bin/env python3
"""v4 sprite bake (visual-agreement item 5): cut sprites from sheets -> white-key
alpha -> CONTACT SHADOW (blur 6-14px, offset 8px lower-right, ~30%) + baked DoF
blur by layer role. Also renders the 3 count-up formula cards (STIX lockup)."""
from PIL import Image, ImageFilter, ImageDraw, ImageFont
import numpy as np, os

A = (PRODUCTIONS + '/wrinkly-fingers/artwork')
F = '/home/user/hinglish-channel-pack-v2/tools/fonts'

def key_white(im):
    im = im.convert('RGBA')
    arr = np.asarray(im, np.float32)
    mn = arr[..., :3].min(axis=2)
    a = np.clip((248.0 - mn) / 43.0, 0, 1) * 255
    out = arr.copy()
    out[..., 3] = a
    return Image.fromarray(out.astype(np.uint8))

def cut(sheet, box, name, blur=0, shadow=0.30, pad=6):
    x0, y0, x1, y1 = box
    sp = key_white(sheet.crop((max(0, x0 - pad), max(0, y0 - pad), x1 + pad, y1 + pad)))
    bb = sp.getbbox()
    if bb: sp = sp.crop(bb)
    if blur > 0:
        sp = sp.filter(ImageFilter.GaussianBlur(blur))
    if shadow:
        m = sp.getchannel('A').filter(ImageFilter.GaussianBlur(max(6.0, sp.width * 0.014)))
        sh = Image.new('RGBA', sp.size, (30, 24, 18, 0))
        sh.putalpha(m.point(lambda v: int(v * shadow)))
        canvas = Image.new('RGBA', (sp.width + 18, sp.height + 18), (0, 0, 0, 0))
        canvas.paste(sh, (11, 11), sh)          # offset lower-right (agreement item 5)
        canvas.paste(sp, (0, 0), sp)
        sp = canvas
    sp.save(f'{A}/{name}.png')
    print(name, sp.size)

P6 = Image.open(f'{A}/P6b-nerve-vessel-sheet.png')
P5 = Image.open(f'{A}/P5-osmosis-sheet.png')
P13 = Image.open(f'{A}/P13-droplet-pack.png')

# --- P6b: nerve row + vessel narrowing stages + surface-dip stages ---
cut(P6, (40, 30, 1500, 250),   'SP-nerve')
cut(P6, (420, 95, 530, 200),   'SP-pulse')
cut(P6, (60, 280, 455, 580),   'SP-vessel-1')
cut(P6, (500, 285, 835, 575),  'SP-vessel-2')
cut(P6, (850, 290, 1155, 570), 'SP-vessel-3')
cut(P6, (1175, 295, 1455, 565),'SP-vessel-4')
cut(P6, (55, 615, 505, 1010),  'SP-surface-1')
cut(P6, (535, 615, 995, 1010), 'SP-surface-2')
cut(P6, (1025, 615, 1495, 1010),'SP-surface-3')

# --- P5: osmosis arrows + cells + balloon-hand + drops ---
cut(P5, (110, 45, 500, 215),   'SP-arrow-1')
cut(P5, (105, 255, 500, 430),  'SP-arrow-2')
cut(P5, (110, 465, 500, 640),  'SP-arrow-3')
cut(P5, (115, 675, 480, 855),  'SP-arrow-4')
cut(P5, (585, 25, 1235, 525),  'SP-cells')
cut(P5, (495, 535, 1005, 975), 'SP-balloon-hand')
cut(P5, (1095, 635, 1255, 895),'SP-drop-blue', blur=5)   # FG DoF layer

# --- P13: droplet pack (falling pair = FG blur) + ripples + crown ---
cut(P13, (110, 160, 250, 300),  'SP-drop-round')
cut(P13, (355, 165, 495, 365),  'SP-drop-tear', blur=5)   # FG 1.6 layer
cut(P13, (585, 110, 715, 415),  'SP-drop-fall1')
cut(P13, (815, 70, 945, 415),   'SP-drop-fall2')
cut(P13, (975, 165, 1240, 470), 'SP-splash-col')
cut(P13, (1245, 275, 1480, 470),'SP-drop-ripple')
cut(P13, (35, 535, 525, 935),   'SP-ripple-1')
cut(P13, (525, 535, 1015, 935), 'SP-ripple-2')
cut(P13, (1015, 535, 1495, 935),'SP-crown')

# --- fish sheet (3 poses left->right) ---
if os.path.exists(f'{A}/P-fish-sheet.png'):
    PF = Image.open(f'{A}/P-fish-sheet.png')
    w, h = PF.size
    cut(PF, (int(w*0.03), int(h*0.15), int(w*0.32), int(h*0.85)), 'SP-fish-1')
    cut(PF, (int(w*0.35), int(h*0.15), int(w*0.65), int(h*0.85)), 'SP-fish-2')
    cut(PF, (int(w*0.68), int(h*0.15), int(w*0.98), int(h*0.85)), 'SP-fish-3')

# --- chhuara + B-roll cards get contact shadows too ---
def add_shadow(src, dst):
    sp = Image.open(f'{A}/{src}.png').convert('RGBA')
    if sp.width > 300:
        sp = sp.resize((300, int(sp.height * 300 / sp.width)), Image.LANCZOS)
    m = sp.getchannel('A').filter(ImageFilter.GaussianBlur(8))
    sh = Image.new('RGBA', sp.size, (30, 24, 18, 0))
    sh.putalpha(m.point(lambda v: int(v * 0.30)))
    canvas = Image.new('RGBA', (sp.width + 18, sp.height + 18), (0, 0, 0, 0))
    canvas.paste(sh, (11, 11), sh)
    canvas.paste(sp, (0, 0), sp)
    canvas.save(f'{A}/{dst}.png')
    print(dst, canvas.size)

for n in ['P-chhuara-1', 'card-macro', 'card-marbles', 'card-tread', 'card-sand']:
    add_shadow(n, n + '-sh')

# --- count-up formula cards (STIX lockup mimic of engine formula) ---
def formula_card(pct, out):
    W, H = 1150, 330
    im = Image.new('RGBA', (W + 18, H + 18), (0, 0, 0, 0))
    d0 = ImageDraw.Draw(im)
    # paper card backing (subtle, part of scrapbook)
    d0.rounded_rectangle((14, 8, W + 4, H + 2), radius=10, fill=(239, 226, 194, 216),
                         outline=(112, 74, 50, 120), width=2)
    f1 = ImageFont.truetype(f'{F}/STIXTwoMath-Regular.ttf', 112)
    f2 = ImageFont.truetype(f'{F}/STIXTwoMath-Regular.ttf', 128)
    d0.text((40, 30), f"{pct}% =", font=f1, fill=(41, 40, 31, 255))
    d0.text((40, 160), "gili cheezein tez", font=f2, fill=(157, 51, 39, 255))
    # soft drop under the card
    sh = im.getchannel('A').filter(ImageFilter.GaussianBlur(9))
    canvas = Image.new('RGBA', (im.width + 10, im.height + 10), (0, 0, 0, 0))
    shl = Image.new('RGBA', im.size, (30, 24, 18, 0))
    shl.putalpha(sh.point(lambda v: int(v * 0.25)))
    canvas.paste(shl, (8, 8), shl)
    canvas.paste(im, (0, 0), im)
    canvas.save(f'{A}/{out}.png')
    print(out, canvas.size)

formula_card('0',  'SP-formula-0')
formula_card('6',  'SP-formula-6')
formula_card('12', 'SP-formula-12')
print('BAKE DONE')
