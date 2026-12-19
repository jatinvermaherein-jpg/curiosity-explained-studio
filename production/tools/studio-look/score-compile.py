#!/usr/bin/env python3
"""score-compile.py — STUDIO-LOOK Score -> motion spec with VELOCITY-MATCHED SEAMS (brief Step 4).
Fixes the measured 18/18 dead-stop cuts (every beat eased in-out to zero at the cut).
Model per beat (non-stillness):
  speed profile knots [(u,v)]: v_in -> v_cruise over first 10 %, flat, v_cruise -> v_out over last 10 %;
  v_in  = 0.8 x previous beat's v_out  (velocity-matched seam, same direction; sign kept),
  v_out = beat cruise speed (declared exit_speed_pct_s overrides),
  STILLNESS intent = v=0 for the whole beat (the ONLY beat allowed to end at zero speed).
Output: motion-spec.json for seam_audit.py (beats[].camera.v_profile + legacy scale/x_pct).
usage: python3 score-compile.py score.example.json motion-spec.json
"""
import json, sys

STILLNESS = 'stillness'
CRUISE = {'push_in': 5.0, 'pull_out': 5.0, 'zoom_through': 6.0}   # emphasis 4-7 %/s
DRIFT = 1.2                                                        # drift 0.8-1.5 %/s


def beat_duration(b):
    return b['t'][1] - b['t'][0] if 't' in b else float(b.get('dur_s', 8.0))


def compile_score(score):
    raw = score.get('beats', [])
    # pass 1: durations + cruise speeds
    plan = []
    for idx, b in enumerate(raw):
        d = beat_duration(b)
        intent = b.get('intent', 'reveal')
        cam = b.get('camera', {}) or {}
        v_cruise = 0.0 if intent == STILLNESS else float(b.get('exit_speed_pct_s', CRUISE.get(cam.get('move', 'drift'), DRIFT)))
        plan.append({'b': b, 'd': d, 'intent': intent, 'cam': cam, 'v_cruise': v_cruise})
    # pass 2: velocity-matched chain
    beats, t0, prev_v_out = [], 0.0, None
    for idx, p in enumerate(plan):
        b, d, cam = p['b'], p['d'], p['cam']
        frm, to = cam.get('from', [1.0, 0.0]), cam.get('to', [1.0, 0.0])
        if p['intent'] == STILLNESS:
            v_in = v_out = 0.0
        else:
            v_in = 0.8 * prev_v_out if prev_v_out else 0.7 * p['v_cruise']
            v_out = p['v_cruise']
        e = 0.10  # edge ease fraction
        v_profile = [[0.0, v_in], [e, p['v_cruise']], [1 - e, p['v_cruise']], [1.0, v_out]]
        if p['intent'] == STILLNESS:
            v_profile = [[0.0, 0.0], [1.0, 0.0]]
        dist = abs(to[0] - frm[0]) * 100 + abs(to[1] - frm[1])
        beats.append({
            'id': b.get('id', f'B{idx}'),
            't': [t0, t0 + d],
            'intent': p['intent'],
            'shot': b.get('shot', ''),  # pass-through: per-beat shot/layer fields for demo compositors
            'camera': {'scale': [frm[0], to[0]], 'x_pct': to[1] - frm[1], 'x_from': frm[1],
                       'ease': 'v_profile', 'v_profile': v_profile,
                       'dist_pct': dist, 'dur_s': d},
            'seam_in': b.get('seam_in', {'type': 'hard_cut', 'match': 'velocity'}),
        })
        prev_v_out = v_out
        t0 += d
    return {'score_version': score.get('score_version', 1), 'video': score.get('video', 'unnamed'),
            'fps': score.get('fps', 30), 'seed': score.get('seed', 1914),
            'camera_default': 'v_profile', 'beats': beats,
            # STEP 2b: scored TYPE/layer entries pass through VERBATIM (QC round 1 lesson: audit the diff)
            'layers': score.get('layers', [])}


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    score = json.load(open(src))
    spec = compile_score(score)
    json.dump(spec, open(dst, 'w'), indent=1)
    # STEP 2b field-audit: layers must pass through byte-identical (JSON-equal)
    if score.get('layers', []) != spec.get('layers', []):
        print('FIELD-AUDIT FAIL: layers[] not passed through verbatim')
        sys.exit(2)
    print(f'compiled {src} -> {dst}: {len(spec["beats"])} beats, {len(spec["layers"])} layers, '
          f'camera_default=v_profile, layers field-audit OK')
