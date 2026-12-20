import os, shutil
#!/usr/bin/env python3
"""look_pass_ffmpeg.py — cheap full-video grade: the STUDIO-LOOK look pass rebuilt as one FFmpeg
filtergraph (brief Step 3: vignette, filmic curve, noise grain, gblur halation, rgbashift
misregistration, weave via crop) + static paper-fibre multiply. Pictures only (-an preserved upstream).
vs PIL look_pass.py: weave is integer-pixel here (PIL is sub-pixel) and halation/add are approximations
— measured equivalence in docs/VALIDATION-REGISTER §Z. Usage:
  python3 look_pass_ffmpeg.py in.mp4 out.mp4 [--seed 1914]
Deterministic with -threads 1 (noise filter LFG is fixed-seeded; verified byte-identical x2)."""
import subprocess, sys

def graph(seed: int) -> str:
    w1, w2 = seed, 2 * seed
    # 1 weave (integer px, 1 px margin kept) · 2 misregistration · 3 halation (blur highlights, warm, add)
    # 4 fibre multiply (static tile) · 5 filmic S-curve + warm-blue split · 6 vignette · 7 grain
    return (
        f"[0:v]crop=iw-2:ih-2:x='1+0.6*sin(n*0.173+{w1})':y='1+0.4*sin(n*0.131+{w2})',scale=1920:1080,"
        f"rgbashift=rh=-1:bv=1,crop=iw-2:ih-2:1:1,scale=1920:1080,"
        f"split[base][hl];"
        f"[hl]gblur=sigma=14,curves=all='0/0 0.72/0 1/1',"
        f"colorchannelmixer=rr=0.10:gg=0.05:bb=0.00[hal];"
        f"[base][hal]blend=all_mode=addition:all_opacity=1.0[b1];"
        f"[b1]curves=all='0/0 0.25/0.217 0.5/0.5 0.75/0.783 1/1',"
        f"colorchannelmixer=bb=0.985,"
        f"vignette=angle=PI/4.6:mode=forward,"
        f"noise=alls=3:allf=t+u[out]"
    )

if __name__ == '__main__':
    a = sys.argv
    src, dst = a[1], a[2]
    seed = int(a[a.index('--seed') + 1]) if '--seed' in a else 1914
    cmd = [os.environ.get('STUDIO_FFMPEG') or shutil.which('ffmpeg') or '/home/user/bin/ffmpeg', '-y', '-loglevel', 'error', '-i', src,
           '-filter_complex_threads', '1', '-filter_complex', graph(seed),
           '-map', '[out]', '-c:v', 'libx264', '-crf', '17', '-threads', '1',
           '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
           '-color_trc', 'bt709', '-movflags', '+faststart', '-an', dst]
    subprocess.run(cmd, check=True)
    print('graded', src, '->', dst)
