import os as _os
GDRIVE = _os.environ.get('STUDIO_GDRIVE', '/home/user/google_drive')
#!/usr/bin/env python3
"""Scale-invariant motion continuity.
Fixes the flaw in the old metric: mean-abs-diff compared against a FIXED threshold
(0.25) changes its answer with sampling resolution (Circle measured 5.1s..25.5s
from identical pixels). Here the threshold is a fraction of each reel's OWN
motion level, so the number is stable across resolution and frame rate."""
import subprocess, numpy as np, imageio_ffmpeg, json, sys
FF=imageio_ffmpeg.get_ffmpeg_exe()
V={"circle":"Reel 01 - Circle ka area pi r squared kyun - FINAL.mp4",
   "microwave":"Reel 04 - Microwave story - V3 full REVIEW.mp4",
   "octopus":"Reel 06 - Octopus - FINAL.mp4",
   "monalisa":"Reel 05 - Mona Lisa theft - FINAL V3.mp4"}
REL=0.15   # "moving" = at least 15% of the reel's own typical active motion

def analyse(p,fps=8,w=160,rel=REL):
    h=int(round(w*9/16/2))*2
    raw=subprocess.run([FF,"-v","error","-i",p,"-vf",f"fps={fps},scale={w}:{h}:flags=area,format=gray",
                        "-f","rawvideo","-"],capture_output=True).stdout
    n=len(raw)//(w*h)
    g=np.frombuffer(raw[:n*w*h],dtype=np.uint8).reshape(n,h,w).astype(np.float32)
    d=np.abs(np.diff(g,axis=0)).mean(axis=(1,2))
    ref=float(np.percentile(d,90))            # this reel's own active-motion level
    thr=ref*rel
    m=d>thr
    runs=[];cur=0
    for x in m:
        if x: cur+=1
        else:
            if cur: runs.append(cur/fps); cur=0
    if cur: runs.append(cur/fps)
    return dict(dur=round(n/fps,1), ref=round(ref,2), thr=round(thr,3),
                moving_pct=round(float(m.mean()*100),1),
                longest_run=round(max(runs) if runs else 0.0,2),
                runs_ge_2s=sum(1 for r in runs if r>=2.0),
                stalls_ge_1s=sum(1 for r in runs if r<0.01) or None,
                motion_median=round(float(np.median(d)),3))

if __name__=="__main__":
    out={}
    for k,f in V.items():
        r=analyse((GDRIVE + '/')+f)
        out[k]=r
        print(f"{k:10s} longest={r['longest_run']:6.2f}s  moving={r['moving_pct']:5.1f}%  "
              f"ref={r['ref']:5.2f} thr={r['thr']:5.3f}  dur={r['dur']}s")
    json.dump(out,open("motion_norm.json","w"),indent=2)
