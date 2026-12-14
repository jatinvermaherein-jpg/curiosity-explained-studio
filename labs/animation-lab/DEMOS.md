# D1–D5 DEMONSTRATION SPECIFICATIONS (approved slate — kickoff §5)
Each demo proves a risk class of "genuine animation". All renders 1080×1920@30 (or 16:9 board with vertical crop), ≥8 s, VO-free (lab renders are silent or foley-only). Package requirements: `README.md` (this list) per demo folder.

## D1 — Antique book (Stage 5) — *the reference quality bar*
**Choreography (continuous physical scene, no crossfades):**
1. Antique book rests on a wooden table in a complete dressed environment.
2. Camera approaches with perspective-correct movement (projection camera).
3. Cover opens around its spine (hinge rig; soft shadow under the opening cover).
4. Individual pages visible; pages lift, bend, curl and turn — believable curvature, shadow, and timing (~0.5–0.9 s/turn, soft-in/out [Estimated]).
5. Camera follows the turning page.
6. Camera aligns with the selected page; the page fills the screen.
7. The perspective transition completes (corner-pin/homography flatten) into a full-screen readable illustration.
8. The illustration begins to animate (handoff to D5-style content).
**Primitives required:** hinge/pivot · strip-mesh page curl (+ shading + contact shadow) · projection camera · corner-pin morph · springs/motion curves · Asset Foundry v1 (book, table, page art as parts).
**Success criteria:** continuous scene; physically coupled motion; flatten lands pixel-sharp; RAM < 1.2 GB peak process; render ≤ 3× realtime [targets, Measured at completion]; ≥3 reusable components registered.
**Retires:** the entire 2.5D physical-scene risk class (the proposal's central claim).

## D2 — Mechanical system (Stage 5)
**Content:** a mechanism of coupled parts — e.g. gear train + crank-slider piston + flywheel + dial gauge + lever — operating together in the Victorian register (atlas/field-journal identity core).
**Primitives:** gear trains (tooth-phase coupling) · crank-slider · linkages · pivot rigs · dial/needle · path-following.
**Success criteria:** ≥15 animated parts; every part's motion physically coupled (no independent spins); depth-order audit clean (anatomy discipline); mechanism readable at first glance (the machine IS the explanation).
**Retires:** mechanical-interaction risk class (D2 feeds "how machines work" content).

## D3 — Scientific phenomenon (Stage 6)
**Content:** one continuous natural process — e.g. ink-in-water diffusion, rain→runoff→wrinkly-finger cause-effect, or convection cell — developing over time with particles/fluids/deformation.
**Primitives:** particles · verlet cloth/paper or layered fluid approximations · deformation · cause→effect chaining.
**Success criteria:** 60 s+ of continuous motion without full stops (MOTION.md metric); no visible loop seams; organic motion quality judged against natural reference; deterministic re-render identical.
**Retires:** non-rigid phenomena risk class.

## D4 — Spatial environment (Stage 6)
**Content:** a complete Victorian-era environment (e.g. study/workshop or trench-map crossing for history) with perspective, depth layers, occlusion, and a camera traveling THROUGH the world (not zooming on a flat plate).
**Primitives:** projection camera · occlusion masks · layered environment assembly (anatomy/anidoodle/skia-board or Remotion diorama).
**Success criteria:** perspective-correct camera path; visible occlusion; ≥20 board/world items; ≥20 s continuous; register-variant treatment documented.
**Retires:** documentary 2.5D environment risk class (the 25–35% runtime bucket).

## D5 — Scene→illustration transformation (Stage 6)
**Content:** a physical scene transitions continuously into an explanatory illustration which itself contains further animation (D1's final steps generalized: motivated transform, not a cut).
**Primitives:** corner-pin/homography · motivated transitions · illustrated-diagram animation (components participating in explanation).
**Success criteria:** the transform is motivated and continuous; the illustration animates its subject (not itself moving as a picture); temporal continuity holds across the boundary.
**Retires:** "animated documentary continuity" promise.

## Evaluation sheet (every demo)
visual quality · movement quality · physical believability · temporal continuity · visual consistency · render time [Measured] · peak RAM system+process [Measured] · asset-prep complexity (hours) · reusable components extracted (count, registry IDs) · verdict "would ship in a Short?" · known limitations.
