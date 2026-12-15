# SESSION-003 PREP — D1 Antique Book Animation (2026-12-14)

_Prepared per user order after Session-002 acceptance. Session-002 formally closes when the user confirms; this doc = the opening plan for Session-003._

## Objective
D1 Antique Book demo (`labs/animation-lab/DEMOS.md` spec) on Remotion, using ONLY the ADR-0016 minimal primitive set: `project()` · page/cover geometry struct · cover hinge (bend-0 rotation) · page deformation + page-turn (strip-mesh curl on the geometry) · camera approach/follow (target function) · perspective via `project()` · shadows+occlusion (one pass on the same geometry). **No gears, crank, IK, path-follow, springs, particles, liquids.**

## Binding constraints (carry over)
- Frame 0 = complete thumbnail (law) — MK-1 must land first.
- Determinism law: double-render + shard-split frame-hash comparison (MK-9) on the demo.
- Measured-RAM law: Remotion class ≈1.16 GB peak [Measured]; 2 GB host → shard renders; record actuals.
- Flatten test: the page-to-screen end state must equal the flat illustration within a stated tolerance (lane-1 finding 18 — one projection model, never mix matrix3d/canvas/projection).
- Frame-pure functions (shardable) per the accepted PROPOSAL architecture; reelforge = assembler only after MK-5 contract exists.
- All builds in /tmp; originals untouched; provenance labels on every claim.

## Pre-D1 work orders (from lane-1 fix order; each = its own commit)
1. **MK-1** frame-0 + seam-flash fix in kit Video.tsx (fade 0 ⇒ opacity 1; title/caption settled at beat 0; verify frames 0 + each seam on a render).
2. **MK-2** spec-tool hardening: real newline split, reject unknown types/keys, asset existence, overscan assertion (`|layerX%| <= (layerScale-1)*50`), negative tests.
3. **MK-3** implement-or-delete the unread spec fields (punch_in_word, title_draw, stamp, …) — agree the list before coding.
4. **MK-4** loud failures for missing sprite/plate/font (`--allow-placeholders` opt-in).
5. **MK-5** segment-handoff contract doc: Remotion emits silent fixed-format segments + sidecar (frame range, spec hash); ONE assembler concatenates + muxes the untouched VO once.
Then D1 build. MK-6..MK-9 (audio passthrough, gate profiles, gen-spec --out + stamps, determinism harness) interleave as scheduled.

## Session-003 acceptance (draft)
- Demo renders end-to-end from a documented recipe; frame 0 shows the full cover (thumbnail law).
- Flatten tolerance stated and met; no plate-edge bleed (overscan assertion passes).
- Double-render byte/frame-hash comparison passes; RAM + wall-clock recorded [Measured].
- Lane-1 review of the D1 result (small scope, one pass).
- No locked law violated; no installs without licence+dependency audit (lane-2 conditions) and user OK.

## Lane-2 intel to use in Session-003/04
- Camera model + captions.py (cinematic-skill) = design reference for parallax spec (finding: current kit parallax is inverted for sprites — fix in MK-1 pass or D1 camera work).
- Poster-frame idea (anidoodle): frame 0 = thumbnail, dissolve into opening by frame 6 — port into reelforge/kit as part of MK-1.
- Reject list + licence blockers recorded in VALIDATION-REGISTER §I — enforced.

---
## PRE-WORK EXECUTED (2026-12-14, same session) — MK gate status: MK-1..MK-6 ALL PASS (see VALIDATION-REGISTER §J)
- MK-1 frame-0/thumbnail + seam flash: FIXED + rendered proof (frame-0 text settled, seam ink ratio 1.000).
- MK-2/3/4: spec-tool.mjs REWRITTEN (closed grammar, overscan law, loud assets/fonts); ghost grammar DELETED (94 keys + dir) per ADR-0017; negative tests 8/8 reject; pristine spec 0 errors.
- MK-5: docs/REELFORGE-REMOTION-CONTRACT.md v1 written (MK-5b = sidecar emitter + verifying assembler, with D1 build-out).
- MK-6: reelforge audio passthrough (byte-identical no-foley), loudnorm opt-IN, audio-verify.py; tests PASS.
- T3 spec repaired per review-computed defects (beats 2/13 camera; arrange law defined = one arrival cluster).
- Tools: production/kits/airplane-remotion-kit/tools/{spec-tool.mjs, spec-negative-test.mjs, motion-laws.test.mjs}; production/engine/audio-verify.py.
- NEXT: formal gate acceptance → D1 Antique Book (six ADR-0016 primitives ONLY).

---
## D1 MILESTONE 1 EXECUTED (2026-12-14) — ACCEPTANCE 7/7 + MK-5b PASS (VALIDATION-REGISTER §K)
- Six ADR-0016 primitives implemented in `production/kits/antique-book-kit/src/kernel/motion-kernel.ts` (project P1, pageGrid/pointAtU bend P2, hinge P3, strip-mesh curl P4, shadow/shade P5; camera = target fn). Kernel tests 9/9.
- D1 demo rendered: 450f@30, 1080×1920; segments seg-0-225 + seg-225-450; **assembled d1-assembled.mp4 (48.4 MB) via MK-5b chain** (emit-sidecar → assemble.py → audio-verify; VO byte-passthrough; tamper test loud-rejects).
- End-state pixel-match MAD 4.2 vs plate asset; determinism sha256-identical; peak RSS ≤507 MB.
- Experiments: A adopted (implemented+measured); B (PixiJS) numeric bench DEFERRED (source-inspected: WebGL determinism non-portable); C (StPageFlip) REFERENCE (rigid fold cannot deform); GSAP REFERENCE (proprietary no-charge licence VERIFIED 2026-04-30 terms); Rapier DEFERRED per order. Discovery adds X1-X6 in EXTERNAL-RESOURCE-REGISTER (openpageflip, turngl, XBPageCurl, react-flipbook, tuxbooks method, 3D-BOOK-READ rejected-unlicensed).
- Deploy key: ~/.ssh/deploy_ed25519.pub staged for GitHub repo jatinvermaherein-jpg/curiosity-explained-studio (write access) — pending user paste; private key never leaves sandbox.
- NEXT: Stage 2 candidates (PixiJS numeric bench, chapter 2 scene, sidecar emitter automation in Remotion render script), plus continued discovery.

### VISUAL PASS 2 (same day, per user review): ghost-shadow bands fixed (moving sheets only); base-cover double-border fixed; book body sides added (fore/tail/spine, procedural page-edge texture); cover pop-out at f232 removed; cover texture v2; camera reframed; vignette (fades at flatten). Battery v2 ALL PASS (§K.1). Assembled output 53,408,608 B. Pushed to GitHub (deploy key live).

### VISUAL PASS 3 (same day): "first page" band bug = side quads painting over the cover (centroid-depth sort vs cover occlusion). Fixed via block-footprint sort depth + edge-parallel texture order + lighter face shading; NEW battery check #8 regression guard. Battery v3 8/8 PASS (§K.2). Assembled 53,903,026 B.
