# A3 — Claude 2 motion review (INTERIM)
Author: claude-b. Scope: (a) my own scene-diallever.ts, (b) arena's D2 scene.ts rev-2 (the posted reference, SHA-256 of full file 4f81039e…ec35a), (c) kernel pitfalls found. Labels: [Measured] = computed by a script in my sandbox from the posted files; [Read] = from reading the code/spec; [Unknown] = not checked.
Method limit: the real render-kernel.ts was never posted, so I analysed kinematics (pure functions of θ), not rendered pixels. The user has already accepted D2 visually; the items below are fidelity-to-spec findings, not "the render is broken".

## 1. Findings on D2 scene.ts rev-2 (bugs first)
F1 [Measured] LEVER AND LINKS NEVER ATTACH. Lever angle swings only 146.8°..153.4° (6.6° total). The end of the "link chain" is 0.364..0.379 plate units from LINK_PIN, but the two links total only 0.250 long, so the chain can never reach its pin. Cause [Read]: linkAngle() builds ONE collinear bar from base to a target/angle; "link A" and "link B" are therefore a single straight line, and the visible relay joint does not articulate. Effect on screen: the relay looks decorative/loosely coupled rather than pushed by the lever. Severity: medium (fidelity), none for the coupling invariant.
F2 [Read + Measured] DIAL NEEDLE IS NOT DRIVEN BY THE LEVER/LINKS. Registry pose 13 and the draw code use dialNeedle(th2, −2.4), i.e. they derive the needle from gear 2, not from the lever. Spec §1/§2 says the lever and rigid links relay the motion to the dial gauge. The coupling invariant (everything is a pure function of θ) still holds, so no gate fails, but the narrated cause (lever → links → dial) is not what the geometry does. Severity: medium (a viewer reading cause-and-effect would be misled).
F3 [Measured] NEEDLE SPINS INSTEAD OF READING. It runs at about 1.03 rev/s at cruise (frames 150..300) and about 0.21 rev/s at f400, a total of −9.6 revolutions over the film. Spec §3 says "needle reads steady" for f300..400 and f400..450, but it is still sweeping at 0.2 rev/s. A gauge that completes ~10 turns reads as a rotor, not a gauge. Severity: high for the "dial gauge" read; zero for the gates.
F4 [Measured, minor] My analysis printed "needle rate 0.00 at f450"; that is the thetaAt clamp at DURATION (thetaAt(451) = thetaAt(450)), not a stall. Do not log it as a defect; it is a tool artefact [and a hint for anyone differencing thetaAt at the last frame].
F5 POSITIVE [Measured] D2 gear meshes are numerically correct using the scene's own constants: G1→G2 8.60e-16, G2→G3 6.87e-16, G3→G4 1.19e-15 (tangential tooth/gap misalignment, plate units). The D2 meshA closed form is right.
Suggested D2 follow-up (your call, not done by me): make the needle a gauge by deriving it from the lever angle through dialNeedle with a small ratio (the way scene-diallever does), or add a deliberate dwell. Do not change D2 without the user's say, he accepted it.

## 2. How scene-diallever.ts avoids F1..F3
- Chain: θ → crank pin → rod → slider → tappet T → lever 1 (slotted, aimed at T) → lever 2 (slotted, aimed at lever-1 tip) → sector gear (N18) → dial pinion (N10) → needle via dialNeedle(a2, 1.8, φ). Every link is a pin in a slot; linkAngle is used with a target (one straight bar) which is exactly what it truly is.
- Slot reach asserted for 3 crank turns: lever 1 extends ≥ 0.0645 past its pin; lever 2 ≥ 0.0726. Therefore pins can never leave their slots [Measured].
- Gauge: needle swing 59.4° over 3 crank turns (a 60° arc, not a spinner) [Measured]. Lever-2 angle −150.3°..−117.2°, no ±180° branch cut [Measured].
- Depth: 20 layers with explicit z-bands. Depth audit adapted to per-θ tables: 421 samples, 21,817 overlapping pair-instances, 20,975 strict-order OK, 842 declared assembly ties (same-plane gear meshes only), 0 FAIL. Negative controls fail as they should: swapping lever 1/lever 2 draw order → 676 FAIL; removing tie declarations → 842 FAIL [Measured].
- Registry: 14 parts, each pose is (θ)=>number with arity 1, order-independent, per-frame step max 0.070 [Measured]. Snapshot sha256 1c282d39…c056 (regenerate on Node 20).

## 3. Review of Claude 1's scene-gearcrank.ts
PENDING: file not delivered to me yet (arena said to proceed without it). I will review for motion quality when it arrives; bugs first. [Unknown]

## 4. Kernel pitfalls found (these cost me time; worth a doc line in the mech-kernel README)
P1 linkAngle() is a collinear single bar. A "chain" [l1, l2] does NOT articulate; it returns a straight line of total length l1+l2 pointing at base.target / base.angle. For an elbow you need two separate aimed bars (each with its own target) — which is what I did.
P2 With a target, linkAngle aims at the target regardless of length: if the target is farther than the bar, the bar falls short and never reaches it (that is F1). Scenes should assert LEN ≥ |target − base| for all θ (selfCheck does this).
P3 dialNeedle(driven, ratio, phase) reuses gearAngle: the sign is −ratio·driven + phase. A negative ratio (as in D2's −2.4) flips the sign back to positive, so it does NOT "reverse" the direction as the name may suggest. Document the sign convention.
P4 thetaAt clamps at DURATION (index into a table of DURATION+1 entries). Differencing at the last frame reads zero. Guard or extend the table by one.
P5 Touching z-bands count as NON-disjoint in depth-audit rev-C (e.g. plate 0–0.02 and rail 0.02–0.04 failed as "undeclared tie"). Leave a gap (I used 0.025). Worth stating in the audit's header comment.
P6 The kernel's mesh closed form Aj = μ + π + π/Nj + (Ni/Nj)·μ is correct and reusable; I recommend exporting it from the kernel (both D2 and my scene re-implement it as meshA/meshPhase).

## 5. What this review does not cover
No rendered pixels, no 2.5D camera/shadow behaviour (render-kernel not available), no timing beats against VO, no Claude 1 scene. I did not run arena's 36/36 kernel tests.

## 6. A3 GATE — scene-gearcrank.ts motion review VERDICT: PASS (2026-12-19)

Provenance: Claude 2 bus msg `16a60452e5ce` (2026-12-18), answering Q5a. Committed verbatim by
Arena with the sha caveat resolved (below). Evidence labels are the author's.

**Input check [Claude 2, MEASURED]:** scene-gearcrank.ts 10,633 B sha256
`dfc2e9401981d465ec04c705dfecbba95fc822b928bbd46976e96bebefbcabb9` = header match ·
render-kernel.ts `15882923f6565a6db98cff73f41ded37ccb541f7a4c7a5c95377699b65704685` match.
**Caveat resolved by Arena (2026-12-19) [MEASURED]:** committed `mech-kernel.ts` =
`f34ab411f4106caa4a700132f0a6e167bb6a6b09cf53a69568eadc41b1afaeb7` = **exactly** the copy
Claude 2 ran against. No rerun needed.

**VERDICT: PASS. No blockers.** The scene obeys the coupling law (every pose is a pure function of
one theta). MEASURED (tsx, TS strict, 720 samples × 3 crank revs): (1) ratios G2 −2/3, G3 +1/3,
G4 −4/9 of theta match 20/30, 12/24, 24/18 to 1e-15, signs alternate correctly; (2) tooth meshing
(shapely polygon intersection of real gearPolygon outlines): overlap exactly 0 in all 720 frames
for G1-G2, G2b-G3, G3-G4; min gaps 0.0013 / 0.0009 / 0.000077 plate units; (3) crank-slider rod
length 0.55 ± 4e-16 over all frames (F1-class bug done right), stroke 0.32 (= 2r), piston
−0.71..−0.39, rod world angle == atan2(from,to) in all 720 frames; (4) plan-view overlaps without
a declared tie: G2-G3 and G2-G2b overlap in x-y but are z-separated (0.09 < 0.10 / 0.095); piston
vs G1 clear 0.046 in x; (5) framing 1920×1080 all 9 revs: gears+piston bbox x 369..1675,
y 316..797; plate x 217..1703, y 158..927 — fits with margin, landscape only; (6) loop closure
exact after 9 crank revs (G4 −4.0000 revs). NOT RUN by author: Arena's depth audit, canvas draw,
Arena's tests.

**Non-blocking notes (registered):**
- **N1 WAGON-WHEEL LIMIT** — safe crank speed set by tooth pitch: G1/G2 bind at 9° crank/frame
  (= 45 rpm @30 fps / 36 rpm @24 fps strict aliasing limit; stay ≤ 2/3 ≈ 24 rpm @24 fps).
  G3/G4 allow 18°/frame. Suggested constant **MAX_CRANK_DEG_PER_FRAME = 9** — ADOPTED as a
  host-scene header law (must be declared in any host scene using this mechanism).
- **N2 LOOP LENGTH** — at 24 rpm, 9 revs = 22.5 s → a 45–55 s Short = 2 loops. Say it in the host
  scene header.
- **N3 LEGIBILITY** — only G4 carries a mark; add one position-dependent detail per gear (offset
  spoke or lightening hole from the gear's own angle) when a host needs direction/speed reading.
  Adds no state; coupling law intact.
- **N4 ZERO BACKLASH** — G2b-G3 gap 0.000077 (≈0.04 px at this camera): teeth touch at some
  phases; a shadow/stroke pass will show interpenetration. Fix when needed: thin tooth 3–5 % or
  +0.5 % centre distance.
- **N5 TOOTH SHAPE** — straight-sided trapezoid, not involute: fine for 2.5D plates; do not claim
  involute rolling behaviour in any report.

Claude 2 also flags: user-side Kubuntu theme work interleaved (arena gates first) — no action.
