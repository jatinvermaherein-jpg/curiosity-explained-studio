#!/usr/bin/env python3
"""
BUILD CHECK — verifies a reel against thresholds measured from the channel's
own approved work (Circle / Microwave / Octopus). See BUILD-CHECKS.md.

Usage:  python3 build_check.py video.mp4 [--verbose]
Exit:   0 = PASS, 1 = FAIL (hard check failed)

Reports WHERE the static holds are, in seconds, so you can go fix that shot.
"""
import subprocess, sys, re, json, argparse
import numpy as np
import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()

HARD = dict(res=(1080,1920), fps_min=30, lufs=(-15.5,-12.5), tp_max=-1.5,
            hold_max=3.5, longholds_max=4, static_max=55.0, kbps_min=2290, ar_min=48000,
            motion_run_min=3.5, dead_slide_max=35.0)
SOFT = dict(bitpx_min=0.039, cpm=(20,32), shot=(2.0,3.4), dead_pct_max=15.0,
            runtime_max=80.0, sharp_min=1400, sat=(0.15,0.30))

def probe(p):
    s = subprocess.run([FF,"-hide_banner","-i",p],capture_output=True,text=True).stderr
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", s)
    dur = int(d.group(1))*3600+int(d.group(2))*60+float(d.group(3)) if d else 0
    v = re.search(r"Video: \w+ \([^)]*\)[^,]*, \w+\([^)]*\), (\d+)x(\d+)(?: \[[^\]]*\])?, ([\d.]+) kb/s, ([\d.]+) fps", s)
    a = re.search(r"Audio: \w+.*?, (\d+) Hz", s)
    br = re.search(r"bitrate: (\d+) kb/s", s)
    return dict(dur=dur,
        w=int(v.group(1)) if v else 0, h=int(v.group(2)) if v else 0,
        kbps=int(float(v.group(3))) if v else 0, fps=float(v.group(4)) if v else 0,
        ar=int(a.group(1)) if a else 0,
        total_kbps=int(br.group(1)) if br else 0)

def loud(p):
    s = subprocess.run([FF,"-hide_banner","-i",p,"-af",
        "loudnorm=I=-16:TP=-1.5:print_format=json","-f","null","-"],
        capture_output=True,text=True).stderr
    try:
        j = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', s, re.S).group(0))
        return float(j["input_i"]), float(j["input_tp"])
    except Exception:
        return None, None

def gray(p, fps=4, w=64, h=114):
    raw = subprocess.run([FF,"-v","error","-i",p,"-vf",
        f"fps={fps},scale={w}:{h}:flags=area,format=gray","-f","rawvideo","-"],
        capture_output=True).stdout
    n = len(raw)//(w*h)
    return np.frombuffer(raw[:n*w*h],dtype=np.uint8).reshape(n,h,w).astype(np.float32), fps

def static_report(p, fps=4):
    g, f = gray(p, fps)
    if len(g) < 2: return dict(holds=[], long=0, pct=0.0, changes=0)
    dif = np.abs(np.diff(g,axis=0)).mean(axis=(1,2))
    thr = max(0.35, float(np.percentile(dif,20))*0.5)
    is_static = dif < thr
    holds=[]; start=None
    for i,st in enumerate(is_static):
        t = i/f
        if st and start is None: start = t
        if not st and start is not None:
            holds.append((round(start,2), round(t,2))); start=None
    if start is not None: holds.append((round(start,2), round(len(is_static)/f,2)))
    holds = [(a,b) for a,b in holds if b-a > 0.5]
    # visual changes for pacing
    floor = float(np.percentile(dif,75))
    peaks=[i for i in range(1,len(dif)-1) if dif[i]>floor and dif[i]>=dif[i-1] and dif[i]>=dif[i+1]]
    merged=[]
    for i in peaks:
        t=i/f
        if not merged or t-merged[-1]>0.75: merged.append(t)
    # longest continuous motion run (what makes it feel like video)
    # RELATIVE threshold: a fixed 0.25 makes this metric change its answer with
    # sampling resolution (Circle ranged 5.1s..25.5s on identical pixels).
    # Comparing against the reel's own active-motion level is scale-invariant.
    ref = float(np.percentile(dif, 90))
    moving = dif > ref * 0.15
    runs=[]; cur=0
    for m in moving:
        if m: cur+=1
        else:
            if cur: runs.append(cur/f); cur=0
    if cur: runs.append(cur/f)
    longest_run = max(runs) if runs else 0.0
    # dead slides: art AND caption both inert
    cut = int(0.78*g.shape[1])
    art = np.abs(np.diff(g[:,:cut,:],axis=0)).mean(axis=(1,2))
    cap = np.abs(np.diff(g[:,cut:,:],axis=0)).mean(axis=(1,2))
    dead_slide_pct = float((((art<0.05)&(cap<0.05)).mean())*100)
    # dead time
    lowi = float(np.percentile(dif,25)); dead=0.0; s2=None
    for i,v in enumerate(dif):
        if v < lowi*0.9:
            s2 = i/f if s2 is None else s2
        else:
            if s2 is not None and (i-1)/f - s2 >= 1.0: dead += (i-1)/f - s2
            s2=None
    return dict(holds=holds, long=sum(1 for a,b in holds if b-a>2.0),
        max_hold=max((b-a for a,b in holds), default=0.0),
        pct=round(float(is_static.mean()*100),1),
        changes=len(merged), dead=round(dead,1),
        longest_motion_run=round(longest_run,2),
        dead_slide_pct=round(dead_slide_pct,1))

def sharpness(p):
    raw = subprocess.run([FF,"-v","error","-i",p,"-vf","fps=1,scale=480:-1,format=gray","-f","rawvideo","-"],
                         capture_output=True).stdout
    n = len(raw)//(480*854)
    if n < 1: return None
    a = np.frombuffer(raw[:n*480*854],dtype=np.uint8).reshape(n,854,480).astype(np.float32)
    lap = np.abs(4*a[:,1:-1,1:-1]-a[:,:-2,1:-1]-a[:,2:,1:-1]-a[:,1:-1,:-2]-a[:,1:-1,2:])
    return round(float(lap.var()),0)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--verbose",action="store_true")
    a=ap.parse_args()
    i=probe(a.video); lu,tp=loud(a.video); st=static_report(a.video); sh=sharpness(a.video)
    px=i["w"]*i["h"]; bitpx=(i["kbps"]*1000/px/i["fps"]) if px and i["fps"] else 0
    cpm=st["changes"]/(i["dur"]/60) if i["dur"] else 0
    shot=i["dur"]/max(st["changes"],1)
    deadpct=(st["dead"]/i["dur"]*100) if i["dur"] else 0

    rows=[]  # (level, name, value, threshold, ok)
    def add(lvl,name,val,thr,ok): rows.append((lvl,name,val,thr,ok))

    add("HARD","resolution",f'{i["w"]}x{i["h"]}',f'{HARD["res"][0]}x{HARD["res"][1]}',
        (i["w"],i["h"])==HARD["res"])
    add("HARD","frame rate",f'{i["fps"]:g} fps',f'>={HARD["fps_min"]}',i["fps"]>=HARD["fps_min"])
    add("HARD","loudness",f'{lu:.1f} LUFS' if lu is not None else "?",
        f'{HARD["lufs"][0]}..{HARD["lufs"][1]}',
        lu is not None and HARD["lufs"][0]<=lu<=HARD["lufs"][1])
    add("HARD","true peak",f'{tp:.2f} dBTP' if tp is not None else "?",f'<={HARD["tp_max"]}',
        tp is not None and tp<=HARD["tp_max"])
    add("HARD","longest static hold",f'{st["max_hold"]:.1f} s',f'<={HARD["hold_max"]} s',
        st["max_hold"]<=HARD["hold_max"])
    add("HARD","holds over 2 s",f'{st["long"]}',f'<={HARD["longholds_max"]}',st["long"]<=HARD["longholds_max"])
    add("HARD","static share",f'{st["pct"]:.1f} %',f'<={HARD["static_max"]} %',st["pct"]<=HARD["static_max"])
    add("HARD","continuous motion run",f'{st["longest_motion_run"]:.1f} s',f'>={HARD["motion_run_min"]} s',
        st["longest_motion_run"]>=HARD["motion_run_min"])
    add("HARD","dead slides art+cap inert",f'{st["dead_slide_pct"]:.1f} %',f'<={HARD["dead_slide_max"]} %',
        st["dead_slide_pct"]<=HARD["dead_slide_max"])
    add("HARD","audio sample rate",f'{i["ar"]} Hz',f'>={HARD["ar_min"]}',i["ar"]>=HARD["ar_min"])
    add("HARD","video bitrate",f'{i["kbps"]} kb/s',f'>={HARD["kbps_min"]}',i["kbps"]>=HARD["kbps_min"])

    add("SOFT","bitrate per pixel",f'{bitpx:.3f}',f'>={SOFT["bitpx_min"]}',bitpx>=SOFT["bitpx_min"])
    add("SOFT","changes / min",f'{cpm:.1f}',f'{SOFT["cpm"][0]}..{SOFT["cpm"][1]}',
        SOFT["cpm"][0]<=cpm<=SOFT["cpm"][1])
    add("SOFT","avg shot length",f'{shot:.2f} s',f'{SOFT["shot"][0]}..{SOFT["shot"][1]} s',
        SOFT["shot"][0]<=shot<=SOFT["shot"][1])
    add("SOFT","dead time",f'{st["dead"]:.1f} s ({deadpct:.0f} %)',f'<={SOFT["dead_pct_max"]:.0f} %',
        deadpct<=SOFT["dead_pct_max"])
    add("SOFT","runtime",f'{i["dur"]:.1f} s',f'<={SOFT["runtime_max"]} s',i["dur"]<=SOFT["runtime_max"])
    if sh: add("SOFT","sharpness",f'{sh:.0f}',f'>={SOFT["sharp_min"]}',sh>=SOFT["sharp_min"])

    hard_fail=[r for r in rows if r[0]=="HARD" and not r[4]]
    soft_fail=[r for r in rows if r[0]=="SOFT" and not r[4]]

    print(f"\n  BUILD CHECK — {a.video.split('/')[-1]}")
    print(f"  {i['w']}x{i['h']} · {i['fps']:g}fps · {i['kbps']}kb/s · {i['dur']:.1f}s · {i['ar']}Hz\n")
    for lvl,name,val,thr,ok in rows:
        tag = "PASS" if ok else ("FAIL" if lvl=="HARD" else "WARN")
        print(f"  {tag:4s} [{lvl}] {name:22s} {val:22s} need {thr}")

    print(f"\n  static holds ({len(st['holds'])} found, >0.5s):")
    if st["holds"]:
        for s,e in st["holds"]:
            d=e-s
            flag = "  <-- OVER 3.5s" if d>3.5 else ("  (over 2s)" if d>2.0 else "")
            print(f"    {s:6.2f}s → {e:6.2f}s   {d:4.2f}s{flag}")
    else:
        print("    none")

    verdict = "PASS" if not hard_fail else "FAIL — fix hard checks before upload"
    print(f"\n  {len(rows)-len(hard_fail)-len(soft_fail)} pass · {len(soft_fail)} warn · {len(hard_fail)} fail")
    print(f"  RESULT: {verdict}")
    if hard_fail:
        print("\n  HARD FAILURES:")
        for _,n,v,t,_ in hard_fail: print(f"    - {n}: {v} (need {t})")
    sys.exit(1 if hard_fail else 0)

if __name__=="__main__": main()
