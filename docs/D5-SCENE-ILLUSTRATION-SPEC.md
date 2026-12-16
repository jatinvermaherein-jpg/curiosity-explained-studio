# D5 — SCENE ↔ ILLUSTRATION TRANSFORMATION · TECHNICAL SPEC (Stage 6)

_Status: AUTHORIZED 2026-12-16. Owner: Arena. Dev home: `production/kits/journal-kit/`. Engine: Remotion 4.0.537 + canvas-2D. Demo = "How the Mill Works" (Curiosity Explained explainer in one shot)._

## 1. Creative objective
A **convincing two-way transition** between a physical animated scene (the water-wheel mill: wheel turning, water flowing, grain pouring, millstone + gears working) and a **flat Victorian explanatory illustration** (engraved diagram: hatched water, marching flow arrows, rotation arrow, ≤3-word labels, decorative border) — and back. The transformation must preserve **spatial + visual continuity**: the same objects stay in the same places; only depth, colour, stroke and motion state change. Never a cut, never a crossfade of two different pictures.

## 2. The λ transform (core technical object)
`λ(T) ∈ [0,1]` — 0 = physical scene, 1 = flat illustration. Pure f(T), cosine-smoothed keys:
| Frames | λ | Beat |
|---|---|---|
| 0–90 | 0 | Physical: mechanism works (wheel, water, grain, stones, gears) |
| 90–210 | 0→1 | **Flatten**: parallax collapses (par_eff = par·(1−λ)), colour washes to two-tone, contours thicken, motion amplitude → 0, border + labels draw in |
| 210–270 | 1 | Illustration: printed stillness + diagram life (flow arrows march, rotation arrow) |
| 270–390 | 1→0 | **Re-animate**: reverse — the page comes alive again |
| 390–450 | 0 | Physical close (camera pull-back) |

λ-driven channels (all pure): layer parallax factor · fill colour mix (physical ↔ ink/wash two-tone) · contour stroke width (2.5→5) · motion amplitude (physical motion ×(1−λ)) · border opacity · label opacity · diagram arrows opacity · water = teal fill+ticks ↔ paper+hatch+arrows.

## 3. Scene objects (continuity set — never teleports)
Backdrop hills+clouds (par 0.30) · mill house + chimney (0.60) · **water wheel** (0.60) · flume channel (0.60) · window: millstone + gears (0.60) · hopper + grain stream (0.60) · river band (0.80) · foreground reeds (1.10) · diagram overlay (screen-space, λ-gated).

## 4. Animated parts register (≥14, pure f(T)+seeded)
1 wheel rotate (θ = 2π·3T, amplitude ×(1−λ)) · 2 river flow ticks march · 3 grain-pour stream (falling grains, ×(1−λ)) · 4 millstone spin (window) · 5 gear spin · 6 water splash ticks at wheel · 7 grass sway · 8 chimney smoke · 9 clouds drift (backdrop) · 10 **flow arrows march** (λ) · 11 **rotation direction arrow** (λ, RED) · 12 label write-on (λ) · 13 border draw-on (λ) · 14 hatch shimmer in water (λ).

## 5. Art direction
Vintage Scrapbook / Victorian Field-Journal. Physical palette: PAPER `#F5EAD4` · INK `#302B26` · SAGE `#566C5B` · teal water `#2E6B73`/`#24565E` · wood `#6B4A38`. Illustration palette: paper + ink two-tone washes (`#C9BFA8`), ONE emphasis = **RED `#AD4032`** on the diagram arrows ONLY. Labels ≤3 words, letters/spaces only (`water flow` · `wheel axle` · `millstone` · `grain hopper`). Engraved contours everywhere. Grade: sat 1.07 + unsharp 5:5:0.7, crf17 (kit family recipe).

## 6. Acceptance battery (→ VALIDATION-REGISTER §P)
1. **P1 λ discipline:** saturation/ink measures at f0/225/450 → physical/illustration/physical states (sat ratio f0:f225 ≥ 1.3; border+labels present at f225 only).
2. **P2 spatial continuity:** wheel-centroid positions sampled every 15f across f90–f270: max frame-to-frame jump ≤ 8px (no teleporting through the transform).
3. **P3 printed stillness + diagram life:** motion-energy (frame-diff) in wheel region: f30–f34 ≫ f225–f229 (≥5×) WHILE arrow-region diff at f225–f229 > 0 (diagram moves while scene is still).
4. **P4 illustration legibility:** at f225 — paper coverage > 65%, border rectangle pixels present, label ink counts > thresholds.
5. **P5 determinism:** full render ×2 → identical sha256.
6. **P6 RSS:** wrapper peak ≤ 600 MB (monitor method) + tree figure recorded.
7. **P7 MK-5b chain + tamper loud-reject.**
8. **P8 contact sheet** at f030/150/225/330/430 + **owner verdict** (the only acceptance).

## 7. Pipeline
`journal-kit/src/JournalDemo.tsx` → Remotion (serial renders — parallel crashes bundler) → ffmpeg grade → segments → emit-sidecar(manifest `d5-manifest.json`) → assemble → audio-verify → battery (`tools/d5-battery.py`) → sheet (`tools/d5-sheet.py`).
