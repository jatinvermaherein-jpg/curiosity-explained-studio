"""seam_audit.py — measures camera-motion continuity across cuts from a beat list (no rendering needed).
A cut is a DEAD STOP if camera speed on both sides of it is below --eps (% of frame per second).
Input: JSON with beats[].t=[start,end], beats[].camera={scale:[s0,s1], x_pct, hold_s?, dur_s?, v_profile?}.
  camera.ease == 'v_profile' (score-compile.py output): speed interpolated linearly through v_profile knots
  [[u,v],...] in %/s over the beat; legacy fallback = cubic in-out (the old Remotion kit's CURVES.cam).
usage: python seam_audit.py motion-spec.json [--eps 0.3]"""
import json,sys
def bez(x1,y1,x2,y2):
    def f(x):
        lo,hi=0,1
        for _ in range(40):
            t=(lo+hi)/2; X=3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3
            lo,hi=(t,hi) if X<x else (lo,t)
        return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3
    return f
CAM=bez(.65,0,.35,1)
def speed(b,at_end,eps_dt=0.05):
    c=b.get('camera') or {}; s0,s1=c.get('scale',[1,1]); x=c.get('x_pct',0); d=b['t'][1]-b['t'][0]; h=c.get('hold_s',0); md=c.get('dur_s',max(.3,d-h))
    if c.get('ease')=='v_profile':
        vp=c['v_profile']
        def sp(u):
            u=min(1,max(0,u))
            for k in range(len(vp)-1):
                if vp[k][0]<=u<=vp[k+1][0]:
                    fr=(u-vp[k][0])/max(1e-9,vp[k+1][0]-vp[k][0]); return vp[k][1]+(vp[k+1][1]-vp[k][1])*fr
            return vp[-1][1]
        return abs(sp(1.0 if at_end else 0.0))
    def pos(t): u=CAM(min(1,max(0,(t-h)/md)) if t>=h else 0); return (s0+(s1-s0)*u)*100, x*u
    t=d if at_end else 0; a=pos(max(0,t-eps_dt)) if at_end else pos(t); b2=pos(t) if at_end else pos(t+eps_dt)
    return (abs(b2[0]-a[0])+abs(b2[1]-a[1]))/eps_dt          # % per second (scale% + shift%)
if __name__=='__main__':
    B=json.load(open(sys.argv[1]))['beats']; eps=float(sys.argv[sys.argv.index('--eps')+1]) if '--eps' in sys.argv else 0.3
    dead=0; rows=[]
    for i in range(len(B)-1):
        o,n=speed(B[i],True),speed(B[i+1],False); isdead=o<eps and n<eps; dead+=isdead; rows.append((B[i]['id'],B[i+1]['id'],round(o,2),round(n,2),isdead))
    if not rows:
        print('0 cuts (need >=2 beats) — nothing to audit'); sys.exit(0)
    print(f'{len(rows)} cuts, {dead} dead stops ({100*dead/len(rows):.0f}%) at eps={eps} %/s'); 
    for r in rows[:6]: print(' ',r)
