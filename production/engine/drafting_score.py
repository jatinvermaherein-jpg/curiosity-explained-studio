#!/usr/bin/env python3
"""drafting_score.py — score contract + seam audit (C1 architecture #1, rebuilt per ADR-0022).
A spec field is a promise (law 1): unknown keys are errors. Velocity seams must be
continuous (<=0.9 pct/s delta) unless both sides are still (playbook R3/R4 analogue)."""
STILL = {'still', 'static'}
KNOWN_BEAT_KEYS = {'intent', 'dur_s', 'camera', 'layers'}
KNOWN_CAMERA_KEYS = {'move', 'from', 'to', 'mid', 'exit_speed_pct_s'}


def validate_score(score):
    """Strict validation: unknown keys raise KeyError; bad types/ranges raise ValueError.
    Returns list of (intent, dur_s) on success."""
    if not isinstance(score, dict) or 'beats' not in score:
        raise ValueError('score must be a dict with beats[]')
    out = []
    for i, b in enumerate(score['beats']):
        for k in b:
            if k not in KNOWN_BEAT_KEYS:
                raise KeyError('unknown beat key %r at beat %d (law 1: a field must be read)' % (k, i))
        dur = b.get('dur_s')
        if not isinstance(dur, (int, float)) or dur < 2.0 or dur > 25.0:
            raise ValueError('beat %d: dur_s must be in [2,25], got %r' % (i, dur))
        cam = b.get('camera', {})
        for k in cam:
            if k not in KNOWN_CAMERA_KEYS:
                raise KeyError('unknown camera key %r at beat %d' % (k, i))
        out.append((b.get('intent', 'beat-%d' % i), dur))
    return out


def seam_audit(beats):
    """beats: list of dicts with camera.move + exit_speed_pct_s (+ next entry implied by 'to').
    Returns list of violation strings; empty list = pass.
    Rule: |exit_i - entry_{i+1}| <= 0.9 pct/s OR both sides still (0/0). exit <= 2.0."""
    viols = []
    for i in range(len(beats) - 1):
        a, b = beats[i], beats[i + 1]
        ca, cb = a.get('camera', {}), b.get('camera', {})
        exit_a = 0.0 if ca.get('move') in STILL else float(ca.get('exit_speed_pct_s', 0.0))
        entry_b = 0.0 if cb.get('move') in STILL else float(cb.get('from', 0.0))
        if exit_a > 2.0:
            viols.append('beat %d exit %.2f > 2.0 pct/s' % (i, exit_a))
        if abs(exit_a - entry_b) > 0.9 and not (exit_a == 0.0 and entry_b == 0.0):
            viols.append('seam %d-%d: |exit %.2f - entry %.2f| > 0.9' % (i, i + 1, exit_a, entry_b))
    return viols


def v_profile(beats):
    """Expand per-beat camera into (t_center, speed_pct_s) samples — smoothstep inside each beat.
    Beats must already validate; speeds capped at 2.0 by construction of inputs."""
    samples = []
    t = 0.0
    for b in beats:
        cam = b.get('camera', {})
        dur = float(b['dur_s'])
        still = cam.get('move') in STILL
        entry = 0.0 if still else float(cam.get('from', 0.0))
        exit_ = 0.0 if still else float(cam.get('exit_speed_pct_s', 0.0))
        for k in range(11):
            u = k / 10.0
            s = entry + (exit_ - entry) * (3 * u * u - 2 * u ** 3)  # smoothstep
            samples.append((t + u * dur, s))
        t += dur
    return samples
