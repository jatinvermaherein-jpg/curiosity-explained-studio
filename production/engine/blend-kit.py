import os as _os
PRODUCTIONS = _os.environ.get('STUDIO_PRODUCTIONS', '/home/user/productions')
#!/usr/bin/env python3
"""§19 plate blend: torn-edge masks + paper-texture multiply 0.30 + Color 0.92
+ warm multiply 0.22 + soft ellipse vignette + alpha blur 2.2 (photo printed
INTO the book page). Also builds B-roll cards, copies props, pins elara."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops, ImageEnhance, ImageOps
import numpy as np, random, os, shutil

SRC = (PRODUCTIONS + '/wrinkly-fingers/plates')
DST = (PRODUCTIONS + '/wrinkly-fingers/artwork')
KIT = (PRODUCTIONS + '/reference/shared-kit/kit')
os.makedirs(DST, exist_ok=True)
paper = Image.open(f'{KIT}/PAPER-book.jpg').convert('RGB')

PLATES = {
    'BL-hook-finger': 'p1b-hook-macro-alt.png',
    'BL-canyon':      'p1a-hook-channels.png',
    'BL-myth':        'p2-myth-glass-doodle.png',
    'BL-open':        'p3-skin-cross-section-open.png',
    'BL-constrict':   'p4-skin-cross-section-constricted.png',
    'BL-clipboard':   'p5-clipboard-props.png',
    'BL-tread':       'p6-tread-fingerprint-lineart.png',
    'BL-marbles':     'p7-study-marbles.png',
    'BL-sand':        'p8-dry-sand.png',
    'BL-cta-glass':   'p9-cta-glass.png',
}

def torn(w, h, seed, rough=16):
    rnd = random.Random(seed)
    m = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(m)
    pts, step = [], 24
    for x in range(0, w, step):
        pts.append((x + rnd.randint(-rough, rough), rnd.randint(0, rough)))
    for y in range(0, h, step):
        pts.append((w - rnd.randint(0, rough), y + rnd.randint(-rough, rough)))
    for x in range(w, 0, -step):
        pts.append((x + rnd.randint(-rough, rough), h - rnd.randint(0, rough)))
    for y in range(h, 0, -step):
        pts.append((rnd.randint(0, rough), y + rnd.randint(-rough, rough)))
    d.polygon(pts, fill=255)
    return m.filter(ImageFilter.GaussianBlur(2.2))  # §19 alpha blur 2.2

def blend(im):
    w, h = im.size
    tex = paper.resize((w, h)).convert('L').point(lambda v: 128 + v // 2)
    tex_rgb = Image.merge('RGB', (tex, tex, tex))
    im = Image.blend(im, ImageChops.multiply(im, tex_rgb), 0.30)
    im = ImageEnhance.Color(im).enhance(0.92)
    warm = Image.new('RGB', (w, h), (255, 226, 178))
    im = Image.blend(im, ImageChops.multiply(im, warm), 0.22)
    arr = np.asarray(im, np.float32)
    vig = Image.new('L', (w, h), 0)
    ImageDraw.Draw(vig).ellipse((-w * 0.25, -h * 0.25, w * 1.25, h * 1.25), fill=255)
    vm = np.asarray(vig.filter(ImageFilter.GaussianBlur(min(w, h) * 0.12)), np.float32)[..., None] / 255.0
    arr *= (0.88 + 0.12 * vm)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

for i, (key, fn) in enumerate(PLATES.items()):
    pic = Image.open(f'{SRC}/{fn}').convert('RGB')
    pic = blend(pic)
    m = torn(*pic.size, seed=100 + i)
    pic = pic.convert('RGBA')
    pic.putalpha(m)
    pic.save(f'{DST}/{key}.png')
    print(key, pic.size)

# chhuara sprite (alpha-cut) = grounded drift element
sp = Image.open(f'{SRC}/p14-cut.png').convert('RGBA')
sp.save(f'{DST}/P-chhuara-1.png')
print('P-chhuara-1', sp.size)

# B-roll cards: center crop + cream border + torn mask
def card(src_key, out, seed, frac=0.58, border=16):
    pic = Image.open(f'{DST}/{src_key}.png').convert('RGB')
    w, h = pic.size
    side = int(min(w, h) * frac)
    x0, y0 = (w - side) // 2, (h - side) // 2
    c = ImageOps.expand(pic.crop((x0, y0, x0 + side, y0 + side)),
                        border=border, fill=(239, 226, 194))
    m = torn(*c.size, seed=seed, rough=9)
    c = c.convert('RGBA'); c.putalpha(m)
    c.save(f'{DST}/{out}.png')
    print(out, c.size)

card('BL-hook-finger', 'card-macro', 21)
card('BL-marbles', 'card-marbles', 22)
card('BL-tread', 'card-tread', 23)
card('BL-sand', 'card-sand', 24)

# topic-curated props from shared kit
for p in ['P-tape-1', 'P-clip-1', 'P-pin-1', 'P-stamp-1', 'P-seal-1', 'P-bell-1']:
    shutil.copy(f'{KIT}/{p}.png', f'{DST}/{p}.png')
print('props copied')

# elara spritesheet -> both mascot lookup paths
el = '/home/user/hinglish-channel-pack-v2/knowledge/reference-pipeline/fourth-video/shared/elara/spritesheet.webp'
for d in [(PRODUCTIONS + '/wrinkly-fingers/shared/elara'),
          '/home/user/hinglish-channel-pack-v2/tools/elara']:
    os.makedirs(d, exist_ok=True)
    shutil.copy(el, f'{d}/spritesheet.webp')
print('elara pinned')
