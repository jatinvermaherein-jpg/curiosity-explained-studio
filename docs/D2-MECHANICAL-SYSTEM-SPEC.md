# D2 — MECHANICAL SYSTEM (2.5D) · TECHNICAL SPEC

_Status: SPEC DRAFT 2026-12-14 (Stage 5 second half; direction ADR-0018 = 2.5D lane). Kernel expansion = ADR-0021 (reported before implementation). Dev home: `production/kits/mechanism-kit/` (new isolated kit; D1 kit untouched)._

## 1. Scene (what the demo shows)
A Victorian brass-and-mahogany mechanism on a field-journal page: a **gear train** drives a **crank-slider piston**; a **flywheel** steadies the stroke; a **lever + rigid links** relay the motion to a **dial gauge** with a needle. The camera approaches, orbits the mechanism, and settles on the dial as the needle reads steady — "the machine IS the explanation".

## 2. Parts (≥15, every one coupled to ONE master crank angle θ(t))
| # | Part | Motion law |
|---|------|-----------|
| 1–4 | Gear train: drive gear + 3 driven gears (different N) | `gearAngle` chain (tooth-phase coupled) |
| 5 | Crank wheel | = θ(t) |
| 6 | Connecting rod | `crankSliderPos` orientation |
| 7 | Piston | `crankSliderPos` x(θ) |
| 8 | Flywheel | = θ(t) (coupled rotation, allowed) |
| 9 | Lever | `linkAngle` from piston-side crank |
| 10–11 | Rigid links (2-bar) | `linkAngle` chain |
| 12 | Dial face (static part of scene, needle counts) | — |
| 13 | Dial needle | `dialNeedle` |
| 14 | Governor belt/secondary wheel | `gearAngle` off flywheel |
| 15 | Escapement/anchor indicator | `linkAngle` |
**Invariant (tested):** every animated quantity is a pure function of θ(t); a unit test asserts zero independent parameters.

## 3. Timeline (30 fps, 1080×1920, 450 frames = 15 s)
| Frames | Beat |
|---|---|
| 0–60 | Hero: full mechanism settled (thumbnail law). |
| 60–150 | Camera approach; θ ramps up smoothly (motion never fully stops). |
| 150–300 | Steady operation; camera orbits the gear train → piston. |
| 300–400 | Camera settles on the dial; needle reads steady. |
| 400–450 | Hold with residual motion (flywheel). |

## 4. Acceptance battery (evidence → VALIDATION-REGISTER §L)
1. ≥15 animated parts (counted in scene registry).
2. **Coupling audit:** sampled traces of every part reduce to θ(t) (test + rendered check).
3. Depth-order audit clean (painter's order vs occlusion ground truth on sampled frames).
4. Readability: frame at f200 shows the whole mechanism (user visual review).
5. Determinism: double-render sha256-identical.
6. Frame-0 thumbnail + no leaks (same laws as D1).
7. Memory ≤ sandbox ceiling [Measured].
8. MK-5b chain on assembled output + tamper loud-reject.

## 5. Kernel additions (ADR-0021): `gearAngle`, `gearTeeth`, `crankSliderPos`, `linkAngle`, `dialNeedle` — pure, tested, rendered through the existing six primitives. No IK/springs/particles/path-following/spec-v3.
