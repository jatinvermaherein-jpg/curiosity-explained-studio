#!/usr/bin/env python3
"""gen-spec v4.3 — GREENSCREEN/WHITE-KEY AGREEMENT REPAIR (user: 'resist the extra pics moving
here there on screen; make them combined 3d or 2.5d').

RULES (binding, agreed):
1. Every keyed element is PARKED at its composed position — entry = settle-in-place fade
   (<=0.4s). NO cross-frame travel except the ONE pizza-slice arrange (tread tile).
2. NO continuous sway/bob on dressing — the only bob = the hook chhuara (VISUAL-DESCRIPTION
   v1.0 explicitly allows it). Motion = camera parallax + story-caused micro-motion only.
3. Depth contrast = the 2.5D/3D combine: cards 0.2 · diagram mids 0.25-0.3 · dressing
   0.35-0.5 (authored inward — parallax pushes edge items out) · story FG 1.4-1.6.
   Settled arrange sets (tread tile, vessel swap stack) share one depth so they never drift.
4. Fewer actors: <=2 dressing props per beat, several beats get none.
5. KEEP (story-caused): droplet slides, nerve pulse travel, balloon/cells inflate in place,
   vessel cover-trick swaps in place, formula count-up in place, splash+ripple, tread arrange
   + tape-down, fish flop, GALAT stamp slam (tight), chhuara CTA cameo.
Beats/timing/captions/zooms/pans/transitions = unchanged from the approved v4 map.
"""
import json

B = []
def beat(tin, tout, cap, t1, t2, asset, bg, zoom, pan, tr, mascot, els,
         role1='poster', role2='editorial', tag=None):
    b = {"caption": cap, "weight": tout - tin, "asset": asset,
         "zoom": zoom, "pan": pan,
         "title_role": role1, "title2_role": role2,
         "title": t1, "title2": t2,
         "in": tin, "out": tout,
         "elements": els, "bg": bg, "mascot": mascot}
    if tr: b["transition"] = tr
    if tag: b["tag"] = tag
    B.append(b)

def park(asset, x, y, s, t=(0.03, 0.35), depth=0.4, rot=None, a=(0, 1), ts=None):
    """PARKED element: enters at its composed spot. No travel. No sway."""
    e = {"asset": asset, "from": [x, y, s], "to": [x, y, s if ts is None else ts],
         "t": list(t), "alpha": list(a), "depth": depth, "ease": "out"}
    if rot: e["rot"] = rot
    return e

def story(asset, fx, fy, fs, tx, ty, ts, t, depth=1.5, ease='linear', a=(0.9, 1), rot=None):
    """Story-CAUSED motion (droplet falls, pulse travels, fish flops)."""
    e = {"asset": asset, "from": [fx, fy, fs], "to": [tx, ty, ts],
         "t": list(t), "alpha": list(a), "depth": depth, "ease": ease}
    if rot: e["rot"] = rot
    return e

M = lambda x, y, h, row: {"x": x, "y": y, "h": h, "row": row}

# b1 HOOK -0.40-5.88 | frame-1 final composition + caused droplet slide (FG 1.6)
beat(-0.40, 5.88, "Nahate hi ungliyan — jaise khajoor pak gayi ho.",
     "Ungliyan.", "kyun sikdeti hain?", "BL-hook-finger", "BG-1",
     [1.0, 1.44], [0, 4], None, M(34, 648, 210, 7),
     [park("P-tape-1", 0.12, 0.16, 0.15, t=(0.03, 0.30), depth=0.35, rot=[7, 0]),
      park("P-chhuara-1-sh", 0.22, 0.48, 0.18, t=(0.03, 0.30), depth=0.45),
      story("SP-drop-tear", 0.62, 0.16, 0.055, 0.67, 0.54, 0.065, t=(0.15, 0.85), depth=1.6)],
     tag={"text": "twist end pe!", "x": 500, "y": 380, "angle": -4, "st": 1.2})

# b2 MYTH 5.88-10.24 | balloon-hand inflates IN PLACE + staged arrows + cells inflate
beat(5.88, 10.24, "Sab kehte hain: paani andar gaya, skin phool gayi.",
     "Myth.", "skin phool jaati.", "BL-myth", "BG-2",
     [1.36, 1.0], [0, -6], {"type": "zoom_through", "dur": 0.5}, M(34, 656, 210, 6),
     [park("SP-balloon-hand", 0.27, 0.41, 0.26, t=(0.10, 0.45), depth=0.4, ts=0.272),
      park("SP-arrow-1", 0.70, 0.30, 0.11, t=(0.12, 0.30), depth=0.3),
      park("SP-arrow-2", 0.72, 0.42, 0.11, t=(0.28, 0.46), depth=0.3),
      park("SP-arrow-3", 0.70, 0.54, 0.11, t=(0.44, 0.62), depth=0.3),
      park("SP-arrow-4", 0.72, 0.66, 0.11, t=(0.60, 0.78), depth=0.3),
      park("SP-cells", 0.60, 0.24, 0.19, t=(0.55, 0.90), depth=0.25, ts=0.202),
      park("card-macro-sh", 0.70, 0.29, 0.26, t=(0.03, 0.30), depth=0.2)])

# b2b KILL 10.24-11.30 | THE one stamp slam (tight) on the doodle
beat(10.24, 11.30, "Ji nahi.", "Galat.", "", "BL-myth", "BG-2",
     [1.0, 1.18], [2, -2], None, M(34, 652, 210, 8),
     [park("SP-balloon-hand", 0.28, 0.40, 0.272, t=(0.0, 0.05), a=(1, 1), depth=0.4),
      story("P-stamp-1", 0.60, 0.585, 0.13, 0.585, 0.58, 0.14, t=(0.0, 0.22),
            depth=0.5, ease='out', a=(1, 1), rot=[-14, 0])])

# b3 TRUTH-1 11.30-14.56 | nerve strip parked + CAUSED pulse travel
beat(11.30, 14.56, "Asli director — skin khud sikod jaati hai.",
     "Truth.", "nerves ka khel.", "BL-open", "BG-2",
     [1.0, 1.26], [-4, 2], None, M(500, 648, 210, 6),
     [park("SP-nerve", 0.15, 0.24, 0.46, t=(0.05, 0.35), depth=0.25),
      story("SP-pulse", 0.16, 0.235, 0.055, 0.70, 0.235, 0.055, t=(0.08, 0.85), depth=0.3, a=(1, 1)),
      park("SP-surface-1c", 0.72, 0.60, 0.30, t=(0.05, 0.35), depth=0.2),
      park("P-tape-1", 0.12, 0.17, 0.15, t=(0.03, 0.30), depth=0.35, rot=[7, 0])])

# b4 TRUTH-2 14.56-18.58 | traveling wipe + vessel 100->60% cover-trick swap (same depth)
beat(14.56, 18.58, "Andar se khinchav — wrinkle banti hai.",
     "Skin sikod.", "andar khinchti.", "BL-constrict", "BG-2",
     [1.30, 1.0], [4, -4], {"type": "slide", "dur": 0.35}, M(500, 656, 210, 6),
     [park("SP-vessel-1c", 0.42, 0.30, 0.34, t=(0.02, 0.06), a=(1, 1), depth=0.25),
      park("SP-vessel-2c", 0.42, 0.30, 0.34, t=(0.28, 0.38), depth=0.25),
      park("SP-vessel-3c", 0.42, 0.30, 0.34, t=(0.50, 0.60), depth=0.25),
      park("SP-vessel-4c", 0.42, 0.30, 0.34, t=(0.70, 0.80), depth=0.25),
      park("P-pin-1", 0.86, 0.11, 0.075, t=(0.03, 0.30), depth=0.4)])

# b5 TRUTH-3 nerves 18.58-22.68 | counterfactual: thin vessel + smooth surface (in place)
beat(18.58, 22.68, "Jiski nerves kat gayi — ungliyan nahi sikti.",
     "Nerves kati.", "wrinkle nahi.", "BL-canyon", "BG-2",
     [1.0, 1.30], [0, 5], None, M(500, 664, 210, 8),
     [park("SP-vessel-4c", 0.30, 0.30, 0.30, t=(0.05, 0.30), depth=0.25),
      park("SP-surface-1c", 0.66, 0.60, 0.30, t=(0.05, 0.30), depth=0.2),
      park("P-clip-1", 0.13, 0.19, 0.09, t=(0.03, 0.30), depth=0.4)])

# b6 DOCTOR 22.68-24.70
beat(22.68, 24.70, "Doctor isi se test lete hain.",
     "Doctor ka test.", "wahi nishani.", "BL-clipboard", "BG-4",
     [1.18, 1.0], [-3, 3], None, M(34, 648, 210, 6),
     [park("P-tape-1", 0.12, 0.18, 0.15, t=(0.03, 0.30), depth=0.35, rot=[7, 0]),
      park("card-macro-sh", 0.70, 0.28, 0.25, t=(0.03, 0.30), depth=0.2)])

# b7a GRIP 24.70-26.78 | THE one ink_bleed dissolve
beat(24.70, 26.78, "Reason ho sakta hai grip.",
     "Reason?", "grip ho sakta hai.", "BL-tread", "BG-2",
     [1.16, 1.0], [2, -2], {"type": "ink_bleed", "dur": 0.32}, M(34, 656, 210, 6),
     [park("P-clip-1", 0.13, 0.19, 0.09, t=(0.03, 0.30), depth=0.4)])

# b7b TREAD 26.78-31.04 | THE pizza-slice arrange (the one allowed slide+settle) + tape-down
beat(26.78, 31.04, "Tyre ke tread jaise — channels paani bahar phenkte hain.",
     "Tyre ke tread.", "jaise channels.", "BL-tread", "BG-2",
     [1.0, 1.32], [0, -6], None, M(34, 664, 210, 7),
     [story("card-tread-sh", 1.06, 0.28, 0.32, 0.42, 0.30, 0.26, t=(0.05, 0.50),
            depth=0.0, ease='out', a=(0.6, 1), rot=[8, 0]),
      park("P-tape-1", 0.30, 0.20, 0.13, t=(0.48, 0.68), depth=0.35, rot=[-7, 0]),
      story("SP-drop-blue", 0.86, 0.42, 0.06, 0.91, 0.62, 0.07, t=(0.15, 0.75), depth=1.4, a=(0.8, 1))])

# b8 STUDY 31.04-34.10
beat(31.04, 34.10, "Gili cheezein — wrinkled haathon se uthi.",
     "Study.", "gili cheezein.", "BL-marbles", "BG-4",
     [1.26, 1.0], [4, 0], None, M(500, 648, 210, 7),
     [park("card-marbles-sh", 0.27, 0.29, 0.25, t=(0.03, 0.30), depth=0.2),
      park("P-clip-1", 0.13, 0.20, 0.09, t=(0.03, 0.30), depth=0.4)])

# b9 FORMULA 34.10-35.66 | COUNT-UP 0->6->12 in place + caused splash
beat(34.10, 35.66, "Wrinkled haathon se barah percent tez.",
     "", "", "BL-marbles", "BG-4",
     [1.0, 1.16], [0, 3], None, M(500, 656, 210, 8),
     [park("SP-formula-0", 0.50, 0.235, 0.52, t=(0.03, 0.14), depth=0.15),
      park("SP-formula-6", 0.50, 0.235, 0.52, t=(0.30, 0.40), depth=0.15),
      park("SP-formula-12", 0.50, 0.235, 0.52, t=(0.52, 0.62), depth=0.15),
      park("SP-ripple-1", 0.50, 0.52, 0.30, t=(0.52, 0.66), depth=0.2, a=(0, 0.8)),
      park("SP-splash-col", 0.50, 0.455, 0.16, t=(0.52, 0.68), depth=0.3),
      park("P-tape-1", 0.12, 0.17, 0.15, t=(0.03, 0.30), depth=0.35, rot=[7, 0])])

# b10a TWIST 35.66-39.44 | slide_right LEFT + sand fail (scene static = the joke lands)
beat(35.66, 39.44, "Par hero mat bano — sukhi cheezon mein koi farak nahi.",
     "Twist.", "sukha = koi farak nahi.", "BL-sand", "BG-3",
     [1.0, 1.28], [-5, 2], {"type": "slide_right", "dur": 0.35}, M(500, 648, 210, 6),
     [park("card-sand-sh", 0.28, 0.28, 0.26, t=(0.03, 0.30), depth=0.2)],
     tag={"text": "hero mat bano!", "x": 480, "y": 400, "angle": -4, "st": 1.0})

# b10b MACHLI 39.44-42.26 | caused fish flop (rot only — it does not wander)
beat(39.44, 42.26, "Gili machli pakadne mein ho sakta hai fayda.",
     "Gili machli.", "pakadne mein fayda.", "BL-sand", "BG-3",
     [1.22, 1.0], [0, -4], None, M(500, 656, 210, 6),
     [story("SP-fish-2", 0.89, 0.41, 0.11, 0.89, 0.41, 0.11, t=(0.25, 0.65),
            depth=0.5, ease='out', a=(0, 1), rot=[-28, 12]),
      park("card-sand-sh", 0.68, 0.30, 0.25, t=(0.03, 0.30), depth=0.2)])

# b11 CTA 42.26-45.80 | inverse zoom bookend + bell + 1s chhuara cameo (doc allows)
beat(42.26, 45.80, "Channel thame raho — warna haath se fisal jayega.",
     "Subscribe.", "warna fisal jayega.", "BL-cta-glass", "BG-1",
     [1.0, 1.28], [3, -3], {"type": "zoom_through", "dur": 0.5}, M(500, 652, 210, 8),
     [park("P-bell-1", 0.17, 0.81, 0.09, t=(0.03, 0.30), depth=0.45),
      park("P-chhuara-1-sh", 0.20, 0.52, 0.16, t=(0.35, 0.65), depth=0.45)])

# b12 CLOSER comment 45.80-51.18
beat(45.80, 51.18, "Tumhari ungliyan kitni der mein sikdeti hain?",
     "Comment mein batao.", "kitni der mein sikti?", "BL-canyon", "BG-1",
     [1.38, 1.0], [0, 5], None, M(34, 648, 210, 6),
     [park("card-macro-sh", 0.28, 0.30, 0.26, t=(0.03, 0.30), depth=0.2)],
     tag={"text": "sach sach!", "x": 500, "y": 395, "angle": -4, "st": 0.8})

# b13 CLOSER final 51.18-53.88 | loop-close + seal + last droplet fall (caused)
beat(51.18, 53.88, "Yeh chhoti si wrinkle, badi si grip.",
     "Chhoti si wrinkle.", "badi si grip.", "BL-hook-finger", "BG-1",
     [1.0, 1.22], [-3, 0], None, M(34, 656, 210, 7),
     [park("P-tape-1", 0.12, 0.18, 0.15, t=(0.03, 0.30), depth=0.35, rot=[7, 0]),
      park("P-seal-1", 0.78, 0.60, 0.11, t=(0.03, 0.30), depth=0.4),
      story("SP-drop-tear", 0.525, 0.55, 0.05, 0.53, 0.76, 0.055, t=(0.2, 0.85), depth=1.6)])

spec = {
    "title": "Ungliyan kyun sikdeti hain?",
    "style": "circle",
    "size": [1080, 1920],
    "assets_dir": "artwork",
    "fx_seed": 7,
    "tail": 0,
    "foley": [{"t": 11.30, "gain": 0.10}, {"t": 24.70, "gain": 0.06},
              {"t": 34.10, "gain": 0.08}, {"t": 43.01, "gain": 0.50, "len": 0.22},
              {"t": 51.18, "gain": 0.10}],
    "beats": B,
}
import os, sys, hashlib, subprocess, datetime
# MK-8 (2026-12-16): --out override + provenance stamps (ADR-0014 spec provenance)
argv = sys.argv[1:]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build-spec.json")
if '--out' in argv:
    out = os.path.abspath(argv[argv.index('--out') + 1])
body = json.dumps(spec, sort_keys=True, ensure_ascii=False)
def _sha(b): return hashlib.sha256(b).hexdigest()
try:
    git_rev = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True, timeout=10).stdout.strip()
except Exception:
    git_rev = 'unknown'
spec['_provenance'] = {
    'generator': 'gen-spec v4.3',
    'generated': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
    'gitRev': git_rev,
    'scriptSha256': _sha(open(__file__, 'rb').read()),
    'specSha256': _sha(body.encode()),
    'beats': len(B),
    'stamped': True,
}
os.makedirs(os.path.dirname(out), exist_ok=True) if os.path.dirname(out) else None
json.dump(spec, open(out, 'w'), indent=1, ensure_ascii=False)
print(f"spec v4.3 written: {len(B)} beats, span {B[0]['in']}..{B[-1]['out']} -> {out}")
print(f"provenance: git={git_rev} specSha256={spec['_provenance']['specSha256'][:16]}... scriptSha256={spec['_provenance']['scriptSha256'][:16]}...")
