#!/usr/bin/env python3
"""Does the documented white-key survive this asset? Run before accepting art."""
import sys, numpy as np
from PIL import Image

def analyse(path, thr=230, gain=12, tolerance=235):
    im = Image.open(path).convert("RGB"); a = np.asarray(im).astype(np.float32)
    corner = np.concatenate([a[:15,:15].reshape(-1,3), a[:15,-15:].reshape(-1,3),
                             a[-15:,:15].reshape(-1,3), a[-15:,-15:].reshape(-1,3)]).mean(axis=0)
    alpha = np.clip((thr - a.min(axis=2)) * gain, 0, 255)
    subject = a.min(axis=2) < tolerance
    lost = subject & (alpha == 0)
    ghost = subject & (alpha < 128)
    # pale detail at risk: subject pixels within 20 levels of the plate
    pale = subject & (a.min(axis=2) > 210)
    interior = interior_holes(a)
    return dict(name=path.split("/")[-1], size=im.size, corner=corner,
        keyed_out=(alpha==0).mean()*100, opaque=(alpha==255).mean()*100,
        subject=subject.mean()*100,
        lost_pct=(lost.sum()/max(subject.sum(),1))*100,
        ghost_pct=(ghost.sum()/max(subject.sum(),1))*100,
        pale_at_risk=(pale.sum()/max(subject.sum(),1))*100,
        interior_holes_pct=(interior.sum()/max(a.shape[0]*a.shape[1],1))*100)

def interior_holes(a, white=235):
    """White NOT connected to the border = inside the subject = would become a hole."""
    from collections import deque
    cand = a.min(axis=2) > white; H,W = cand.shape
    ext = np.zeros_like(cand, bool); dq = deque()
    for x in range(W):
        for y in (0,H-1):
            if cand[y,x] and not ext[y,x]: ext[y,x]=True; dq.append((y,x))
    for y in range(H):
        for x in (0,W-1):
            if cand[y,x] and not ext[y,x]: ext[y,x]=True; dq.append((y,x))
    while dq:
        y,x = dq.popleft()
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny,nx = y+dy,x+dx
            if 0<=ny<H and 0<=nx<W and cand[ny,nx] and not ext[ny,nx]:
                ext[ny,nx]=True; dq.append((ny,nx))
    return cand & ~ext

if __name__ == "__main__":
    for p in sys.argv[1:]:
        r = analyse(p)
        v = ("PASS" if r["lost_pct"] < 2 and r["ghost_pct"] < 3 and r["interior_holes_pct"] < 0.5
             else "WARN" if r["lost_pct"] < 8 and r["interior_holes_pct"] < 3 else "FAIL")
        print(f"\n{r['name']}  {r['size'][0]}x{r['size'][1]}")
        print(f"  corner RGB       {r['corner'].round(1)}   {'clean white' if r['corner'].min()>250 else 'NOT pure white'}")
        print(f"  subject          {r['subject']:5.1f}% of frame")
        print(f"  pale pixels      {r['pale_at_risk']:5.1f}% of subject  (nearest to the key)")
        print(f"  LOST (alpha=0)   {r['lost_pct']:5.2f}% of subject")
        print(f"  GHOSTED          {r['ghost_pct']:5.2f}% of subject")
        print(f"  INTERIOR HOLES   {r['interior_holes_pct']:5.2f}% of frame  <-- paper bleeds through subject")
        print(f"  -> {v}")
