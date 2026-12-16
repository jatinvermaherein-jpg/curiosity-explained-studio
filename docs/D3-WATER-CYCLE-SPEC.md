# D3 WATER-CYCLE SPEC — Curiosity Explained Studio
**Demo:** D3 (Stage 6) — "Scientific phenomenon: continuous natural process (fluids/particles/cause-effect)".
**Subject (user-chosen 2026-12-15):** THE WATER CYCLE — **ultra detailed** (user's quality bar).
**Owner:** Arena (build + acceptance). Status authority: this file + `docs/VALIDATION-REGISTER.md`.

## 1. Concept
A Victorian field-journal page carrying a full landscape cross-section: **sea (right) → coastal plain → hills → mountains (left)**, with the hydrologic cycle in continuous, coupled motion: sun drives evaporation off the sea; vapor plumes rise and drift; wind streaks carry them upslope; an orographic cloud bank forms and breathes over the peaks; rain falls on the foothills; snow glitters and melts on the summits; a river flows back to the sea; groundwater seeps through the cross-section. Everything is a pure function of ONE master clock T(t) + deterministic seeded fields (no Math.random anywhere).

## 2. Hard constraints (all binding)
- 2.5D portrait **1080×1920, 450 frames @ 30 fps** (15 s loop-friendly), consistent with D1/D2 + the MK-5b chain.
- **Every animated part = pure function of T(t)** (plus fixed per-part seeds/constants). Determinism law: same code → same sha.
- Art direction: PAPER `#F5EAD4` · INK `#302B26` · RED `#AD4032` (ONE emphasis — the sun) · SAGE `#566C5B` (land) · **marine teal for all water/flow/depth** (style law). Engraved-contour + watercolour wash look. No primitive shape beside a detailed surface without texture work (ART-STYLE §4 spirit).
- Visual standard = **cinematic rev-2 system** (D2 register §L): material gradients, cast shadows (sun up-right → shadows down-left), depth-of-field on page edges, split-tone grade, vignette 0.30, deterministic LCG grain (module-cached tile).
- Camera = ADR-0016 primitives only (dolly/orbit/zoom via camera keys + smooth interpolation). Whole-plate beats hold d≈6+ (D2 framing law visible_w ≈ 2·d·tan(fov/2)·0.5625).
- Kernel additions need demonstrated need — **this demo IS the need** (D3 class = particles/fluids). New kernel = `production/kits/water-cycle-kit/src/kernel/hydro-kernel.ts` ONLY (pure fns + tests); no changes to mech-kernel/render-kernel.
- Zero-spend; no paid compute; one Remotion render per bash call; verify pixels by probes, not eyeballs alone.

## 3. Animated parts register (≥15 required — 18 planned)
| # | Part | Motion law (all pure in T + seed) |
|---|------|-----------|
| 1 | Sun disc + halo | slow halo breathe, RED emphasis disc |
| 2 | Sun rays (8–12) | length shimmer, slow rotation phase |
| 3 | Sea swell | sine-sum waveY(x,T), 3 harmonics |
| 4 | Sea foam lines | phase-marching foam crests |
| 5 | Evaporation plumes (≈24 particles) | seeded rise + drift + fade (evapParticle) |
| 6 | Heat shimmer band | refraction wiggle over the sea horizon |
| 7 | Wind streaks (≈7) | phase-marching flow dashes across the sky |
| 8 | Cloud bank (orographic, 6 puffs) | slow drift + breathe + grow with cycle phase |
| 9 | Rain streaks (≈26) | seeded fall with wind tilt (rainStreak), looping |
| 10 | Snow glitter (≈14 points on peaks) | twinkle alpha, seeded |
| 11 | Melt trickle (≈10 droplets) | seeded slide down the snowline |
| 12 | River body | animated flow shading (flowDash phase) |
| 13 | River flow dashes | marching dashes along the river spline |
| 14 | Groundwater seepage dots | dotted sub-surface path, phase-marching |
| 15 | Terrain cast shadows | slow-parallax shadow under relief |
| 16 | Cloud shadow patches | drifting soft shadows over the land |
| 17 | Tide line on the beach | swash advance/recede (sine in T) |
| 18 | Mist band at the shore | slow alpha breathe |
All parts registered in `PARTS_REGISTER` with θ-equivalent = T-fn + coupling entries (D2 discipline).

## 4. Camera keys (ADR-0016; 5 beats)
- f0–f60: **establish** — whole cross-section, slight high angle (d≈6.4).
- f60–f170: **push toward the sea** — evaporation plumes hero (d≈3.4, target the sea).
- f170–f280: **truck left + rise** — follow the wind band to the orographic cloud (d≈4.2).
- f280–f370: **push to the rain/snow line** — rain over foothills + peaks (d≈3.2).
- f370–f450: **pull back** — full cycle revealed again (d≈6.4), loop-ready end pose ≈ start pose.

## 5. Acceptance battery (runs against final render, spec §5)
1. parts ≥15 ALL pure fns of T (pose-snapshot determinism per part at T=0.25/0.5/0.75).
2. kernel tests green (hydro-kernel.test.mjs ≥20 assertions incl. purity + determinism + bounds).
3. depth-order audit (exact-geometry, D2 rev-C method) — 0 FAIL, declared ties justified.
4. f225 = whole cross-section readable (rain + river + plumes all in frame).
5. determinism: fresh full render ×2 → identical sha256.
6. f0 128px thumbnail readable + zero colour leaks (palette probe).
7. peak RSS ≤ 600 MB.
8. MK-5b chain + tamper loud-reject (D2 §L method).
User visual review = final authority ("ultra detailed" bar).
