#!/usr/bin/env python3
"""
ART BRIEF EXTRACTOR — reads a renderer and emits the artwork contract.

For every scene it recovers: which asset, the crop box (720x1280 space),
the zoom range and pan. From that it derives what each PNG must survive:
how tight the tightest crop is, how wide the widest, and whether a pull-back
requires the subject to read at both.

Usage:  python3 art_brief.py <renderer.py> [--md]
"""
import re, sys, argparse
from collections import defaultdict

def parse(src):
    """Return list of scenes: dict(idx, asset, box, zoom, pan, title, badge, note)."""
    scenes = []
    # split on "elif i==N:" / "if i==N:"
    for m in re.finditer(r"(?:el)?if i==(\d+):", src):
        idx = int(m.group(1))
        start = m.end()
        nxt = re.search(r"(?:el)?if i==\d+:|^def ", src[start:], re.M)
        block = src[start: start + (nxt.start() if nxt else len(src))]
        arts = re.findall(r"art\(\s*\w+\s*,\s*'([^']+)'\s*,\s*\(([^)]*)\)\s*(?:,\s*([^)]*))?\)", block)
        titles = re.findall(r"title\(\s*\w+\s*,\s*'([^']+)'(?:\s*,\s*'([^']+)')?", block)
        badges = re.findall(r"badge\(\s*\w+\s*,\s*'([^']+)'", block)
        notes  = re.findall(r"note\(\s*\w+\s*,\s*'([^']+)'", block)
        for a in arts:
            box = [int(x.strip()) for x in a[1].split(",") if x.strip().isdigit()]
            zoom = a[2].strip() if len(a) > 2 and a[2] else "1.0"
            scenes.append(dict(idx=idx, asset=a[0], box=box, zoom=zoom,
                               title=" / ".join(t for t in (titles[0] if titles else ("",""))) if titles else "",
                               badge=badges[0] if badges else "",
                               note=notes[0] if notes else ""))
    return scenes

NUM = r"\d*\.?\d+"

def zoom_range(expr):
    """Handles '1.2', '1.15+.22*q' (push-in), '1.52-.38*q' (pull-back)."""
    expr = (expr or "1.0").replace(" ", "")
    m = re.match(rf"({NUM})(?:([+-])({NUM})\*q)?", expr)
    if not m:
        base = float(re.search(NUM, expr).group()); return base, base
    base = float(m.group(1))
    if not m.group(3):
        return base, base
    delta = float(m.group(3)) * (-1 if m.group(2) == "-" else 1)
    return min(base, base + delta), max(base, base + delta)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("renderer"); ap.add_argument("--md", action="store_true")
    a = ap.parse_args()
    src = open(a.renderer, encoding="utf-8").read()
    scenes = parse(src)
    if not scenes:
        print("No scenes parsed — is this the right renderer?"); return 1

    by = defaultdict(list)
    for s in scenes: by[s["asset"]].append(s)

    print(f"\n{len(scenes)} scenes · {len(by)} unique assets\n")
    if a.md:
        print("| Asset | Uses | Crop boxes (720×1280) | Zoom | Width used | Requirement |")
        print("|---|---|---|---|---|---|")
    for asset, ss in sorted(by.items()):
        widths = [ (s["box"][2]-s["box"][0]) if len(s["box"])==4 else 0 for s in ss ]
        zr = [zoom_range(s["zoom"]) for s in ss]
        zmin = min(z[0] for z in zr); zmax = max(z[1] for z in zr)
        boxes = "; ".join(f"{s['box']}" for s in ss)
        need = []
        if len(ss) > 1: need.append(f"must crop cleanly {len(ss)} ways")
        if zmax - zmin > 0.25: need.append(f"reads at {zmin:.2f}–{zmax:.2f}× zoom")
        if max(widths) - min(widths) > 200: need.append(f"subject centred for {min(widths)}–{max(widths)} px windows")
        req = "; ".join(need) or "single use"
        if a.md:
            print(f"| `{asset}` | {len(ss)} | {boxes} | {zmin:.2f}–{zmax:.2f} | {min(widths)}–{max(widths)} px | {req} |")
    return 0

if __name__ == "__main__":
    sys.exit(main())
