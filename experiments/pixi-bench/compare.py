"""compare.py — merge out/results-*.json, compute visual error vs the 4x-subdivided reference, print tables."""
V=['canvas','canvas-rows','pixi','pixi-noaa','pixi-persp','pixi-persp-rows']
import json,glob,statistics as S,numpy as np
from PIL import Image
R={}
for f in glob.glob('out/results-*.json'):
    d=json.load(open(f)); R.update(d['renderers']); env=d['env']
FR=[0,10,20,30,40,50,60,70,80,89]
ld=lambda r,i:np.asarray(Image.open(f'out/frames/{r}_{i:02d}.png').convert('RGB'),dtype=np.float32)
def err(a,b):
    d=np.abs(a-b); mse=((a-b)**2).mean(); return dict(mad=d.mean(),rmse=mse**.5,psnr=10*np.log10(255**2/max(mse,1e-9)),p16=(d.max(2)>16).mean()*100,p48=(d.max(2)>48).mean()*100)
out={'env':env,'renderers':{}}
print('| renderer | fps (mean of runs) | frame ms med / p95 | prep ms | gpu-or-raster ms | peak RSS-sum MB | peak PSS MB | same-process sha | cross-process sha | hash (first 12) |')
print('|---|---|---|---|---|---|---|---|---|---|')
for r in V+['ref']:
    if r not in R: continue
    t=R[r]['timing']; fps=[x['fps'] for x in t]
    row=dict(fps=S.mean(fps),fps_all=[round(x,2) for x in fps],med=S.mean(x['frame']['median'] for x in t),p95=S.mean(x['frame']['p95'] for x in t),prep=S.mean(x['prep']['mean'] for x in t),render=S.mean(x['render']['mean'] for x in t),
             rss=max(x['peak']['rss'] for x in t),pss=max(x['peak']['pss'] for x in t),same=all(h['sameProcessIdentical'] for h in R[r]['hash']),cross=R[r]['crossProcessIdentical'],hash=R[r]['hash'][0]['allHash'][:12],gl=t[0].get('gl'))
    out['renderers'][r]=row
    print(f"| {r} | {row['fps']:.2f} ({', '.join(map(str,row['fps_all']))}) | {row['med']:.0f} / {row['p95']:.0f} | {row['prep'] if r.startswith('pixi') else float('nan'):.0f} | {row['render'] if r.startswith('pixi') else float('nan'):.0f} | {row['rss']:.0f} | {row['pss']:.0f} | {row['same']} | {row['cross']} | {row['hash']} |")
print()
print('| renderer vs 4x reference | MAD | RMSE | PSNR dB | px >16 | px >48 |'); print('|---|---|---|---|---|---|')
for r in V:
    es=[err(ld(r,i),ld('ref',i)) for i in FR]; m={k:float(np.mean([e[k] for e in es])) for k in es[0]}; w={k:float(max(e[k] for e in es)) for k in es[0]}
    out['renderers'][r]['vs_ref']=m; out['renderers'][r]['vs_ref_worst']=w
    print(f"| {r} | {m['mad']:.2f} | {m['rmse']:.2f} | {m['psnr']:.1f} | {m['p16']:.2f}% | {m['p48']:.2f}% |")
es=[err(ld('canvas',i),ld('pixi',i)) for i in FR]; m={k:float(np.mean([e[k] for e in es])) for k in es[0]}; out['canvas_vs_pixi']=m
print(f"\ncanvas vs pixi (AA): MAD {m['mad']:.2f} RMSE {m['rmse']:.2f} PSNR {m['psnr']:.1f} px>16 {m['p16']:.2f}% px>48 {m['p48']:.2f}%")
for r in ['canvas','pixi-persp-rows']:
    a=np.abs(ld(r,40)-ld('ref',40)).max(2); Image.fromarray(np.clip(a*8,0,255).astype('uint8')).resize((540,960)).save(f'out/diff_{r}_vs_ref_f40.png')
# crop of the curl edge for visual evidence
box=(0,150,420,650)
cr=[Image.open(f'out/frames/{r}_40.png').convert('RGB').crop(box).resize((420,500)) for r in ['canvas','pixi','ref']]
s=Image.new('RGB',(1260,500)); [s.paste(c,(420*i,0)) for i,c in enumerate(cr)]; s.save('out/crop_canvas_pixi_ref_f40.png')
json.dump(out,open('out/summary.json','w'),indent=1)
# ---- texture-mapping fidelity (no shading, no shadow): isolates affine/perspective error from flat-shading granularity
ldn=lambda r,i:np.asarray(Image.open(f'out/frames/{r}-ns_{i:02d}.png').convert('RGB'),dtype=np.float32)
print('\n| texture-only vs 4x reference | MAD | RMSE | PSNR dB | px >16 | px >48 |'); print('|---|---|---|---|---|---|')
out['texture_only']={}
for r in V:
    es=[err(ldn(r,i),ldn('ref',i)) for i in FR]; m={k:float(np.mean([e[k] for e in es])) for k in es[0]}; out['texture_only'][r]=m
    print(f"| {r} | {m['mad']:.2f} | {m['rmse']:.2f} | {m['psnr']:.1f} | {m['p16']:.2f}% | {m['p48']:.2f}% |")
es=[err(ldn('canvas',i),ldn('pixi',i)) for i in FR]; m={k:float(np.mean([e[k] for e in es])) for k in es[0]}; out['texture_only']['canvas_vs_pixi']=m
print(f"texture-only canvas vs pixi: MAD {m['mad']:.2f} PSNR {m['psnr']:.1f} px>16 {m['p16']:.2f}%")
json.dump(out,open('out/summary.json','w'),indent=1)
