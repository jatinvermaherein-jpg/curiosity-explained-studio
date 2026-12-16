#!/usr/bin/env python3
"""D4 contact sheet — beats f030/120/200/300/420 (spec §5 item 8)."""
import os
from PIL import Image, ImageDraw

F = os.environ.get('D4_FRAMES', '/tmp/d4frames')
beats = ['f030', 'f120', 'f200', 'f300', 'f420']
labels = ['f030 establish', 'f120 descend+truck', 'f200 bridge occlusion', 'f300 downriver/foreground', 'f420 sea-mouth reveal']
cols, tw = 2, 560
ims = [Image.open(f"{F}/{b}.png").convert('RGB').resize((tw, int(tw * 1920 / 1080)), Image.LANCZOS) for b in beats]
th = ims[0].size[1]
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * (tw + 16) + 16, rows * (th + 56) + 16), '#EDE3CC')
d = ImageDraw.Draw(sheet)
for i, (im, lab) in enumerate(zip(ims, labels)):
    x = 16 + (i % cols) * (tw + 16); y = 16 + (i // cols) * (th + 56)
    sheet.paste(im, (x, y))
    d.rectangle([x, y + th, x + tw, y + th + 40], fill='#302B26')
    d.text((x + 12, y + th + 10), lab, fill='#F5EAD4')
out = '/home/user/d4_contact_sheet.jpg'
sheet.save(out, quality=90)
print(out, sheet.size)
