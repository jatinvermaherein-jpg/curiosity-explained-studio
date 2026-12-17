"""engrave.py — PROTOTYPE cross-hatch engraving pass: turns any plate into ink hatching on paper (fixed-angle cross-hatch,
NOT contour-following). Deterministic. usage: python engrave.py in.png out.png [--ink 58,40,24] [--paper 241,231,206] [--pitch 7]"""
import sys,numpy as np
from PIL import Image,ImageFilter
def engrave(img,ink=(58,40,24),paper=(241,231,206),pitch=7,seed=3):
    g=np.asarray(img.convert('L').filter(ImageFilter.GaussianBlur(1.2)),dtype='f4')/255; h,w=g.shape; y,x=np.mgrid[0:h,0:w].astype('f4')
    rng=np.random.default_rng(seed); wob=np.asarray(Image.fromarray((rng.random((h//64+2,w//64+2))*255).astype('u1')).resize((w,h),Image.BICUBIC),dtype='f4')/255*2.0
    def lines(angle,p,thick):
        t=(x*np.cos(angle)+y*np.sin(angle)+wob*p*0.3)/p; f=np.abs(t-np.round(t)); return (f<thick).astype('f4')   # 1 on the line
    dark=1-g
    ink_amt=np.zeros_like(g)
    ink_amt+= lines(np.pi/4,pitch,0.16+0.30*np.clip((dark-0.15)/0.85,0,1))*(dark>0.15)
    ink_amt=np.maximum(ink_amt, lines(3*np.pi/4,pitch,0.14+0.22*np.clip((dark-0.45)/0.55,0,1))*(dark>0.45))
    ink_amt=np.maximum(ink_amt, lines(0.0,pitch*0.9,0.18+0.2*np.clip((dark-0.70)/0.30,0,1))*(dark>0.70))
    ink_amt=np.asarray(Image.fromarray((ink_amt*255).astype('u1')).filter(ImageFilter.GaussianBlur(0.6)),dtype='f4')/255
    out=np.array(paper,dtype='f4')[None,None]*(1-ink_amt[...,None])+np.array(ink,dtype='f4')[None,None]*ink_amt[...,None]
    return Image.fromarray(out.astype('u1'))
if __name__=='__main__':
    a=sys.argv; pit=int(a[a.index('--pitch')+1]) if '--pitch' in a else 7
    engrave(Image.open(a[1]),pitch=pit).save(a[2])
