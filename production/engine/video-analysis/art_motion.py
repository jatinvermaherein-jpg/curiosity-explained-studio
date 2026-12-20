import os as _os
GDRIVE = _os.environ.get('STUDIO_GDRIVE', '/home/user/google_drive')
#!/usr/bin/env python3
"""Art-zone-only motion continuity. Captions excluded, so caption motion cannot
flatter the score. This is the honest 'is it video?' test."""
import subprocess, numpy as np, imageio_ffmpeg, json
FF=imageio_ffmpeg.get_ffmpeg_exe()
V={"circle":(GDRIVE + '/Reel 01 - Circle ka area pi r squared kyun - FINAL.mp4'),
   "microwave":(GDRIVE + '/Reel 04 - Microwave story - V3 full REVIEW.mp4'),
   "monalisa":(GDRIVE + '/Reel 05 - Mona Lisa theft - FINAL V3.mp4'),
   "octopus":(GDRIVE + '/Reel 06 - Octopus - FINAL.mp4')}
CAP=0.78  # top 78% = art, bottom 22% = caption band
res={}
for k,p in V.items():
    raw=subprocess.run([FF,"-v","error","-i",p,"-vf","fps=8,scale=96:170:flags=area,format=gray",
                        "-f","rawvideo","-"],capture_output=True).stdout
    w,h=96,170; n=len(raw)//(w*h)
    g=np.frombuffer(raw[:n*w*h],dtype=np.uint8).reshape(n,h,w).astype(np.float32)
    cut=int(CAP*h)
    art=np.abs(np.diff(g[:,:cut,:],axis=0)).mean(axis=(1,2))
    fps=8
    moving=art>0.25
    runs=[];cur=0
    for m in moving:
        if m: cur+=1
        else:
            if cur: runs.append(cur/fps); cur=0
    if cur: runs.append(cur/fps)
    res[k]=dict(
      art_moving_pct=round(float(moving.mean()*100),1),
      art_longest_run=round(max(runs) if runs else 0,2),
      art_runs_over_2s=sum(1 for r in runs if r>=2),
      art_inert_total_s=round(float((~moving).sum())/fps,1),
      art_inert_pct=round(float((~moving).mean()*100),1),
    )
    print(f"{k:10s} art-moving {res[k]['art_moving_pct']:5.1f}%  longest ART run {res[k]['art_longest_run']:6.2f}s  "
          f"runs>=2s {res[k]['art_runs_over_2s']:2d}  art inert {res[k]['art_inert_total_s']:6.1f}s ({res[k]['art_inert_pct']:.0f}%)")
json.dump(res,open("art_motion.json","w"),indent=2)
