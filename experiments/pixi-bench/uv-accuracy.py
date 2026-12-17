"""uv-accuracy.py — texture-coordinate accuracy vs exact ray/plane geometry at the flat start frame (frame 0 of the task).
Calibration texture: R=u, G=v (0..255), B=255 on the plate texture. Truth: intersect the camera ray of each pixel with the sheet plane."""
import numpy as np,json,sys
from PIL import Image
BW,BH,BZ0,YB=0.85,1.15,-0.075,0.032
pos=np.array([0.62,1.30,2.02]);tgt=np.array([0.42,0.08,0.50]);fov=41;W,H=1080,1920
fwd=(tgt-pos)/np.linalg.norm(tgt-pos);right=np.cross(fwd,[0,1,0]);right/=np.linalg.norm(right);up=np.cross(right,fwd)
f=(H/2)/np.tan(np.radians(fov)/2)
ys,xs=np.mgrid[0:H,0:W]
d=fwd[None,None]+((xs-W/2)/f)[...,None]*right+(-(ys-H/2)/f)[...,None]*up
t=(YB-pos[1])/d[...,1]; P=pos+d*t[...,None]
u=P[...,0]/BW; v=(P[...,2]-BZ0)/BH
valid=(u>0.03)&(u<0.97)&(v>0.03)&(v<0.97)&(t>0)
res={}
for r in ['canvas','canvas-rows','pixi','pixi-persp','pixi-persp-rows','ref']:
    try: im=np.asarray(Image.open(f'out/frames/{r}-grad_00.png').convert('RGB'),dtype=float)
    except FileNotFoundError: continue
    paper=valid&(im[...,2]<8)       # pixels showing the paper texture (not the plate)
    # plate is inset: its own uv covers [0,1] over uFrac .2108..0.7892, vFrac .12..0.88 → truth in plate-local coords
    MX,MZ=0.2108,0.12; lu=(u-MX)/(1-2*MX); lv=(v-MZ)/(1-2*MZ); plate=valid&(im[...,2]>247)&(lu>0.02)&(lu<0.98)&(lv>0.02)&(lv<0.98)
    out={}
    for name,msk,tu,tv in (('paper',paper,u,v),('plate',plate,lu,lv)):
        eu=(im[...,0]/255-tu)[msk]*1023; ev=(im[...,1]/255-tv)[msk]*1023   # error in texels of a 1024 texture
        e=np.hypot(eu,ev); out[name]=dict(n=int(msk.sum()),mean_texels=float(e.mean()),p95=float(np.percentile(e,95)),max=float(e.max()))
    res[r]=out; print(f"{r:11s} paper mean {out['paper']['mean_texels']:.2f} p95 {out['paper']['p95']:.2f} | plate mean {out['plate']['mean_texels']:.2f} p95 {out['plate']['p95']:.2f} max {out['plate']['max']:.1f} (texels of 1024)")
json.dump(res,open('out/uv-accuracy.json','w'),indent=1)
