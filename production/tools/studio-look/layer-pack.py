#!/usr/bin/env python3
"""layer-pack.py — wrap a PNG sequence/still into a LAYER PACKET (STUDIO-LOOK contract §2.2).
Computes output_sha256 (sha256 over frame bytes in order), fills size/frames from the images.
Build twice -> identical layer.json (acceptance: same inputs -> identical output_sha256).
usage: python3 layer-pack.py --frames 'frames/%05d.png' --id my-layer --producer manim-science-kit \
       --out layer.json [--kind png-sequence] [--fps 30] [--n 96] [--anchor 800 450] [--alpha straight]
       [--inputs-sha256 HASH] [--base DIR]"""
import argparse, hashlib, json, os, sys
from PIL import Image

a = argparse.ArgumentParser()
a.add_argument('--frames', required=True)
a.add_argument('--id', required=True)
a.add_argument('--producer', required=True)
a.add_argument('--out', required=True)
a.add_argument('--kind', default='png-sequence')
a.add_argument('--fps', type=float, default=30)
a.add_argument('--n', type=int, default=None, help='frame count (auto-probed if omitted)')
a.add_argument('--anchor', nargs=2, type=int, default=None)
a.add_argument('--alpha', default='straight', choices=['straight', 'premultiplied'])
a.add_argument('--safe-px', type=int, default=4)
a.add_argument('--inputs-sha256', default=None)
a.add_argument('--base', default='.')
a.add_argument('--version', default='')
ar = a.parse_args()

def probe(base, pattern, kind):
    if kind == 'png-still':
        return [os.path.join(base, pattern)]
    out, i = [], 0
    while True:
        try:
            name = pattern % i
        except TypeError:
            sys.exit(f'pattern {pattern!r} has no %d placeholder')
        f = os.path.join(base, name)
        if not os.path.exists(f):
            if i == 0: sys.exit(f'no frames matching {pattern} in {base}')
            return out
        out.append(f); i += 1

frames = probe(ar.base, ar.frames, ar.kind)
if ar.n is not None:
    frames = frames[:ar.n]
size = Image.open(frames[0]).size
h = hashlib.sha256()
for f in frames:
    with open(f, 'rb') as fp:
        h.update(fp.read())
out_sha = h.hexdigest()
anchor = ar.anchor or [size[0] // 2, size[1] // 2]
packet = {
    'layer_version': 1,
    'id': ar.id,
    'producer': ar.producer,
    'producer_version': ar.version,
    'kind': ar.kind,
    'pattern': ar.frames,
    'fps': ar.fps,
    'frames': len(frames),
    'size': list(size),
    'alpha': ar.alpha,
    'anchor_px': anchor,
    'safe_px': ar.safe_px,
    'bg_removed': True,
    'inputs_sha256': ar.inputs_sha256 or '<hash of the scene source + parameters + seed>',
    'output_sha256': out_sha,
}
with open(ar.out, 'w') as fp:
    json.dump(packet, fp, indent=1)
    fp.write('\n')
print(f'wrote {ar.out}: {len(frames)} frames {size[0]}x{size[1]} output_sha256 {out_sha}')
