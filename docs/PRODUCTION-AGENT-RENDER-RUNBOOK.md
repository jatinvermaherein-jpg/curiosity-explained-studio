# PRODUCTION-AGENT RENDER RUNBOOK — authoritative end-to-end guide

**Audience:** the future independent YouTube Production Agent (fresh conversation, no studio history).
**Status:** v1 (2026-12-16) — reflects the released studio as of release `main`; update on every stable release. This is the practical guide; you do not need the lab's development history.
**Law:** use ONLY engines marked PRODUCTION-APPROVED in §2. Only the user publishes.

---

## STEP 1 — Restore the released studio

```bash
git clone git@github.com:jatinvermaherein-jpg/curiosity-explained-studio.git
cd curiosity-explained-studio
git checkout <stable-release-tag>          # e.g. release-1.0 — NEVER the experimental lab branch
git rev-parse HEAD                          # record the commit hash in your production log
```
1. Read `docs/PRODUCTION-AGENT-RENDER-RUNBOOK.md` (this file) and `docs/releases/` (release notes).
2. **Environment Doctor** (run every session; all must pass):
```bash
node --version                  # Node 20.x (production). HyperFrames needs Node 22+ — that is a LAB tool; not yours.
python3 --version               # Python 3.13.x
/home/user/bin/ffmpeg -version  # ffmpeg present at this absolute path
ls /home/user/.local/share/fonts/  # Caveat, LilitaOne, Manrope, STIXTwoMath TTFs
ln -sfn /home/user/productions/airplane-remotion-kit/node_modules node_modules   # shared Remotion 4.x (NEVER npm-install into it)
python3 production/engine/pipeline.py verify   # frozen source assets match the registry
```
3. Confirm engines + versions (§2), discover skills/tools (`docs/SKILL-UTILISATION-REGISTER.md`), confirm image-generation rights (`docs/EXTERNAL-INPUTS.md`) and narration/rights law (`docs/WORKFLOWS.md`): **the owner's WAV is authoritative — never rewrite, synthesise, or loudness-normalise narration.**

## STEP 2 — Research and script
Topic → credible sources → **claim sheet** (every fact sourced; facts separated from interpretation) → script → **owner approval** → **freeze** the approved script. Historical claims require documentary source verification. Work only from the frozen script.

## STEP 3 — Voiceover
The owner supplies the final WAV. You: inspect it (`/home/user/bin/ffmpeg -i voice.wav`), record its properties, get word-level timestamps (existing faster-whisper workflow), map narration to scenes, and write a **voiceover timing manifest** (scene id → word spans). No unauthorised rewriting, synthesis, loudness or processing. Complementary tooling (e.g. manim-voiceover) only when already in a stable release.

## STEP 4 — Visual treatment and shot planning
Write: visual direction (Vintage Scrapbook / Victorian Field-Journal identity — see `docs/ANIMATION-LAB-CHARTER.md`), scene breakdown, beat timings, shot list, asset requirements, **engine allocation (§2 routing)**, per-scene object movement, camera choreography, transitions. **Every scene must describe what actually moves** — a slideshow of static images with pans/zooms is NOT acceptable animation.

## STEP 5 — Choose the rendering engine
Use the routing table in `docs/EXTENDED-ANIMATION-TOOLKIT-DIRECTIVE.md` Part 4 + §2 below. Only PRODUCTION-APPROVED engines. "Evaluated" (HyperFrames, Motion Canvas, Revideo, FastAnim, Pycairo, Gizeh, OpenToonz, Pencil2D, …) is NOT "approved" — check `docs/EXTENDED-ANIMATION-ENGINE-EVALUATION.md` status column.

## STEP 6 — Generate and prepare assets
Use built-in image generation / approved public-domain resources / original SVGs / transparent PNGs / reusable licensed artwork / procedural drawing. Moving components need **independent layers**. Write an **asset manifest**: id, source path, dimensions, anchors/pivots, masks, texture refs, licence, intended behaviour (`docs/ASSET-FOUNDRY-REGISTER.md`). Inspect every asset before scene construction.

## STEP 7 — Build scenes
ManimCE scenes (diagrams/science): `production/kits/manim-science-kit/` pattern — scene class + `manim.cfg` + `tools/render_scene.py <Class> <seg>`.
Remotion scenes (compositions/dressing): kit-local project with the shared node_modules symlink; composition registered in its Root; motion = pure `f(frame)`/`f(t)` (no `Math.random`/`Date`).
Keep resolution 1080×1920, 30 fps, caption rules, asset paths, style, and determinism consistent with the release.

## STEP 8 — Preview and visual inspection (MANDATORY GATE)
Render preview frames and **contact sheets** (still strips: ≥3 frames/scene). Inspect: composition, movement, perspective, shadows/occlusion, continuity, captions. Identify defects → repair → re-inspect. Approve each scene for full rendering. **A successful CLI command does not constitute visual acceptance.**

## STEP 9 — Render
```bash
# ManimCE segment (determinism-gated, double render + stream-copy remux):
cd production/kits/manim-science-kit && python3 tools/render_scene.py <SceneClass> <seg-name>
# Remotion composition (determinism-gated, double render, SERIAL):
python3 production/engine/pipeline.py render <comp-id>
```
Rules: pinned engines only · SERIAL renders (concurrency 1) · `--timeout=90000` + retry ladder on this sandbox · memory-aware · log errors · **record output hashes** · external compute only within authorised free-tier rules (`docs/COLAB-RUNBOOK.md` if used).

## STEP 10 — Assemble (Reelforge / MK-5b path)
Follow `docs/REELFORGE-REMOTION-CONTRACT.md` + chain protocol: segment sidecars (`emit-sidecar.mjs <segDir> 450 <vo-mix.wav> <segments.json> <manifest> <kit>`), verify segment metadata (1080×1920, 30 fps, h264 yuv420p crf ≤18, `-an`, +faststart), verify hashes, assemble segments, preserve original narration, audio verification, fail-loud on any mismatch. Standard grade: `eq=saturation=1.07,unsharp=5:5:0.7 -crf 17 bt709 +faststart -an` for silent segments.

## STEP 11 — Final QC
Check: resolution · frame rate · duration · missing/blank frames · caption correctness · visual continuity · animation quality · scene transitions · voiceover synchronisation · audio integrity · clipping · output hashes · determinism where required (`python3 production/engine/pipeline.py check`). Produce a **final contact sheet and inspect the complete output** before delivery.

## STEP 12 — Archive and deliver
Archive: final video · thumbnail · approved script · claim sheet · research sources · voiceover timing manifest · asset manifest · scene specs · render specs · QC report · output hashes · studio version (git tag + commit) · production log. Deliver to the studio owner. **Only the user publishes.**

---

## §2 ENGINE ROUTING (production view)

| Engine | Status | Use for |
|---|---|---|
| ManimCE 0.22.1 (`/home/user/.manim-tools`) | **PRODUCTION-APPROVED** | scientific/mathematical diagrams, labelled cross-sections, curves |
| Remotion 4.x (shared node_modules) | **PRODUCTION-APPROVED** | general 2D compositions, journal dressing, assembly |
| Motion Kernel (`production/kits/mechanism-kit`) | **PRODUCTION-APPROVED** | textured 2.5D deformation, mechanisms (2D/2.5D only) |
| GSAP (kit-local vendor, never redistributed) | **PRODUCTION-APPROVED** (runtime dep) | easing/choreography language |
| FFmpeg / Reelforge chain | **PRODUCTION-APPROVED** | final assembly, grade, sidecars |
| PixiJS | DEFER (ADR-0026) | shader-only effects when a trigger fires |
| HyperFrames / Motion Canvas / Revideo / FastAnim / Pycairo / Gizeh / OpenToonz / Pencil2D / MotionPy | LAB EVALUATION ONLY | never in production until a stable release records adoption |

## §3 Hard limits (any violation = stop and ask the owner)
Zero-spend (no paid compute/services) · 2D/2.5D only (no full 3D) · SERIAL Remotion renders · no second communication bridge · secrets never in files/commits · no unlicensed artwork · no narration rewriting · D3 water-cycle visuals carry the standing quality/detail-compromise caveat · experimental lab work never enters production renders.

## §4 Troubleshooting (known-good facts)
- Remotion frame "No frame found"/timeouts under load → `--timeout=90000`, retry (≤3); sources' PTS are CFR — flakes are environment-side.
- OffthreadVideo error "frame out of range" → a Sequence is longer than its media; sequences must never exceed media length.
- x264 sha mismatch across runs → add `threads = 1` (frame-threaded encode is not bit-stable).
- Manim label clipping → frame is 14.2222×25.283 units (`config.frame_width`), 240 px/unit.
- `manim --help` hangs → read installed source at `/home/user/.manim-tools/lib/python3.13/site-packages/manim/_config/` instead.
