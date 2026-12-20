import os as _os
GDRIVE = _os.environ.get('STUDIO_GDRIVE', '/home/user/google_drive')
#!/usr/bin/env python3
"""Why does one read as 'video' and another as 'slides'?
Region-aware motion + true-freeze detection + motion continuity."""
import subprocess, numpy as np, imageio_ffmpeg, json
FF=imageio_ffmpeg.get_ffmpeg_exe()
V={"circle":(GDRIVE + '/Reel 01 - Circle ka area pi r squared kyun - FINAL.mp4'),
   "microwave":(GDRIVE + '/Reel 04 - Microwave story - V3 full REVIEW.mp4'),
   "monalisa":(GDRIVE + '/Reel 05 - Mona Lisa theft - FINAL V3.mp4'),
   "octopus":(GDRIVE + '/Reel 06 - Octopus - FINAL.mp4')}

def frames(p,fps=8,w=96,h=170):
    raw=subprocess.run([FF,"-v","error","-i",p,"-vf",f"fps={fps},scale={w}:{h}:flags=area,format=gray",
                        "-f","rawvideo","-"],capture_output=True).stdout
    n=len(raw)//(w*h)
    return np.frombuffer(raw[:n*w*h],dtype=np.uint8).reshape(n,h,w).astype(np.float32),fps

res={}
for k,p in V.items():
    g,fps=frames(p,8)
    if len(g)<3: continue
    # ART ZONE = top 78% of frame; CAPTION ZONE = bottom 22%
    cut=int(0.78*g.shape[1])
    art=np.abs(np.diff(g[:,:cut,:],axis=0)).mean(axis=(1,2))
    cap=np.abs(np.diff(g[:,cut:,:],axis=0)).mean(axis=(1,2))
    whole=np.abs(np.diff(g,axis=0)).mean(axis=(1,2))
    # TRUE FREEZE: frames that are bit-identical or near-identical
    frozen = whole < 0.02
    # caption alive while art frozen?
    dead_slides = (art<0.05) & (cap<0.05)
    # motion continuity: fraction of consecutive frame-pairs with some motion
    moving = whole>0.25
    # burstiness: std/mean of motion (high = bursty dissolves, low = continuous)
    burst = float(whole.std()/ (whole.mean()+1e-6))
    # count continuous motion runs
    runs=[];cur=0
    for m in moving:
        if m: cur+=1
        else:
            if cur: runs.append(cur/fps); cur=0
    if cur: runs.append(cur/fps)
    res[k]=dict(
      fps_sample=fps,
      art_motion_mean=round(float(art.mean()),3),
      cap_motion_mean=round(float(cap.mean()),3),
      whole_motion_mean=round(float(whole.mean()),3),
      frozen_frames=int(frozen.sum()),
      frozen_pct=round(float(frozen.mean()*100),1),
      dead_slides=int(dead_slides.sum()),
      dead_slides_pct=round(float(dead_slides.mean()*100),1),
      dead_slides_seconds=round(float(dead_slides.sum())/fps,1),
      moving_pct=round(float(moving.mean()*100),1),
      burstiness=round(burst,2),
      longest_continuous_motion=round(max(runs) if runs else 0,2),
      caption_dead_while_art_live=round(float(((cap<0.05)&(art>=0.05)).mean()*100),1),
      art_dead_while_caption_live=round(float(((art<0.05)&(cap>=0.05)).mean()*100),1),
    )
    print(f"── {k}")
    for kk,vv in res[k].items(): print(f"     {kk:32s} {vv}")
json.dump(res,open("deep_motion.json","w"),indent=2)
