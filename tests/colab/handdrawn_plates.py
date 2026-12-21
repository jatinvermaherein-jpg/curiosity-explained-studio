#!/usr/bin/env python3
"""handdrawn_plates.py — Colab T4 bounded job (COLAB-RUNBOOK §2).
Generates 6 hand-drawn 2D-animation-cel style plates (SD1.5 txt2img, fixed seeds)
as FROZEN SOURCE ASSETS (ADR-0013: GPU produces inputs, never deliverable frames).

On-VM lessons baked in: the colab exec channel is one long-lived ipykernel process
(stale submodules poison imports after a pip install) and dies after 30s of output
silence. So: (1) purge the poisoned package families from sys.modules before import,
(2) heartbeat thread keeps the channel alive through quiet phases.

Writes /content/handdrawn/plate_NN.png + manifest.json with per-file sha256 (printed).
Deterministic parameters; GPU diffusion bytes are not hash-stable across runs —
provenance = model + seed + steps recorded in the manifest."""
import hashlib, json, os, sys, threading, time

OUT = '/content/handdrawn'
os.makedirs(OUT, exist_ok=True)
t0 = time.time()

def _hb():
    while True:
        print('HB t=%.0fs' % (time.time() - t0), flush=True)
        time.sleep(10)
threading.Thread(target=_hb, daemon=True).start()

# Purge poisoned package families left by earlier half-upgraded installs in this kernel.
for _m in list(sys.modules):
    if _m.split('.')[0] in {'diffusers', 'transformers', 'huggingface_hub', 'tokenizers',
                            'accelerate', 'safetensors', 'gradio'}:
        del sys.modules[_m]

import torch
import diffusers, transformers, huggingface_hub, tokenizers
print('versions: torch=%s diffusers=%s transformers=%s hub=%s tokenizers=%s' % (
    torch.__version__, diffusers.__version__, transformers.__version__,
    huggingface_hub.__version__, tokenizers.__version__), flush=True)
from diffusers import StableDiffusionPipeline

MODEL = 'stable-diffusion-v1-5/stable-diffusion-v1-5'
FALLBACK = 'runwayml/stable-diffusion-v1-5'
STYLE = ('hand-drawn 2D animation cel style, clean ink linework, flat watercolor washes, '
         'storybook illustration, soft paper texture, warm lamplight')
NEG = 'photo, photorealistic, 3d render, text, watermark, blurry, deformed'

PLATES = [
    ('plate_01_drawer',  'a wooden curiosity cabinet drawer sliding open, a glowing golden coin inside, dark museum room'),
    ('plate_02_spin',    'a golden coin spinning upright on a worn wooden desk, motion blur arc, close-up'),
    ('plate_03_wobble',  'a golden coin wobbling at an angle on a wooden desk, curved dashed motion lines, sound waves'),
    ('plate_04_spiral',  'a golden coin rolling in a tightening spiral path on a wooden desk, top-down view, red spiral line'),
    ('plate_05_silence', 'a golden coin perfectly still on a wooden desk, one large soft sound ring fading, quiet moment'),
    ('plate_06_seal',    'a red wax seal stamped on aged paper, dark cabinet drawer closing behind, endcard feeling'),
]

pipe = None
for repo in (MODEL, FALLBACK):
    try:
        pipe = StableDiffusionPipeline.from_pretrained(repo, torch_dtype=torch.float16, safety_checker=None)
        print('model loaded:', repo, flush=True)
        break
    except Exception as e:
        print('model load failed:', repo, repr(e)[:200], flush=True)
if pipe is None:
    raise SystemExit('FAIL LOUD: no model could be loaded')
pipe = pipe.to('cuda')

manifest = {'model': MODEL, 'steps': 25, 'guidance': 7.0, 'size': [512, 768],
            'host': 'colab-T4', 'started_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            'versions': {'torch': torch.__version__, 'diffusers': diffusers.__version__,
                         'transformers': transformers.__version__}}
for i, (name, scene) in enumerate(PLATES):
    seed = 20261221 + i
    g = torch.Generator(device='cuda').manual_seed(seed)
    img = pipe(scene + ', ' + STYLE, negative_prompt=NEG, num_inference_steps=25,
               guidance_scale=7.0, width=512, height=768, generator=g).images[0]
    p = os.path.join(OUT, name + '.png')
    img.save(p)
    h = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    manifest[name] = {'seed': seed, 'sha256': h, 'prompt': scene}
    print('PLATE', name, 'seed', seed, 'sha256', h, flush=True)

mp = os.path.join(OUT, 'manifest.json')
json.dump(manifest, open(mp, 'w'), indent=1)
mh = hashlib.sha256(open(mp, 'rb').read()).hexdigest()
print('MANIFEST sha256', mh, flush=True)
print('JOB wall_s %.1f' % (time.time() - t0), flush=True)
print('ARTIFACTS 6 plates + manifest in', OUT, flush=True)
