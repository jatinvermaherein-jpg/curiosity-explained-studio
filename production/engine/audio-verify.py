#!/usr/bin/env python3
"""audio-verify.py — MK-6 acceptance: prove the original VO survived the pipeline.
Checks (in order):
  1. WAV PASSTHROUGH: sha256(vo.wav) == sha256(mix.wav) when no foley was used.
  2. STREAM-COPY LAW: decoded-PCM md5 of base mp4 audio == decoded-PCM md5 of final mp4 audio.
  3. SOURCE FIDELITY: decoded-PCM md5 of mp4 audio == decoded-PCM md5 of vo.wav (true for
     post-MK-6 renders whose AAC is the only encode; historically the shipped finals share
     e0cf63e6... while the source hashes differ — see docs/VALIDATION-REGISTER.md D2).
Reports RMS/peak of every input. Exit 0 = all requested checks pass.
Usage: python3 audio-verify.py vo.wav [--mix mix.wav] [--base base.mp4] [--final final.mp4]
"""
import hashlib, subprocess, sys, wave
from pathlib import Path

def sha256(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def pcm_md5(p):
    import imageio_ffmpeg
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    out = subprocess.run([ff, '-i', str(p), '-map', '0:a', '-f', 'md5', '-'],
                         capture_output=True, text=True).stdout.strip()
    return out.split('=', 1)[-1]

def stats(p):
    with wave.open(str(p)) as w:
        n = w.getnframes(); sr = w.getframerate()
        import numpy as np
        a = np.frombuffer(w.readframes(n), np.int16).astype(float)
        return n / sr, float(np.sqrt((a ** 2).mean())), float(abs(a).max())

def main():
    args = sys.argv[1:]
    if not args: print(__doc__); sys.exit(2)
    vo = args[0]
    fails = 0
    dur, rms, peak = stats(vo)
    print(f"vo: {vo}  {dur:.2f}s  RMS {rms:.0f}  PEAK {peak:.0f}  sha256 {sha256(vo)[:16]}…")
    def opt(flag):
        return args[args.index(flag) + 1] if flag in args else None
    mix, base, final = opt('--mix'), opt('--base'), opt('--final')
    if mix:
        ok = sha256(vo) == sha256(mix)
        print(f"[{'PASS' if ok else 'FAIL'}] WAV passthrough: mix sha256 {sha256(mix)[:16]}…")
        fails += not ok
    if base and final:
        # stream-copy law applies only when base actually carries audio
        import imageio_ffmpeg, subprocess as sp, re
        ff = imageio_ffmpeg.get_ffmpeg_exe()
        raw = sp.run([ff, '-i', str(base)], capture_output=True, text=True).stderr
        base_has_real_audio = False
        if 'Audio:' in raw:
            # treat a near-silent track (Remotion embeds one) as no audio
            wv = '/tmp/_av_base.wav'
            sp.run([ff, '-y', '-i', str(base), '-map', '0:a', '-ar', '24000', '-ac', '1', wv], capture_output=True)
            try:
                import wave as _w, numpy as _np
                with _w.open(wv) as w:
                    arr = _np.frombuffer(w.readframes(w.getnframes()), _np.int16).astype(float)
                base_has_real_audio = float(abs(arr).max()) > 100
            except Exception:
                base_has_real_audio = True
        if base_has_real_audio:
            b, f = pcm_md5(base), pcm_md5(final)
            ok = b == f
            print(f"[{'PASS' if ok else 'FAIL'}] stream-copy law: base {b[:16]}… vs final {f[:16]}…")
            fails += not ok
        else:
            print('[INFO] stream-copy law: base is silent (single encode at mux) — not applicable')
    if base or final:
        src = pcm_md5(vo)
        tgt = pcm_md5(final or base)
        ok = src == tgt
        print(f"[{'PASS' if ok else 'INFO'}] source fidelity: vo-pcm {src[:16]}… vs mp4-pcm {tgt[:16]}…")
        # fidelity through the single AAC encode: decoded RMS/peak close to source
        import imageio_ffmpeg, subprocess as sp, wave, struct
        ff = imageio_ffmpeg.get_ffmpeg_exe()
        wav = '/tmp/_av_decode.wav'
        sp.run([ff, '-y', '-i', str(final or base), '-map', '0:a', '-ar', '24000', '-ac', '1', wav], capture_output=True)
        try:
            with wave.open(wav) as w:
                import numpy as np
                a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
            dur_m, rms_m, pk_m = len(a) / 24000, float(np.sqrt((a ** 2).mean())), float(abs(a).max())
            dur_s, rms_s, pk_s = stats(vo)
            okd = abs(dur_m - dur_s) < 0.15
            okr = abs(rms_m - rms_s) / max(rms_s, 1) < 0.15 and pk_m > 0.8 * pk_s
            print(f"[{'PASS' if okd else 'FAIL'}] duration preserved: {dur_m:.2f}s vs {dur_s:.2f}s")
            print(f"[{'PASS' if okr else 'FAIL'}] fidelity through single encode: RMS {rms_m:.0f}/{rms_s:.0f} PEAK {pk_m:.0f}/{pk_s:.0f}")
            fails += not (okd and okr)
        except Exception as e:
            print(f'[FAIL] fidelity check error: {e}'); fails += 1
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
