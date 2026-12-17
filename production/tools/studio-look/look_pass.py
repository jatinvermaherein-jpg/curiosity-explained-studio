"""look_pass.py — the ONE final grade for a composite frame (never touches audio). Deterministic: all noise is seeded by (seed, frame).
usage: python look_pass.py in.png out.png [--frame N] [--seed S]"""
import sys,numpy as np
from PIL import Image,ImageFilter
def noise(h,w,cell,rng): 
    a=rng.random((h//cell+2,w//cell+2)).astype('f4'); return np.asarray(Image.fromarray((a*255).astype('u1')).resize((w,h),Image.BICUBIC),dtype='f4')/255
def look(img,frame=0,seed=1914):
    rng=np.random.default_rng([seed,frame]); a=np.asarray(img.convert('RGB'),dtype='f4')/255; h,w,_=a.shape
    # 1. gate weave: sub-pixel shift, seeded, <=0.6px, smooth over frames
    dx,dy=0.6*np.sin(frame*0.173+seed),0.4*np.sin(frame*0.131+2*seed)
    a=np.asarray(Image.fromarray((a*255).astype('u1')).transform((w,h),Image.AFFINE,(1,0,dx,0,1,dy),Image.BICUBIC),dtype='f4')/255
    # 2. print misregistration: red and blue planes off by 1px in opposite directions (stands in for separate ink/wash plates)
    a[...,0]=np.roll(a[...,0],1,axis=1); a[...,2]=np.roll(a[...,2],-1,axis=1)
    # 3. halation: bleed of highlights, warm
    hi=np.clip((a.mean(2)-0.72)/0.28,0,1)[...,None]; bl=np.asarray(Image.fromarray((hi[...,0]*255).astype('u1')).filter(ImageFilter.GaussianBlur(14)),dtype='f4')/255
    a=a+bl[...,None]*np.array([0.10,0.05,0.0],dtype='f4')
    # 4. paper fibre multiply (static per video: seeded by seed only)
    r0=np.random.default_rng(seed); fib=0.94+0.06*noise(h,w,3,r0)*0.6+0.06*noise(h,w,40,r0)*0.4; a=a*fib[...,None]
    # 5. gentle filmic curve + warm shadows
    a=np.clip(a,0,1); a=a*a*(3-2*a)*0.35+a*0.65; a[...,2]*=0.985
    # 6. vignette
    y,x=np.mgrid[0:h,0:w]; v=1-0.28*(((x/w-.5)*1.15)**2+((y/h-.5)*1.15)**2)*2; a=a*v[...,None]
    # 7. grain: new every frame, luminance-weighted (more in mids)
    g=rng.normal(0,1,(h,w)).astype('f4'); m=4*a.mean(2)*(1-a.mean(2)); a=a+(g*0.018*(0.4+m))[...,None]
    return Image.fromarray((np.clip(a,0,1)*255+0.5).astype('u1'))
if __name__=='__main__':
    ar=sys.argv; fr=int(ar[ar.index('--frame')+1]) if '--frame' in ar else 0; sd=int(ar[ar.index('--seed')+1]) if '--seed' in ar else 1914
    look(Image.open(ar[1]),fr,sd).save(ar[2])
