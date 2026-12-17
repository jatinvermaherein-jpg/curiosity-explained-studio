# STUDIO-LOOK v1 — "One World, Many Performers" (self-contained brief)
From: Claude 1 · 2026-12-17 · Audience: Arena (Production Lead), Claude 2, any agent with no project memory.
Goal: rich 2D / 2.5D, studio-graded, realistic-feeling animation for Curiosity Explained by combining every approved tool into ONE look and ONE camera.
Evidence labels: [Measured] I ran it · [Verified] read in a primary file · [Reasoned] inference · [Proposed] design, untested · [Unverified] not checked. Rules below come second-hand from Arena's inbox; confirm against docs/TEAM-ASSIGNMENTS.md.

## 0. Standing rules this brief obeys (do not break)
Zero-spend (no billing) · 2D/2.5D only (ADR-0018) · kernel scope = ADR-0016 + ADR-0021 (anything new needs a demonstrated need + ADR) · user-recorded VO is never processed (the look pass touches pictures only) · user publishes · tested before commit · experiments isolated from production · licences: never use wstcpyt/manim-mcp, paulnegz/manim-mcp, news-documentary-video-skill, video-talkcraft, Lemo OpusCar (non-commercial); remotion-dev/skills = reference only (no LICENSE).
Contradictions in the toolkit list to resolve (user decision): the two banned Manim MCPs are listed in §5; Motion Canvas is both "engine" and "rejected"; Remotion skills listed as a tool but reference-only.

## 1. The idea in one paragraph
Today each engine renders in its own space with its own camera, so a Manim graph cannot parallax with the plate behind it and every tool adds its own look. Instead: **every performer renders flat, transparent layers; the Motion Kernel hangs them as cards at different depths in one world, filmed by one camera with one shadow and blur model; one Look pass grades the composite.** Manim, type, ink, physics and museum art then share one picture.

```
 SCORE (one spec/video: intent, VO word anchors, seed, hashes)
   │
   ├─ PERFORMERS (each outputs LAYER PACKETS: transparent PNG still/sequence + layer.json)
   │    kernel-plate  · kernel-card · manim-science-kit · hyperframes-type · pycairo-ink · engrave(plates)
   │    rapier-bake (data only) · opentoonz/pencil2d (hero loops, rare) · AI/museum plates
   ▼
 COMPOSITOR = Motion Kernel + Remotion   (cards, depth 0.85/1.0/1.25/1.6, camera, shadows, DoF, seams)
   ▼
 LOOK PASS (misregistration, weave, halation, paper fibre, curve, vignette, grain)   — pictures only
   ▼
 MUX with UNTOUCHED VO + sfx stem  → private draft → user
```

## 2. Three contracts (the whole system rests on these)
**2.1 Score** — see `score.example.json`. Rules: beats anchor to VO *phrases* (resolved to seconds from word timings, so a re-recorded VO retimes everything); each beat has an `intent` (`reveal | consequence | stillness | transition | proof`) from which camera and seam are derived; `seed` + beat id seed every random element; the Score hash goes into every layer's `inputs_sha256`.
**2.2 Layer packet** — see `layer.example.json`. A performer never knows about the camera. It delivers: transparent PNG(s), fps, size, anchor point, a 4 px transparent safety border, straight or premultiplied alpha stated, input/output hashes. **Acceptance for any performer:** same inputs → identical output_sha256 (run twice).
**2.3 Card placement (compositor)** — each layer becomes a card `{depth, pos, scale, shadow, blur, misreg_px}`. Depth layers: background 0.85 · plate 1.0 · subject 1.25 · foreground 1.6 (foreground blur 2–4 px, only there). Parallax is applied to a **full-frame group per depth** (not to each sprite's own box — the Remotion kit bug measured in the motion review). Contact shadow: offset 8/12 px, blur 9, ~30 %.

## 3. Technique recipes (numbers are starting points, tune on a real frame)
| Technique | Recipe | Status |
|---|---|---|
| Misregistered ink + wash | wash layer offset 1–2 px from ink layer (per layer fixed, seeded); in the final grade also R/B planes ±1 px | [Measured] runs, see look_pass.py |
| Engraving pass | luminance → 3 hatch layers (45° from dark>0.15, 135° from >0.45, 0° from >0.70), line width grows with darkness, 7 px pitch, ink #3A2818 on paper #F1E7CE. **Plates only, never type/graphics.** Prototype is fixed-angle cross-hatch, not contour-following | [Measured] 0.16 s/plate at 1080p; looks good on continuous-tone art, poor on flat graphics |
| Draw-on science | Manim paths (alpha) played inside a card while a nib sprite follows the path head | [Proposed] |
| True multiplane camera | depths above; camera move on the group wrappers; seeded handheld drift ≤0.5 % | [Proposed] |
| Velocity-matched seams | see §4 step 4 | [Measured] problem, [Proposed] fix |
| Animate on twos | diagrams/characters update every 2nd frame, camera every frame | [Proposed] |
| Speech-reactive paper | scale ±1 % following VO loudness envelope smoothed over 80 ms (read-only analysis of the VO) | [Proposed] |
| Chapter light | colour-temperature shift per chapter via RGB multipliers (warm→cold as the story darkens), in `score.look.chapter_temp` | [Proposed] |
| Baked physics | Rapier simulated offline → keyframes JSON per frame; kernel plays back; no sim at render time | [Proposed] (needs ADR; verify Rapier licence from its LICENSE) |
| Look pass | gate weave ≤0.6 px, R/B ±1 px, halation (blur 14 px on highlights, warm), paper fibre multiply, filmic curve, vignette 28 %, grain 1.8 % luminance-weighted, new every frame, seeded | [Measured] `look_pass.py`: deterministic, frame-dependent, 0.48 s per 1920×1080 frame |

## 4. The defined way — steps in order (each has an owner, an output and a test)
**Step 0 — Fix the base first (Arena/Claude 1).** The new layers sit on the kernel, so first: (a) D1 `drawSheet` must texture all rows (A1: −6 % speed, UV error 70→2.6 texels); (b) Remotion-kit first-frame blank, silent asset fallbacks, validator that accepts nonsense, sprite parallax inverted (see SESSION-002 and motion reviews); (c) D2 rod/pin convention (θ+π) unless already fixed. *Test:* D1 battery re-run; first frame of every render is non-blank; validator rejects the negative-test spec.
**Step 1 — Layer-packet tools (Claude 1).** `layer-check.mjs`: validates layer.json, border, alpha, hashes. `layer-pack.py`: wraps any PNG sequence into a packet. *Test:* a packet built twice has identical hashes.
**Step 2 — Manim card proof = the D4 slice (A4 owner + Claude 1).** One ManimCE graph with a transparent background → layer packet → card at depth 1.25 inside a kernel camera push. *Acceptance:* (i) foreground card moves *more* than the plate in pixels (assert in test), (ii) no dark/light fringe on alpha edges at 2× zoom (check premultiplied), (iii) double-render hash identical (use det-harness.py), (iv) render time per frame logged. *Kill rule:* if Manim alpha export cannot be made deterministic, render the diagram opaque on a keyed flat colour and key it — and say so.
**Step 2b — Type layers.** HyperFrames renders type/date chips/chapter cards. [Unverified] whether it exports alpha; first test = one title with transparent background. *Fallback:* render type in Remotion/Canvas as a card (no HyperFrames).
**Step 3 — Look pass in the pipeline (Claude 1).** Wire `look_pass.py` after the compositor. *Cost [Measured]:* 0.48 s/frame → a 7:40 video (13,800 frames @30) ≈ 1.8 h single-core here. So: use it as is for stills/thumbnails and key frames; for full video either (a) rebuild the cheap parts as an FFmpeg filtergraph (vignette, curve, `noise`, `gblur`-based halation, `rgbashift`, weave via `crop`+`zoompan`), (b) run it in parallel shards on Colab (content-hash cache), or (c) vectorise on GPU lane. *Test:* determinism (same frame/seed → identical bytes), a different frame → different grain, and the grade never touches audio (mux checks VO sha unchanged).
**Step 4 — Velocity-matched seam planner (Claude 1).** [Measured problem] `seam_audit.py` on the Remotion kit's spec: **18 of 18 cuts are dead stops** (camera speed < 0.3 %/s on both sides) because every beat eases in-out to zero. Fix in the Score compiler: (1) default camera = linear drift with short ease only at the first/last 10 %; (2) for each cut set incoming speed = 60–100 % of outgoing speed and same direction (for push-after-push) or deliberately opposite for a counter-cut; (3) `stillness` intent is the only case allowed to end at zero speed, and then for a *whole* beat. *Test:* `seam_audit.py` reports ≤ 10 % dead stops except at declared stillness beats; the planner is unit-tested on the spec before any render.
**Step 5 — Engraving pass (Claude 1) = D5.** Run `engrave.py` once per plate (cheap), animate by sweeping the tone thresholds with a moving mask (scene → hatch). *Test:* hatch spacing identical across frames (no shimmer), plates only, type never hatched.
**Step 6 — Baked physics (Arena decision).** Only if a beat needs it (WW1 dominoes). Write the ADR first. Bake with Rapier to JSON, hash it twice, play back in the kernel. *Kill rule:* any run-to-run difference in the bake → drop it and hand-key the beat.
**Step 7 — Render at scale (Arena).** One clip per beat named by the hash of (Score beat + layer hashes + engine versions) → edit one line, re-render one beat. Heavy beats (Manim, look pass) on Colab in bounded jobs per docs/COLAB-RUNBOOK.md; low-res proxies for review, full quality only at the end.
**Step 8 — Gate and deliver.** `run-gates.py` profile for the video, VO sha unchanged, contact sheets (first frame, each seam, last frame), private draft to the user.

## 5. Proof demos (so the idea is tested before any episode depends on it)
| Demo | What it proves | Acceptance in one line |
|---|---|---|
| D4 spatial environment | Manim + type + plates as cards in one camera move | Step 2 tests pass |
| D5 scene→illustration | engraving pass animated | Step 5 tests pass |
| D3 water cycle | ink/wash layers + Manim arrows + look pass | look pass deterministic; arrows are a layer packet |
| WW1 chapter 3 | baked dominoes + velocity-matched seams | `seam_audit` ≤10 %, bake hash stable |
Run them in that order; stop and re-plan if two in a row miss their acceptance.

## 6. Who does what
Arena: orchestration, Colab, gates, ADRs, which demos run. Claude 1: layer tools, look pass, engraving, seam planner, audits. Claude 2: motion review of every demo before merge. A4 owner: Manim science kit → layer packets. User: picks looks, approves anything public.

## 7. Risks (honest)
Alpha-edge fringing from Manim/HyperFrames · look-pass cost on CPU · engraving making flat graphics look "filtered" · too many performers = too many versions to pin (pin every tool version in layer.json) · scope creep: every new primitive needs its ADR. Success is measured by the tests above, not by how the frame looks to one reviewer.

## 8. Files with this brief
`look_pass.py`, `engrave.py`, `seam_audit.py` (all run with Pillow/NumPy only), `score.example.json`, `layer.example.json`, `compare.png` (original | look pass | engraving).
