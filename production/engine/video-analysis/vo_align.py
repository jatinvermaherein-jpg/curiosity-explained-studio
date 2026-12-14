#!/usr/bin/env python3
"""vo_align.py — measured VO alignment for Hinglish reels (RULE §15 + raw-phrase §19).

Pipeline:
  1. Energy VAD -> RAW speech segments (explicit in/out, fine gaps kept).
  2. DP groups raw segments into script lines (word-share duration prior).
  3. Line boundaries follow the v9 convention:
       line[i].in  = start of line i's FIRST raw segment
       line[i].out = start of line i+1's FIRST raw segment
       last line out = VO duration
     -> contiguous slots, exactly like productions/fridge-heat/vo-timing.json,
        with every CTA boundary landing on a raw speech start (raw-phrase rule).

Usage:
  python3 vo_align.py <vo.wav> <script.txt> <out.json> [--dump-segments segs.json]
  python3 vo_align.py --validate <vo.wav> <spec_or_votiming.json>
"""
import json
import sys
import wave

import numpy as np

SR_TARGET = 24000
FRAME = 0.025
HOP = 0.010
MIN_SEG = 0.12       # drop shorter noise blips
MIN_SPLIT_GAP = 0.15  # gaps below this are consonant closures, not pauses
MERGE_GAP = 0.10      # merge segments separated by less than this


def load_wav(path):
    with wave.open(path, 'rb') as w:
        sr = w.getframerate()
        n = w.getnframes()
        ch = w.getnchannels()
        sw = w.getsampwidth()
        raw = w.readframes(n)
    if sw != 2:
        raise SystemExit(f'want s16 wav, got sampwidth={sw}')
    x = np.frombuffer(raw, dtype='<i2').astype(np.float32) / 32768.0
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, sr


def energy_envelope(x, sr):
    fl = int(FRAME * sr)
    hp = int(HOP * sr)
    n = 1 + max(0, (len(x) - fl) // hp)
    frames = np.lib.stride_tricks.as_strided(
        x, shape=(n, fl), strides=(x.strides[0] * hp, x.strides[0])
    ).copy()
    e = np.sqrt((frames ** 2).mean(axis=1))
    t = (np.arange(n) * hp + fl / 2) / sr
    return t, e


def vad_segments(t, e, vo_dur):
    lo = np.percentile(e, 10)
    hi = np.percentile(e, 90)
    thr = max(lo * 2.5, lo + 0.10 * (hi - lo))
    if hi < 1e-4:  # silence
        return []
    mask = e > thr
    segs = []
    i = 0
    n = len(mask)
    while i < n:
        if not mask[i]:
            i += 1
            continue
        j = i
        while j < n and mask[j]:
            j += 1
        segs.append([t[i] - HOP / 2, t[min(j, n - 1)] + FRAME / 2])
        i = j
    # merge close segments (consonant closures)
    merged = []
    for s in segs:
        if merged and s[0] - merged[-1][1] < MERGE_GAP:
            merged[-1][1] = s[1]
        else:
            merged.append(s)
    # split on real pauses: keep segments apart if gap >= MIN_SPLIT_GAP
    out = []
    for s in merged:
        if out and s[0] - out[-1][1] < MIN_SPLIT_GAP:
            out[-1][1] = s[1]
        else:
            out.append(s)
    # drop blips, clamp
    out = [[max(0.0, a), min(vo_dur, b)] for a, b in out if b - a >= MIN_SEG]
    return [[round(a, 3), round(b, 3)] for a, b in out]


def group_lines(segs, words, vo_dur):
    """DP: assign consecutive raw segments to lines; cuts at segment starts."""
    n_lines = len(words)
    n_segs = len(segs)
    if n_segs == 0:
        raise SystemExit('no speech segments found')
    starts = [s[0] for s in segs]
    total_w = sum(words) or 1
    span = vo_dur - starts[0]
    exp = [max(0.25, span * w / total_w) for w in words]

    NEG = 1e18
    # dp[i][j] = min cost assigning first i lines using segments up to j (exclusive)
    # line i (0-based) gets segments [cut_i, j), its slot = [starts[cut_i], starts[j] or vo_dur)
    dp = [[NEG] * (n_segs + 1) for _ in range(n_lines + 1)]
    back = [[0] * (n_segs + 1) for _ in range(n_lines + 1)]
    dp[0][0] = 0.0
    for i in range(1, n_lines + 1):
        for j in range(i, n_segs + 1 - (n_lines - i)):
            for k in range(i - 1, j):
                if dp[i - 1][k] >= NEG:
                    continue
                c0 = starts[k]
                c1 = starts[j] if j < n_segs else vo_dur
                d = c1 - c0
                if d <= 0:
                    continue
                cost = abs(np.log(d / exp[i - 1]))
                # tiny preference for covering more segments with longer lines
                c = dp[i - 1][k] + cost
                if c < dp[i][j]:
                    dp[i][j] = c
                    back[i][j] = k
    j = n_segs
    cuts = []
    for i in range(n_lines, 0, -1):
        k = back[i][j]
        cuts.append(k)
        j = k
    cuts = cuts[::-1]  # cuts[i] = first segment index of line i
    lines = []
    for i in range(n_lines):
        a = starts[cuts[i]]
        b = starts[cuts[i + 1]] if i + 1 < n_lines else vo_dur
        lines.append({
            'in': round(a, 2),
            'out': round(b, 2),
            'w': round(b - a, 2),
            'segs': segs[cuts[i]:(cuts[i + 1] if i + 1 < n_lines else n_segs)],
        })
    return lines


def align(vo_path, script_path, out_path, dump=None):
    x, sr = load_wav(vo_path)
    vo_dur = len(x) / sr
    t, e = energy_envelope(x, sr)
    segs = vad_segments(t, e, vo_dur)
    script = [l.strip() for l in open(script_path, encoding='utf-8') if l.strip()]
    words = [len(l.split()) for l in script]
    lines = group_lines(segs, words, vo_dur)
    res = {
        'vo': vo_path,
        'vo_duration': round(vo_dur, 2),
        'raw_segments': segs,
        'lines': [
            {'text': txt, 'in': l['in'], 'out': l['out'], 'w': l['w'], 'raw': l['segs']}
            for txt, l in zip(script, lines)
        ],
    }
    json.dump(res, open(out_path, 'w'), indent=1, ensure_ascii=False)
    if dump:
        json.dump(segs, open(dump, 'w'))
    print(f'vo={vo_dur:.2f}s raw_segs={len(segs)} lines={len(lines)} -> {out_path}')
    for i, (txt, l) in enumerate(zip(script, lines)):
        print(f'{i+1:2d} {l["in"]:6.2f}-{l["out"]:6.2f} ({l["w"]:4.2f}s)  {txt[:48]}')


def validate(vo_path, ref_path):
    """Compare our alignment of a spec/votiming's own captions against its stored in/out."""
    ref = json.load(open(ref_path))
    if 'beats' in ref:
        lines = [(b['caption'], b['in'], b['out']) for b in ref['beats']]
    else:
        lines = [(l['text'], l['in'], l['out']) for l in ref['lines']]
    import os, tempfile
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf-8') as f:
        for txt, _, _ in lines:
            f.write(txt + '\n')
        sp = f.name
    x, sr = load_wav(vo_path)
    vo_dur = len(x) / sr
    t, e = energy_envelope(x, sr)
    segs = vad_segments(t, e, vo_dur)
    words = [len(txt.split()) for txt, _, _ in lines]
    mine = group_lines(segs, words, vo_dur)
    os.unlink(sp)
    errs = []
    for (txt, rin, rout), m in zip(lines, mine):
        e1 = abs(m['in'] - rin)
        e2 = abs(m['out'] - rout)
        errs += [e1, e2]
        print(f'{rin:6.2f}-{rout:6.2f} | {m["in"]:6.2f}-{m["out"]:6.2f} | d {e1:4.2f} {e2:4.2f} | {txt[:40]}')
    print(f'raw_segs={len(segs)} mean|err|={np.mean(errs):.3f}s max|err|={np.max(errs):.3f}s')


if __name__ == '__main__':
    if sys.argv[1] == '--validate':
        validate(sys.argv[2], sys.argv[3])
    else:
        dump = None
        if '--dump-segments' in sys.argv:
            i = sys.argv.index('--dump-segments')
            dump = sys.argv[i + 1]
            sys.argv = sys.argv[:i]
        align(sys.argv[1], sys.argv[2], sys.argv[3], dump)
