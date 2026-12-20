import os as _os
GDRIVE = _os.environ.get('STUDIO_GDRIVE', '/home/user/google_drive')
#!/usr/bin/env python3
"""Caption-plate metrics. The plate is found as the DARK BAR in the bottom 25%
(verified against extracted frames: all four reels use a dark caption plate).
Reported per reel, normalised to % of frame height."""
import subprocess, numpy as np, imageio_ffmpeg, json, re
FF=imageio_ffmpeg.get_ffmpeg_exe()
V={"circle":"Reel 01 - Circle ka area pi r squared kyun - FINAL.mp4",
   "microwave":"Reel 04 - Microwave story - V3 full REVIEW.mp4",
   "octopus":"Reel 06 - Octopus - FINAL.mp4",
   "monalisa":"Reel 05 - Mona Lisa theft - FINAL V3.mp4"}
W=320
def load(p,fps=4):
    pr=subprocess.run([FF,"-i",p,"-hide_banner"],capture_output=True,text=True).stderr
    m=re.search(r"(\d{2,5})x(\d{2,5})",pr); fw,fh=int(m.group(1)),int(m.group(2))
    H=max(64,int(round(W*fh/fw/2))*2)
    raw=subprocess.run([FF,"-v","error","-i",p,"-vf",f"fps={fps},scale={W}:{H}:flags=lanczos,format=gray",
                        "-f","rawvideo","-"],capture_output=True).stdout
    n=len(raw)//(W*H)
    return np.frombuffer(raw[:n*W*H],dtype=np.uint8).reshape(n,H,W).astype(np.float32),fps,(fw,fh)

out={}
for k,f in V.items():
    g,fps,(fw,fh)=load((GDRIVE + '/')+f); n,H,Wd=g.shape
    lo=int(H*0.75)
    # per-frame: rows in bottom 25% darker than 110 = caption plate
    rowsets=[]
    for i in range(n):
        rm=g[i,lo:].mean(axis=1)
        idx=np.where(rm<110)[0]
        rowsets.append(idx)
    widths=[len(r) for r in rowsets]
    has=sum(1 for w_ in widths if w_>2)
    # modal plate span
    allr=np.concatenate([r for r in rowsets if len(r)>2]) if has else np.array([0])
    top=int(np.percentile(allr,10)); bot=int(np.percentile(allr,90))
    y0,y1=lo+top,lo+bot+1
    b=g[:,y0:y1,:]
    # glyph contrast & presence
    p5=np.percentile(b,5,axis=(1,2)); p98=np.percentile(b,98,axis=(1,2))
    con=p98-p5
    present=con>90
    # motion inside the plate, and its type
    d=np.abs(np.diff(b,axis=0)); bd=d.mean(axis=(1,2))
    chg=bd>0.25
    frac=(d>10).mean(axis=(1,2))
    pop=((frac>0.003)&(frac<0.06))
    slide=(frac>=0.06)
    out[k]=dict(frame=f"{fw}x{fh}",dur=round(n/fps,1),
      plate_rows_pct=[round(y0/H*100,1),round(y1/H*100,1)],
      plate_h_pct=round((y1-y0)/H*100,1),
      plate_present_pct=round(has/n*100,1),
      glyph_contrast=round(float(np.median(con[present])),1) if present.any() else 0,
      plate_motion_mean=round(float(bd.mean()),2),
      caption_change_pct=round(float(chg.mean()*100),1),
      cue_per_min=round(float(chg.sum())/(n/fps)*60,1),
      glyph_pop_pct=round(float(pop.mean()*100),1),
      plate_slide_pct=round(float(slide.mean()*100),1))
    print(f"── {k} ({fw}x{fh}, {n/fps:.1f}s) plate = {out[k]['plate_h_pct']}% of height at y {out[k]['plate_rows_pct'][0]}-{out[k]['plate_rows_pct'][1]}%")
    for kk,vv in out[k].items(): print(f"     {kk:20s} {vv}")
    del g
json.dump(out,open("caption_metrics.json","w"),indent=2)
