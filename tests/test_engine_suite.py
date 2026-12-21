#!/usr/bin/env python3
"""test_engine_suite.py — QA levels 0-2 for the C1-derived engines (ADR-0022).
Every validator ships with cases it MUST reject (negative-testing skill). Run: python3 tests/test_engine_suite.py"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'production', 'engine'))
import drafting_score as DS
import kinetics as K
import pure3d as P3
import whitekey as WK

PASS, FAIL = 0, 0


def check(name, cond, expect_fail=False):
    global PASS, FAIL
    ok = (not cond) if expect_fail else cond
    if ok:
        PASS += 1
    else:
        FAIL += 1
        print('FAIL:', name)


def must_raise(name, fn, exc=(Exception,)):
    global PASS, FAIL
    try:
        fn()
    except exc:
        PASS += 1
        return
    FAIL += 1
    print('FAIL (did not raise):', name)


# ── pure3d ────────────────────────────────────────────────────────────────
r, u, f = P3.camera_basis((0, 0, -5), (0, 0, 0))
check('camera fwd +z', abs(f[2] - 1.0) < 1e-9 and abs(r[0] - 1.0) < 1e-9)
must_raise('degenerate camera', lambda: P3.camera_basis((0, 0, 0), (0, 0, 0)), ValueError)
pr = P3.project((0, 0, 0), (0, 0, -5), (0, 0, 0), 500, 100, 100)
check('center projects to center', abs(pr[0] - 50) < 1e-6 and abs(pr[1] - 50) < 1e-6)
check('behind camera = None', P3.project((0, 0, -9), (0, 0, -5), (0, 0, 0), 500, 100, 100) is None)
# RK4: circular orbit radius stays constant (physical law, whole motion)
mu = 1.0
r0 = (1.0, 0.0)
vc = math.sqrt(mu / 1.0)
traj = P3.rk4_orbit(r0, (0.0, vc), mu, 0.005, 2000)  # ~1.6 orbits
radii = [math.hypot(x, y) for x, y in traj]
check('circular orbit radius constant', max(abs(rr - 1.0) for rr in radii) < 0.01)
must_raise('bad radius', lambda: P3.phong_sphere(__import__('numpy').zeros((4, 4, 3)), 2, 2, -1, (1, 1, 1)), ValueError)

# ── kinetics ──────────────────────────────────────────────────────────────
check('ease_out_back(0)=0', abs(K.ease_out_back(0.0)) < 1e-9)
check('ease_out_back(1)=1', abs(K.ease_out_back(1.0) - 1.0) < 1e-9)
check('ease_out_back overshoots', K.ease_out_back(0.7) > 1.0)
must_raise('bad overshoot', lambda: K.ease_out_back(0.5, s=0), ValueError)
sx, sy = K.impact_squash(0.0)
check('impact squash law', sx > 1.2 and sy < 0.8)
check('impact decays', abs(K.impact_squash(1.0)[0] - 1.0) < 1e-6)
must_raise('bad width', lambda: K.impact_squash(0, width=0), ValueError)
check('bit flip mid = min scale', abs(K.bit_flip_scale(0.5) - 0.06) < 1e-9)
check('bit flip ends = 1', abs(K.bit_flip_scale(0.0) - 1.0) < 1e-9 and abs(K.bit_flip_scale(1.0) - 1.0) < 1e-9)
poly = K.wipe_polygon(1.0, 100, 100)
check('wipe quad has 4 pts', len(poly) == 4)
must_raise('bad wipe size', lambda: K.wipe_polygon(0.5, -1, 100), ValueError)

# ── drafting_score ────────────────────────────────────────────────────────
GOOD = {'beats': [
    {'intent': 'a', 'dur_s': 3.0, 'camera': {'move': 'push_in', 'from': 1.2, 'to': 0.9, 'exit_speed_pct_s': 0.9}},
    {'intent': 'b', 'dur_s': 3.0, 'camera': {'move': 'still'}},
]}
check('good score validates', DS.validate_score(GOOD) == [('a', 3.0), ('b', 3.0)])
must_raise('unknown beat key', lambda: DS.validate_score({'beats': [{'intent': 'x', 'dur_s': 3, 'bogus': 1}]}), KeyError)
must_raise('unknown camera key', lambda: DS.validate_score({'beats': [{'dur_s': 3, 'camera': {'barrel_roll': 1}}]}), KeyError)
must_raise('dur too short', lambda: DS.validate_score({'beats': [{'dur_s': 1.0}]}), ValueError)
must_raise('dur too long', lambda: DS.validate_score({'beats': [{'dur_s': 99.0}]}), ValueError)
must_raise('missing beats', lambda: DS.validate_score({}), ValueError)
check('seam 0 violations on good', DS.seam_audit(GOOD['beats']) == [])
BAD_SEAM = {'beats': [
    {'camera': {'move': 'push', 'from': 2.5, 'to': 2.5, 'exit_speed_pct_s': 2.5}},
    {'camera': {'move': 'truck_left', 'from': 0.5, 'to': 0.5}},
]}
check('seam catches dead-stop/overspeed', len(DS.seam_audit(BAD_SEAM['beats'])) >= 2)
check('still-still seam legal', DS.seam_audit([{'camera': {'move': 'still'}}, {'camera': {'move': 'static'}}]) == [])
samples = DS.v_profile(GOOD['beats'])
check('v_profile samples present', len(samples) == 22 and samples[0][1] == 1.2)

# ── whitekey (PIL required) ───────────────────────────────────────────────
try:
    from PIL import Image
    im = Image.new('RGB', (20, 20), (255, 255, 255))
    for x in range(8, 12):
        for y in range(8, 12):
            im.putpixel((x, y), (255, 250, 240))  # interior near-white
    im.putpixel((10, 2), (30, 30, 30))  # dark mark touching exterior
    out = WK.flood_key_white(im, feather=0.0)
    px = out.load()
    check('exterior keyed', px[0, 0][3] == 0)
    check('interior white PRESERVED', px[10, 10][3] == 255)
    check('dark mark PRESERVED', px[10, 2][3] == 255)
    must_raise('bad feather', lambda: WK.flood_key_white(im, feather=-1.0), ValueError)
    must_raise('bad thresh', lambda: WK.flood_key_white(im, thresh_min=999), ValueError)
except ImportError:
    print('SKIP whitekey tests: PIL missing')

print('engine-suite: %d pass, %d fail' % (PASS, FAIL))
sys.exit(1 if FAIL else 0)
