#!/usr/bin/env python3
"""draw-prims.py — paper-cut primitive sprites for the AeroplaneKit drop-in slots.
Draws the small vector dressing (arrows, chips, tags, frames, needles...) in the
Reel-08 palette on transparent RGBA. Run from kit root: python3 tools/draw-prims.py
"""
import os, math, random
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "drop-ins")
os.makedirs(OUT, exist_ok=True)
PAPER = (245, 234, 212, 255)
INK = (48, 43, 38, 255)
RED = (173, 64, 50, 255)
SAGE = (86, 108, 91, 255)
TAN = (196, 176, 140, 255)
GOLD = (198, 150, 74, 255)
OUTLINE = 4

def canvas(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def paper_poly(d, pts, fill=PAPER, edge=INK, w=OUTLINE):
    d.polygon(pts, fill=fill, outline=edge)
    for i in range(len(pts)):
        d.line([pts[i], pts[(i + 1) % len(pts)]], fill=edge, width=w)

def paper_rect(d, box, fill=PAPER, edge=INK, r=18, w=OUTLINE):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=edge, width=w)

def paper_circle(d, cx, cy, r, fill=PAPER, edge=INK, w=OUTLINE):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=edge, width=w)

def arrow(d, x0, y0, x1, y1, w=OUTLINE, color=INK, head=26, curve=0):
    if curve:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - curve
        pts = []
        for t in [i / 12 for i in range(13)]:
            bx = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t ** 2 * x1
            by = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t ** 2 * y1
            pts.append((bx, by))
        d.line(pts, fill=color, width=w, joint="curve")
        ex, ey = pts[-1]; px, py = pts[-3]
    else:
        d.line([x0, y0, x1, y1], fill=color, width=w)
        ex, ey = x1, y1; px, py = x0, y0
    ang = math.atan2(ey - py, ex - px)
    for s in (2.6, -2.6):
        hx = ex - head * math.cos(ang + s / 6)
        hy = ey - head * math.sin(ang + s / 6)
        d.line([ex, ey, hx, hy], fill=color, width=w)

def save(im, name):
    bb = im.getbbox()
    if bb: im = im.crop(bb)
    im.save(os.path.join(OUT, name + ".png"))
    print(name, im.size)

def shard(name, seed, fill=PAPER):
    random.seed(seed)
    im, d = canvas(256, 256)
    cx, cy, r = 128, 128, 88
    pts = []
    for i in range(7):
        a = i / 7 * 2 * math.pi
        rr = r * (0.62 + 0.38 * random.random())
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    paper_poly(d, pts, fill=fill)
    save(im, name)

def cloud(name, seed):
    im, d = canvas(512, 288)
    random.seed(seed)
    bumps = [(120, 180, 88), (220, 140, 108), (330, 155, 98), (420, 195, 74)]
    d.ellipse([64, 168, 452, 262], fill=PAPER, outline=INK, width=OUTLINE)
    for cx, cy, r in bumps:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAPER, outline=INK, width=OUTLINE)
    d.rectangle([72, 176, 444, 240], fill=PAPER)
    d.line([72, 240, 444, 240], fill=INK, width=OUTLINE)
    for cx, cy, r in bumps:
        d.arc([cx - r, cy - r, cx + r, cy + r], 180, 360, fill=INK, width=OUTLINE)
    save(im, name)

def shardset():
    shard("debris-chip-1", 11, PAPER)
    shard("debris-chip-2", 23, TAN)
    shard("spark-chip-1", 31, GOLD)
    for i in range(1, 5):
        shard(f"balloon-frag-{i}", 40 + i, RED if i % 2 else PAPER)

def arrowset():
    for i in range(1, 5):
        im, d = canvas(512, 256)
        arrow(d, 48, 128, 464, 128, color=INK if i % 2 else RED, curve=60 if i % 2 else -60)
        save(im, f"stress-arrow-{i}")
    for i in range(1, 7):
        im, d = canvas(448, 192)
        arrow(d, 32, 96, 416, 96, color=INK if i % 3 else RED, curve=0 if i % 2 else 40)
        save(im, f"flow-arrow-{i}")
    for nm, dy in (("breath-arrow-up", -1), ("breath-arrow-down", 1)):
        im, d = canvas(256, 384)
        arrow(d, 128, 340 - 260 * (dy < 0), 128, 44 + 260 * (dy > 0), color=SAGE, curve=70 * dy)
        save(im, nm)

def smallset():
    im, d = canvas(256, 256)  # gauge needle
    paper_poly(d, [(128, 24), (150, 150), (128, 196), (106, 150)], fill=RED)
    paper_circle(d, 128, 196, 22, fill=INK, edge=INK)
    save(im, "gauge-needle")
    im, d = canvas(220, 220)  # quill nib
    paper_poly(d, [(110, 16), (172, 118), (110, 200), (48, 118)], fill=PAPER)
    d.line([110, 44, 110, 176], fill=INK, width=OUTLINE)
    paper_circle(d, 110, 128, 12, fill=INK, edge=INK)
    save(im, "quill-nib")
    im, d = canvas(320, 320)  # compass
    paper_circle(d, 160, 160, 130, fill=PAPER)
    paper_circle(d, 160, 160, 108, fill=TAN, edge=INK)
    paper_poly(d, [(160, 72), (186, 160), (160, 248), (134, 160)], fill=RED)
    paper_poly(d, [(72, 160), (160, 134), (248, 160), (160, 186)], fill=INK)
    save(im, "compass")
    im, d = canvas(256, 256)  # bell
    paper_poly(d, [(128, 28), (196, 108), (206, 190), (50, 190), (60, 108)], fill=GOLD)
    d.rectangle([44, 186, 212, 212], fill=INK)
    paper_circle(d, 128, 232, 18, fill=RED, edge=INK)
    save(im, "bell")
    im, d = canvas(768, 128)  # crack line
    random.seed(7)
    pts = [(24, 64)]
    x = 24
    while x < 740:
        x += 60 + random.random() * 40
        pts.append((x, 64 + random.choice([-26, 22, -12, 14])))
    d.line(pts, fill=INK, width=10, joint="curve")
    save(im, "crack-line")
    im, d = canvas(768, 256)  # red thread
    d.arc([24, 24, 744, 232], 200, 340, fill=RED, width=12)
    save(im, "red-thread")

def frameset():
    for i in range(1, 5):
        im, d = canvas(224, 224)
        paper_rect(d, [12, 12, 212, 212], fill=TAN if i % 2 else PAPER, r=10)
        paper_rect(d, [36, 36, 188, 188], fill=PAPER, r=6)
        save(im, f"corner-sq-{i}")
    im, d = canvas(512, 512)  # round frame
    paper_circle(d, 256, 256, 224, fill=TAN)
    paper_circle(d, 256, 256, 176, fill=(0, 0, 0, 0), edge=INK)
    save(im, "round-frame")
    im, d = canvas(512, 512)  # round window (small)
    paper_circle(d, 256, 256, 210, fill=TAN)
    paper_circle(d, 256, 256, 150, fill=(126, 172, 188, 255), edge=RED)
    paper_circle(d, 210, 240, 30, fill=PAPER, edge=INK, w=3)
    save(im, "round-window")
    im, d = canvas(640, 420)  # oval window
    d.ellipse([24, 24, 616, 396], fill=TAN, outline=INK, width=OUTLINE)
    d.ellipse([72, 64, 568, 356], fill=(126, 172, 188, 255), outline=RED, width=OUTLINE)
    d.arc([120, 300, 520, 520], 200, 340, fill=GOLD, width=18)
    save(im, "oval-window")
    im, d = canvas(768, 400)  # sunset sweep
    for i, c in enumerate([GOLD, RED, (210, 120, 80, 255)]):
        d.arc([96 - i * 48, 64 + i * 40, 672 + i * 48, 560 + i * 60], 200, 340, fill=c, width=30)
    paper_circle(d, 384, 250, 56, fill=GOLD)
    save(im, "sunset-sweep")

def tagset():
    def tag(name, w=640, h=220):
        im, d = canvas(w, h)
        paper_poly(d, [(40, 20), (w - 20, 20), (w - 20, h - 20), (40, h - 20), (16, h // 2)], fill=PAPER)
        paper_circle(d, 64, h // 2, 16, fill=(0, 0, 0, 0), edge=INK, w=3)
        save(im, name)
    tag("tag-chota-area")
    tag("tag-window-ya-aisle")
    tag("sub-anim-overlay", 720, 120)
    im, d = canvas(768, 480)  # formula lockup card (blank frame — text is a staged layer)
    paper_rect(d, [16, 16, 752, 464], fill=PAPER, r=26)
    d.rounded_rectangle([48, 48, 720, 432], radius=16, outline=RED, width=6)
    d.line([110, 380, 658, 380], fill=INK, width=8)
    paper_circle(d, 384, 130, 52, fill=RED, edge=INK)
    save(im, "formula-lockup")
    im, d = canvas(768, 480)  # tail variant
    paper_rect(d, [16, 16, 752, 464], fill=PAPER, r=26)
    d.rounded_rectangle([48, 48, 720, 432], radius=16, outline=SAGE, width=6)
    paper_circle(d, 640, 356, 52, fill=RED, edge=INK)
    save(im, "formula-lockup-tail")
    im, d = canvas(384, 384)  # corner highlight ink swoosh
    d.arc([24, 24, 360, 360], 180, 300, fill=INK, width=16)
    arrow(d, 300, 84, 350, 40, color=INK, head=22)
    save(im, "corner-highlight-ink")

if __name__ == "__main__":
    shardset(); arrowset(); smallset(); frameset(); tagset()
    print("prims done ->", OUT)
