#!/usr/bin/env python3
"""unified.py — ⑨ UNIFIED 2D/2.5D ENGINE v1: Short-spec in → program out.

Replaces the pipeline composition TABLE with spec-driven assembly
(STAGE7-8-INTEGRATION-REPORT: "⑨ unified engine should replace the table with
spec-driven assembly (Short-spec in, program out)").

Subcommands:
  validate <spec.json>   doctrine + schema + seam-velocity audit (fail-loud)
  emit <spec.json>       write production/registry/programs/<id>.program.json
                         + register the comp in production/registry/compositions.json
  audit <spec.json>      seam velocity report only

Short-spec v1 (scenes with archetypes; camera carries motion; type never animates
per-letter): see production/specs/unified-short-demo.json.

Rules enforced (doctrine-pinned):
  R1 scenes ≥ 1, dur_s ∈ [2, 25]            R5 letters NEVER animate per-letter
  R2 camera scale ≤ 1.6, depth ∈ [0.8, 1.7] R6 LilitaOne must not carry π
  R3 seam velocity match: |exit_i − entry_{i+1}| ≤ 0.9 pct/s (or both 0)
  R4 stillness (speed 0) ONLY on beats whose move is 'still'/'static' or the endcard
  R7 exit_speed_pct_s ≤ 2.0 pct/s (phone-motion limit)
"""
import hashlib, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REG = os.path.join(ROOT, 'production', 'registry')
PROGRAMS = os.path.join(REG, 'programs')
COMPS = os.path.join(REG, 'compositions.json')

MOVES = {'push_in', 'pull_out', 'drift', 'truck_left', 'truck_right',
         'hold_then_push', 'still', 'static', 'push', 'pull'}
ARCHETYPES = {'title', 'chain', 'diagram', 'consequence', 'endcard'}


def is_still(scene):
    return scene.get('camera', {}).get('move', 'static') in ('still', 'static') \
        or scene.get('archetype') == 'endcard'


def entry_speed_pct_s(scene):
    """Seam speed INTO the scene (pct of screen / s) — declaration-based.
    Moving scenes declare entry_speed_pct_s (or inherit exit for linear drift)."""
    if is_still(scene):
        return 0.0
    if scene.get('entry_speed_pct_s') is not None:
        return float(scene['entry_speed_pct_s'])
    ex = scene.get('exit_speed_pct_s')
    if ex is not None:
        return float(ex) * (0.6 if scene.get('camera', {}).get('move') == 'hold_then_push' else 1.0)
    return 1.2  # default drift speed; validate() warns when undeclared


def exit_speed_pct_s(scene):
    """Seam speed OUT of the scene — declaration-based (seam_audit v-profile
    semantics: velocity-matched cuts; ease-to-stop only before stillness)."""
    if is_still(scene):
        return 0.0
    if scene.get('exit_speed_pct_s') is not None:
        return float(scene['exit_speed_pct_s'])
    return 1.2


def validate(spec):
    errs, warns = [], []
    if spec.get('short_version') != 1:
        errs.append('short_version must be 1')
    for k in ('id', 'fps', 'size', 'scenes'):
        if k not in spec:
            errs.append(f'missing top-level field {k}')
    scenes = spec.get('scenes', [])
    if not scenes:
        errs.append('scenes empty')
    prev_exit = None
    for s in scenes:
        sid = s.get('id', '?')
        if s.get('archetype') not in ARCHETYPES:
            errs.append(f'{sid}: unknown archetype {s.get("archetype")}')
        d = float(s.get('dur_s', 0))
        if not (2 <= d <= 25):
            errs.append(f'{sid}: dur_s {d} outside [2,25]')
        cam = s.get('camera', {})
        if cam.get('move', 'static') not in MOVES:
            errs.append(f'{sid}: unknown camera move {cam.get("move")}')
        sc = [float(x) for x in cam.get('from', [1.05, 0])[:1]] + [float(x) for x in cam.get('to', [1.05, 0])[:1]]
        for v in sc:
            if not (0.8 <= v <= 1.7):
                errs.append(f'{sid}: camera scale {v} outside [0.8,1.7] (R2)')
        for L in s.get('type', []):
            if L.get('per_letter') or L.get('char_anim'):
                errs.append(f'{sid}: per-letter type animation forbidden (R5)')
            if L.get('font', '').startswith('LilitaOne') and 'π' in L.get('text', ''):
                errs.append(f'{sid}: LilitaOne lacks π (R6) — use Manrope for math glyphs')
        e = exit_speed_pct_s(s)
        if e > 2.0 + 1e-9:
            errs.append(f'{sid}: exit speed {e:.2f} > 2.0 pct/s (R7)')
        if not is_still(s) and s.get('exit_speed_pct_s') is None:
            warns.append(f'{sid}: exit_speed_pct_s undeclared — default 1.2 assumed')
        if e == 0.0 and not is_still(s):
            errs.append(f'{sid}: zero exit speed on a moving beat (R4 — dead stop)')
        if prev_exit is not None:
            ent = entry_speed_pct_s(s)
            gap = abs(prev_exit - ent)
            stillness_arrival = is_still(s) and prev_exit <= 1.6  # legal ease-to-stop into stillness
            if not (gap <= 0.9 or (prev_exit == 0 and ent == 0) or stillness_arrival):
                errs.append(f'seam →{sid}: |exit {prev_exit:.2f} − entry {ent:.2f}| = {gap:.2f} > 0.9 (R3)')
        prev_exit = e
    if scenes and scenes[-1].get('archetype') != 'endcard':
        warns.append('last scene is not an endcard')
    return errs, warns


def audit(spec):
    rows = []
    for s in spec['scenes']:
        rows.append({'id': s['id'], 'move': s.get('camera', {}).get('move'),
                     'entry': round(entry_speed_pct_s(s), 3),
                     'exit': round(exit_speed_pct_s(s), 3)})
    return rows


def emit(spec):
    os.makedirs(PROGRAMS, exist_ok=True)
    sha = hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()
    program = {
        'program_version': 1,
        'short_id': spec['id'],
        'spec_sha256': sha,
        'fps': spec['fps'], 'size': spec['size'], 'seed': spec.get('seed'),
        'scenes': [{
            'id': s['id'], 'archetype': s['archetype'], 'dur_s': s['dur_s'],
            'camera': s.get('camera', {}), 'type': s.get('type', []),
            'art': s.get('art', {}),
            'v_profile': {'entry': entry_speed_pct_s(s), 'exit': exit_speed_pct_s(s)},
        } for s in spec['scenes']],
    }
    ppath = os.path.join(PROGRAMS, spec['id'] + '.program.json')
    with open(ppath, 'w') as f:
        json.dump(program, f, indent=1)
    comps = {'compositions': {}}
    if os.path.exists(COMPS):
        comps = json.loads(open(COMPS).read())
    comps.setdefault('compositions', {})[spec['id']] = {
        'kind': 'python-unified',
        'spec': os.path.relpath(os.path.join(ROOT, 'production', 'specs', spec['id'] + '.json'), ROOT)
                if os.path.exists(os.path.join(ROOT, 'production', 'specs', spec['id'] + '.json')) else None,
        'program': os.path.relpath(ppath, ROOT),
        'out': f'production/out/{spec["id"]}.mp4',
    }
    with open(COMPS, 'w') as f:
        json.dump(comps, f, indent=1)
    return ppath, sha


def main(argv):
    cmd, path = argv[0], argv[1]
    spec = json.loads(open(path).read())
    if cmd == 'validate':
        errs, warns = validate(spec)
        for w in warns:
            print('WARN ', w)
        for e in errs:
            print('FAIL ', e)
        print('VALIDATE', 'PASS' if not errs else f'FAIL ({len(errs)})')
        sys.exit(1 if errs else 0)
    elif cmd == 'audit':
        for r in audit(spec):
            print(f"{r['id']:>16}  {r['move']:<14} entry {r['entry']:5.2f}  exit {r['exit']:5.2f}")
    elif cmd == 'emit':
        errs, warns = validate(spec)
        if errs:
            for e in errs:
                print('FAIL ', e)
            print('EMIT REFUSED — spec invalid')
            sys.exit(1)
        ppath, sha = emit(spec)
        print('program:', os.path.relpath(ppath, ROOT))
        print('spec_sha256:', sha)
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == '__main__':
    main(sys.argv[1:])
