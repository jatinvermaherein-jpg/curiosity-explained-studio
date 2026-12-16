# D4 — SPATIAL ENVIRONMENT ANIMATION · TECHNICAL SPEC (Stage 6)

_Status: AUTHORIZED 2026-12-16 (owner continuation directive). Owner: Arena. Dev home: `production/kits/valley-kit/`. Engine: Remotion 4.0.537 + canvas-2D compositor (D3 pattern). No new kernel primitives (ADR-0016 + ADR-0021 only) — projection = P1 `project()`-class math, occlusion = P5 painter's order; scene-local pure fns only._

## 1. Creative objective
"**The Valley Traverse**" — the camera travels THROUGH a living river valley from the mountains to the sea mouth: perspective that means something, layered depth with real occlusion (objects pass in front of each other as the camera moves), environmental machinery in motion (water mill + windmill + boat + waterfall), cause-and-effect visible (water wheel turns → mill works; boat travels the river; wind drives clouds, smoke, sway). Reads as a Victorian field-journal landscape that came alive — NOT a static plate with zooms.

## 2. Scene (world layout, world-x from −6 mountains to +6 sea)
| Layer | Parallax | Content |
|---|---|---|
| Sky (far) | 0.15 | sun + halo (RED emphasis), drifting engraved clouds, 2 bird flights |
| Mountains | 0.30 | snow-capped peaks, **waterfall** (flow ticks + mist puffs) |
| Hills (mid) | 0.55 | cottage + chimney **smoke puffs**, **windmill with rotating sails**, tree clusters |
| River band | 0.75 | flowing water (marching flow lines), **water wheel** at the mill (rotating + splash ticks), **boat** (travels + bobs + flag flutter), stone **bridge arch** (occlusion anchor) |
| Foreground | 1.15 | reeds/grass (sway), rocks, passing near-trees that sweep across mid layers |

## 3. Animated parts register (≥14, all pure f(T)+seeded — no Math.random)
1 sun halo breathe · 2 clouds drift · 3 birds flap+traverse · 4 waterfall flow ticks · 5 mist puffs (rise+fade) · 6 smoke puffs (rise+fade) · 7 windmill sails rotate (master θ) · 8 water wheel rotate + splash · 9 river flow lines march · 10 boat travel + bob · 11 boat flag flutter · 12 tree sway · 13 reed/grass sway · 14 cloud-shadow patches drift.

## 4. Camera choreography (450f @30, 1080×1920)
| Frames | Beat | Spatial meaning |
|---|---|---|
| 0–60 | **Establish** — high wide view, whole valley (thumbnail law: complete scene at f0) | world scale set |
| 60–150 | **Descend + truck right** along the valley | parallax opens; windmill + cottage pass at different rates |
| 150–250 | **Approach mill & bridge** — boat passes UNDER THE BRIDGE | near-occlusion event (bridge covers boat) |
| 250–350 | **Downriver run** — foreground reeds/rocks sweep across mid layers | foreground occlusion beats |
| 350–450 | **Sea-mouth wide reveal** — river meets the sea; pull back | end-plate composition |

## 5. Acceptance battery (evidence → VALIDATION-REGISTER §N)
1. parts ≥14, all pure f(T)+seeded (pose-snapshot determinism at T=0.25/0.5/0.75).
2. **Occlusion proofs (pixel probes):** (a) bridge pixels cover boat pixels at f200±10 · (b) foreground reed pixels cover river-band pixels at f300±10 · (c) cottage occludes hill band at f100±10.
3. **Perspective/parallax probe (pixel-measured):** displacement ratio of two STATIC features (sun par 0.15 vs cottage par 0.55) between f250→f350 matches the camera-model prediction (±15%); centroid-vs-model positions within ±25px. (Earlier probe pairs f60→f100/f0→f30 rejected: sun edge-clipped / displacement too small.)
4. f0 128px thumbnail readable + zero palette leaks (PAPER/INK/RED/SAGE/teal probe).
5. determinism: full render ×2 → identical sha256.
6. peak RSS ≤ 600 MB (monitor.sh tree sampler).
7. MK-5b chain + tamper loud-reject (segmented render → emit-sidecar → assemble).
8. Visual sheet at beats f030/120/200/300/420 + owner review (quality law: genuine motion, never slideshow).
Art direction: PAPER `#F5EAD4` · INK `#302B26` · RED `#AD4032` (sun only) · SAGE `#566C5B` · marine teal water (ART-STYLE law); engraved contours + washes; grade sat 1.07 + unsharp (D2/D3 recipe). Deterministic seeded grain.

## 6. Pipeline (proven chain)
`valley-kit/src/ValleyDemo.tsx` (canvas-2D, state = f(frame)) → Remotion render (2× determinism) → ffmpeg grade → segmented render → MK-5b (`emit-sidecar.mjs` [manifest][kit] args) → `assemble.py` → `audio-verify.py`. Kit manifest `valley-manifest.json` (scene sha identity).
