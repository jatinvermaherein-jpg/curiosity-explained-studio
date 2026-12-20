# GROUND-TRUTH CAPABILITY AUDIT — 2026-12-20 (code/artifact evidence, not doc claims)
**Purpose:** the factual baseline for setting the FINAL VISUAL DIRECTION. Every claim below is
marked [V] verified this session by running/inspecting the artifact, or [D] doc-claim not
re-verified. Where docs contradict reality, reality wins and the doc is listed in §D.

## A. WHAT THE PRODUCT IS (repo `curiosity-explained-studio`, 729 tracked files, main `95ee971c` = origin)

### A1. Python studio-look render engine — 5,174 LOC [V, all imports OK]
`production/tools/studio-look/` — the production workhorse (7/7 battery demos shipped with it):
- **Demo engines (region-compositing, 2-GB-safe, ~0.9 s/frame):** pi_demo · ww1_demo · mri_demo (region toolkit) · bombs_demo · birds_demo · spray_demo · lpg_demo · solar_demo + solar_episode (72-s v2.1 master) · camera_demo (CGD-1 — EXISTS; older notes saying otherwise are wrong) · motion_demo (CGD-3).
- **Compositor layers:** d4_slice (parallax law + paper plates) · type_layers (first-class type/tags) · ww1_demo.hatch_fill (engraving hatch).
- **Look/grade:** look_pass.py (per-frame deterministic grade, seeded grain) · look_pass_ffmpeg.py (full-video filtergraph grade) · engrave.py (3-angle cross-hatch pass).
- **Quality law:** seam_audit.py (dead-stop cut detection) · score-compile.py (velocity-matched seam planner) · layer-pack.py / layer-check.mjs (layer packets + validator) · step0b_stills.py (paper-edge / no-blank / FG-moves-more battery — PASSED today) · battery_chain.py (render ×2 → PNG manifests byte-identical → PNGS gate → grade → 6-grab QC + sha256).
- **⑨ unified engine:** production/engine/unified.py (Short-spec in → program out; R1–R7 doctrine gates, negative-tested) + unified_demo.py (5 generic archetypes).

### A2. Remotion/TypeScript kit stack — 10,037 LOC, 8 kits [V]
- **airplane-remotion-kit** (124 files): full Short-form explainer kit — motion-spec 19 beats/2133 f, VO-word captions, plates ×3, sprites ×14, sub-anim, Anton/LilitaOne/Manrope/Caveat/DMSerif/BreeSerif/LobsterTwo/STIX fonts. **Rendered today (Step 0b)** via Node 20.20.2 + Remotion (`--gl=swangle --timeout=240000`).
- **manim-science-kit** (355 files): hybrid ManimCE+GSAP+Remotion; frozen segments s1-gears/s2-hearts/s3-halflife (ADR-0013); fusion remotion-demo = v2.1 Solar master path (`science-program-v2-1`, baseline `86b759c5…`).
- **D1–D5 kits:** antique-book-kit (D1) · mechanism-kit (D2, rod repin artifacts) · valley-kit (D4 cinematic) · water-cycle-kit (D5, hydro-kernel + tests) · journal-kit · component-spikes (A5 ×12 components registered).
- **NOTE:** kit node_modules now resolves inside the repo kit (created 2026-12-20 10:09); a legacy twin `/home/user/productions/` still holds an older kit copy — pin/retire (§D9).

### A3. production/engine — 3,442 LOC [V]
pipeline.py (verify / render ×2 / baseline / check — **check GREEN today**; now spec-driven via registry/compositions.json) · reelforge.py + assemble.py (MK-5b audio-safe assembly contract) · audio-verify.py (VO byte-survival proof) · det-harness.py (MK-9) · run-gates.py (MK-7, gate-profiles d2–d5) · gen-spec v4.3 + sprite-bake + keycheck (white-key asset system) · cardify · blend-kit (torn edges + paper multiply) · video-analysis/ (motion_norm · vo_align · caption_metrics · art_motion · deep_motion).

### A4. Registries + assets [V]
assets.json (4 frozen sources + 2 outputs) · baselines ×3 · components ×12 · compositions ×1 (unified-short-demo) · dependency pins. Asset-foundry: europe-1914-map-plate · bird-wing-plate · solar-cutaway-plate + solar/. Audio: ticks.wav in-repo; **13-WAV SFX pack lives OUTSIDE git** (`/home/user/studio-look-pack/sfx/`, zip on Drive) — restore gap §D8.

### A5. Doctrine + skills [V]
docs/doctrine ×31: ART-STYLE v2 (colors from render source — authoritative) · MOTION v2 (measured 8-fps numbers) · MOTION-FINDINGS (with correction) · SHORT-STRUCTURE (43–48 s skeleton) · LONGFORM-STYLE-BRIEF (Curiosity Loop) · HISTORY-VISUAL-BRIEF (story-first) · captions/lenses/pillars/pack guides. `.claude/skills` ×7 with real technique content (animated-infographic, animation-principles, chart-animation, explainer-video, javascript-animation, motion-art-direction, remotion-video).

## B. CAPABILITIES — what we can do TODAY
**Look (proven on 7 shipped demos + 5 owner-accepted D1–D5 kits):**
1. Vintage engraving / field-journal 2D/2.5D: hatched plates, torn-edge plates, paper/ink/red/sage palette, sprites with true drop shadows, seals/endcards.
2. Camera grammar: push_in · pull_out · truck_left/right · hold_then_push · drift · static · still — with per-depth parallax (0.85/1/1.25/1.6) and velocity-matched seams (0 dead stops since Step 4).
3. Type system: LilitaOne (titles, no π) + Manrope (captions/math) + label chips; letters never animate per-letter. 9 fonts in kit.
4. Mechanism-diagram vocabulary: arrows, hatch boxes, rings/wave fronts, liquid levels, break-up droplets, wing profiles, maps, cutaways.
5. ONE final grade: look_pass(ffmpeg) = vignette + curve + seeded grain + halation + rgbashift → crf17 → eq sat 1.07 + unsharp bt709.
6. Remotion layer: beat sequencer with VO-word captions, stamp slams, story loops, A5 treatments (CastShadow/MaterialGradient/DofEdge/PaperTexture), plate blend, white-key asset pipeline, Manim hybrid segments.

**Engineering (verified):** deterministic ×2 renders (PNG manifests) · fail-loud doctrine gates (R1–R7, negative-tested) · 11 release gates + gate-profile runner · layer-packet validator · audio-safe assembly (VO untouched, `-c:a copy`) · CPU-only (2-GB host) · free-only (zero-spend).

**Delivery:** 7 FINALs + 7 QC strips on Drive; GitHub synced; fresh-agent restore tested (2 rounds).

**Formats:** 1920×1080 @30 proven (22-s demos, 72-s episode) · 1080×1920 Short gates defined — **not yet produced end-to-end** · 6–8-min longform blueprint defined.

## C. LIMITS (honest)
1. No assembled Short yet (⑩): no 1080×1920 run, no VO-integrated Short, no thumbnail+publish package.
2. Battery demos are SILENT (`-an`): sound brief + 13-WAV pack exist but are not yet mixed into any demo.
3. Two renderers (Python region engine vs Remotion): unified.py unifies SPEC, not scene content — archetypes (5) and TSX components are separate vocabularies.
4. GPU lanes idle: FastAnim headless dead · PixiJS deferred (ADR-0026) · HyperFrames/Motion Canvas/Revideo unevaluated (Claude-2 lane).
5. OpenToonz DEFER-CONDITIONAL · Pencil2D unevaluated (3 addendum docs pending) · MotionPy unconfirmed.
6. Cross-host determinism = PNG manifests only (mp4 bytes vary per x264 build).
7. SFX pack + studio-look-pack not in git (Drive-only).

## D. CONTRADICTION REGISTER (docs behind reality — user suspicion CONFIRMED)
| # | Where | Claim | Reality | Fix |
|---|---|---|---|---|
| D1 | CURRENT_STATE.md:3 | "Git main `e25210a`", "A1 PixiJS bench first", Stage-7 orderings | `95ee971c`; A1 DONE (ADR-0026) | rewrite header |
| D2 | CURRENT_STATE.md:19 + ANIMATION-LAB-STATE.md:44 + RELEASE_NOTES.md | "D4 N9 / D5 P8 verdict PENDING" | owner "all gate of mine passed" (2026-12-16) covers D4/D5 | close verdicts |
| D3 | MASTER-ROADMAP.md:52 | "demo battery 2/6 shipped · MRI next" | battery 7/7 COMPLETE | update |
| D4 | CURRENT_STATE.md:60 | "MRI = next" | battery done + delivered | update |
| D5 | numbering | "2/6 / 5/6 / 6/6" vs "7/7" | roster grew to 7 (πr², WW1, MRI, bombs, birds, spray, LPG) | fix count references |
| D6 | CURRENT_STATE.md "Next actions" | "A1 PixiJS bench (picked up)" | done, verdict ADR-0026 DEFER | rewrite |
| D7 | lab-probes | demo_e.py source missing (only /tmp which wipes) | FastAnim demo source LOST | recreate or drop claim |
| D8 | git restore | SFX pack + studio-look-pack not tracked | fresh-agent restore misses sound | track pack or pin Drive IDs in restore doc |
| D9 | tooling | kit deps live in repo kit AND legacy `/home/user/productions/` | two locations resolve differently | pin node_modules location; retire legacy |
| D10 | session memory trap | "camera_demo.py does not exist" | EXISTS (CGD-1) | memory corrected |

## E. READINESS FOR FINAL VISUAL DIRECTION
Everything the direction must pin already has a proven implementation behind it:
palette+plate look (engrave/blend) · camera grammar+seam law · type system · grade law ·
sound brief (owner-accepted) · Short skeleton (43–48 s) · longform blueprint (Curiosity Loop) ·
cabinet branding (owner-accepted: wood `#70492A→#54361E`, brass `#B8893A`, labels `#F1E7CE`).
The direction should be ONE canonical doc (art + motion + type + sound + camera + format),
superseding the scattered style sections, then D1–D10 fixes applied in one sync pass.
