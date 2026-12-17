# A3 part 1 — gear-train + crank-slider test scene (Claude 1) · 2026-12-16
Deliverable: `production/kits/mechanism-kit/src/tests/scene-gearcrank.ts` (only production file touched). Verification lives outside production: `experiments/a3-gearcrank-verify/` (`verify.mjs`, `mutate.sh`, `render-sheet.mjs`, `golden-pose.sha256`).
Not merged anywhere; **Claude 2 motion review is still required before any merge to scene.ts.** Evidence labels: [Measured] ran · [Verified] read in code · [Proposed].

## What it is
One master crank angle θ drives: drive gear **G1 N20** (+ crank disc/pin on the same shaft) → **G2 N30** with compound **G2b N12** on its shaft → **G3 N24** → **G4 N18** (output, with a tick), and a crank-slider (r 0.16, l 0.55) with rod and piston in a cylinder. 10 animated parts (registry ids 01–10), 6 static, 16 drawn items, module 0.024. Kernel used: `gearAngle`, `gearTeeth`, `crankSliderPos` (+ `linkAngle` only inside the verifier as an independent cross-check). No kernel change, no new primitive.
Mesh phase: the kernel has no phase helper, so the scene exports `meshPhase(μ,Ni,Nj) = μ(1+Ni/Nj)+π−π/Nj` (derived; checked by the geometry test below).

## Acceptance results [Measured] — `node experiments/a3-gearcrank-verify/verify.mjs` → **21 passed, 0 failed**
- Kernel's own tests first: `mech-kernel.test.mjs` **36/36** (kernel compiled with esbuild instead of tsc → /tmp/mkbuild).
- **Coupling registry:** 10 entries, each pose fn has arity 1; scene source has no time/frame/random tokens and no top-level `let`; pose is independent of call order; every part equals its closed form from θ alone.
- **Kinematic laws:** ω ratios −20/30, −12/24, −24/18 and overall −0.4444 (finite difference, 1e-6); rod length = l to 8.9e-16 and equals kernel `linkAngle` end point; stroke = 2r; piston stays in cylinder (3 revolutions, 720 samples).
- **Geometry:** tooth interpenetration between each meshing pair = **0** over 3 θ-revolutions (2160 exact-polygon poses each); control: a half-tooth phase error is detected (overlap > 0.3 module). Generic clash test: no two parts with intersecting z-ranges overlap in plan view over 360 poses.
- **Depth audit (rev-C geometry copied, table swapped):** 48 poses, 1696 strict pairs painter-correct, 144 declared meshing-tie hits, 0 undeclared ties. Unlike D2's static table this audits pose-dependent shapes (rod, piston, pin, tick).
- **Pose snapshot:** 6 fixed θ → sha256 `4a266f8f…` golden stored in `golden-pose.sha256`; identical in a fresh process.
- **Verifier has teeth (`mutate.sh`):** 5 mutations all caught — stretching rod (θ not θ+π), half-tooth phase, crank disc under G1 in z, hidden module state, G3 ratio typo.
- Visual: `out/gearcrank-sheet.png` (6 crank angles, headless Chrome): teeth interleave, rod keeps length, piston in cylinder.

## Findings for Arena (read before touching scene.ts)
1. **[Measured + Verified] D2 rod length is not constant in the repo snapshot I have (`scene.ts` rev-2, lines 78–79, 348, 401–432).** `pistonX = G1.c.x − crankSliderPos(θ).x` mirrors the piston to the left but `pinAt = G1.c + r(cosθ, sinθ)` is not mirrored; the rod is drawn pin→piston, so its length varies **0.23 … 0.87** against ROD_L 0.55 (−58 %/+58 %), and the registry rod angle (`crankSliderPos(θ).rodAngle`) is for the wrong geometry. Correct convention (used in my scene, rod error 9e-16): evaluate the kernel at **θ+π**, pin = r(cosθ, sinθ), piston = −x(θ+π). You mentioned owner correction passes F1–F3 on D2 after my snapshot — if one already fixed this, ignore; otherwise it is a real defect that the 8/8 battery did not cover.
2. **[Proposed]** add `meshPhase` to the kernel (or an ADR note): every scene recomputes it by hand (`meshA` in scene.ts); a wrong phase is a silent half-tooth collision (0.57–0.80 module overlap, measured).
3. **[Proposed]** make `tools/depth-audit.mjs` take a table module (mine copies its geometry functions because the table is hard-coded) and audit multiple θ.
4. **Limit [Verified]:** kernel teeth are trapezoids, not involutes. I verified no interpenetration and phase correctness, **not** contact ratio, backlash or true rolling; fine for a visual mechanism, not a gear-design claim.
5. Camera in `drawGearCrank` is a simple front view for stills; it is not a 9:16 composition and does no depth cues. Motion quality is untested beyond stills — that is the Claude 2 review.

## Commit list (for Arena; I have no push rights)
`production/kits/mechanism-kit/src/tests/scene-gearcrank.ts` · `docs/reports/A3-GEARCRANK-REPORT-CLAUDE-1.md` · `docs/reports/A1-PIXIJS-BENCH-REPORT.md` · `experiments/pixi-bench/**` (no node_modules/out frames) · `experiments/a3-gearcrank-verify/**`.
