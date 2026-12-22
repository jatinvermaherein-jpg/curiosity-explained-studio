#!/usr/bin/env python3
"""wobble_sfx.py - procedural sound design for IT WON'T FALL (10 s, 48 kHz stereo).

SOUND brief: real physical cues in sync with picture + a designed rising hum
locked to the precession frequency curve (the film's argument in sound).
Cue times match production/specs/wobble-10s-2026-12.json timeline.
Deterministic (seeded). Stdlib wave + numpy only (labvenv).
"""
import json, math, sys, wave, hashlib
import numpy as np

SR = 48000
DUR = 10.0
N = int(SR * DUR)


def tone(f0, f1, t0, t1, kind='sine', attack=0.004, release=0.05, curve=1.0):
    """band of audio zeros; adds a swept tone into slice [t0, t1)."""
    return None  # placeholder shape (unused) - kept for symmetry


def iir(x, a):
    """one-pole lowpass, a in (0,1); deterministic."""
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a * (x[i] - acc)
        y[i] = acc
    return y


def add(buf, sig, t0):
    i0 = int(t0 * SR)
    n = min(len(sig), N - i0)
    if n > 0:
        buf[i0:i0 + n] += sig[:n]


def env(n, attack, release):
    e = np.ones(n)
    a = max(1, int(attack * SR))
    r = max(1, int(release * SR))
    e[:a] = np.linspace(0, 1, a)
    e[-r:] *= np.linspace(1, 0, r)
    return e


def swept(f_start, f_end, dur, curve=1.0, kind='sine', attack=0.004, release=0.05, vib=0.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = (t / max(dur, 1e-6)) ** curve
    f = f_start + (f_end - f_start) * u
    if vib:
        f = f * (1 + vib * np.sin(2 * np.pi * 5.5 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    if kind == 'sine':
        x = np.sin(ph)
    elif kind == 'tri':
        x = 2 / np.pi * np.arcsin(np.sin(ph))
    else:
        x = np.sin(ph)
    return x * env(n, attack, release)


def noise(dur, lp=0.25, attack=0.001, release=0.02, seed=0):
    rng = np.random.RandomState(seed)
    n = int(dur * SR)
    x = rng.randn(n)
    x = iir(x, lp)
    x = x / (np.max(np.abs(x)) + 1e-9)
    return x * env(n, attack, release)


def hum(f0, f1, dur, curve=1.9):
    """the wobble: rising hum = precession frequency sweep (185 -> 940 Hz)."""
    return swept(f0, f1, dur, curve=curve, kind='sine', attack=0.25, release=0.35, vib=0.012)


def gen_all(spec):
    x = np.zeros(N)
    seed = spec.get('seed', 20261221)

    # 0.2 s: drawer tick (two small wood knocks)
    add(x, noise(0.04, lp=0.5, seed=seed) * 0.22, 0.16)
    add(x, swept(240, 170, 0.06, kind='tri', attack=0.002, release=0.04) * 0.20, 0.16)
    add(x, noise(0.03, lp=0.6, seed=seed + 1) * 0.14, 0.27)

    # 0.6 s: drawer slide (filtered noise band, short)
    add(x, noise(0.38, lp=0.06, attack=0.06, release=0.16, seed=seed + 2) * 0.09, 0.42)

    # 1.5 s: coin spin-up whirr (short chirp)
    add(x, swept(1200, 2600, 0.30, kind='sine', attack=0.01, release=0.12, vib=0.02) * 0.12, 1.42)

    # 2.0 s: coin SLAP flat on wood (impact)
    add(x, noise(0.10, lp=0.7, attack=0.001, release=0.06, seed=seed + 3) * 0.30, 2.0)
    add(x, swept(320, 90, 0.16, kind='sine', attack=0.001, release=0.12) * 0.22, 2.0)

    # 3.2-8.0 s: rising precession hum (185 -> 940 Hz, curve matches kinematics)
    add(x, hum(185, 940, 4.8, curve=1.9) * 0.22, 3.2)

    # 8.0 s: coin SLAP flat (end of wobble) + brief silence cue
    add(x, noise(0.12, lp=0.8, attack=0.001, release=0.07, seed=seed + 4) * 0.34, 8.0)
    add(x, swept(280, 70, 0.20, kind='sine', attack=0.001, release=0.14) * 0.26, 8.0)

    # 8.9 s: wood STAMP thump (brand) - loudest cue
    add(x, swept(150, 55, 0.26, kind='sine', attack=0.001, release=0.18) * 0.42, 8.9)
    add(x, noise(0.07, lp=0.55, attack=0.001, release=0.045, seed=seed + 5) * 0.18, 8.9)

    # paper rustle bed: sparse rustle + low bed
    add(x, noise(0.8, lp=0.28, attack=0.15, release=0.3, seed=seed + 6) * 0.025, 0.9)
    add(x, noise(0.9, lp=0.22, attack=0.2, release=0.35, seed=seed + 7) * 0.022, 6.3)
    bed = noise(2.2, lp=0.02, attack=0.5, release=0.6, seed=seed + 8) * 0.02
    add(x, bed, 7.6)
    lows = iir(x - iir(x, 0.015), 0.04) * 0.5
    x = x + lows

    # master: normalize to 0.50 (stamp clamp below enforces -6 dBFS ceiling)
    normalize = 0.50
    peak = max(1e-9, float(np.max(np.abs(x))))
    x = x / peak * normalize
    stamp = float(np.max(np.abs(x[int(8.85 * SR):int(9.25 * SR)])))
    if stamp > 0.502:
        x[int(8.85 * SR):int(9.25 * SR)] *= 0.502 / stamp
    peak = max(1e-9, float(np.max(np.abs(x))))
    return x, peak


def main(spec_path, out):
    spec = json.load(open(spec_path))
    x, peak = gen_all(spec)
    # gentle stereo width: tiny haas + decorrelated micro-noise
    s = x.copy()
    st = np.stack([s, s], axis=1)
    st[:, 1] = np.roll(s, 11) * 0.985  # hair of width
    data = (np.clip(st, -1, 1) * 32767).astype('<i2')
    with wave.open(out, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
    rms = float(np.sqrt((s ** 2).mean()))
    print(f"sfx wav sha256 {h}  peak_dbfs {20 * math.log10(peak):.2f}  rms_dbfs {20 * math.log10(rms + 1e-12):.2f}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
