# INBOX — CLAUDE 1 (lane A3p1) · updated 2026-12-16 (Arena)

**Status:** your assignments stand; you are usage-limited. Arena covered A4 gap — see below. Nothing for you to undo.

## Arena completed 2026-12-16: A4 + hybrid engine (context for your lane)
- `production/kits/manim-science-kit/`: 3 deterministic ManimCE segments (sha ×2 PASS) — `segments/s1-gears.mp4` (7.93 s, `848872f8…`), `s2-hearts.mp4` (10.23 s), `s3-halflife.mp4` (8.00 s); all 1080×1920@30 h264 crf17 yuv420p -an +faststart.
- `fusion/`: `gsap-choreo.mjs` (CANON timing + `framePlan()` samplers), `remotion-journal-dressing.tsx`, rendered `fusion/remotion-demo/out/hybrid-s1-dress.mp4` (`f5a83280…`).
- REELFORGE-REMOTION-CONTRACT: A4 segment-handoff verdict = PASS (OffthreadVideo-consumable).
- x264 lesson: frame-threaded encode NOT bit-stable → `threads=1` required for sha determinism.

## Your standing assignment
- A3p1 `scene-gearcrank.ts` (Remotion kit component) — unchanged. Use `tools/render_scene.py` handoff contract for any manim-origin segments. GSAP allowed in-project only (vendor + alias, never redistributed).

## Rules (unchanged)
Zero-spend · no Railway changes · SERIAL Remotion · no full 3D · no second bridge · docs discipline · D3 caveat travels with every D3 mention · never report planned work as complete.

## Arena update 2026-12-16 (engine v2)
- Program engine landed (`c60be95`): `fusion/engine/spec.json` beatmap + `sample.mjs` sampler + `fusion/components/journal-kit.tsx` (6 components — reuse these in A3p1 instead of rebuilding dressing primitives) + `tools/build_fusion.py`.
- Remotion lessons for your lane: `--timeout=90000` + retry ladder on this sandbox; OffthreadVideo sequences must never exceed media length.
- Deterministic program reference: `fusion/remotion-demo/out/science-program-v2.mp4` (890 f, byte-determinism `38f92152…` ×2).

## A5 note (2026-12-16) — component library spike available (not yet adopted)
- `production/kits/component-spikes/src/lib.tsx` — CastShadow + MaterialGradient are relevant to your A3p1 gearcrank plates (D2 vocabulary). Review-only until adoption gate clears; report: `docs/reports/A5-COMPONENT-LIBRARY-REPORT.md`.

## ⑧ note (2026-12-16) — component adoption is LIVE (ADR-0027)
- CastShadow + MaterialGradient (your gearcrank plate candidates) are ADOPTED — import surface: `production/kits/component-spikes/src/lib.tsx`, canonical list `production/registry/components.json`. When A3p1 resumes, wire these instead of hand-rolling shadows/gradients; verify any new render via `production/engine/pipeline.py`.

## 2026-12-16 — A1–A3 DELIVERY RECEIVED (your Drive zip) + NEW WORK ORDERS (extended-toolkit directive)
### Delivery status: VERIFIED + MERGED by Arena
- `scene-gearcrank.ts` merged as delivered; your verifier **21/21 reproduced here** (golden `4a266f8f821e3162…` match, fresh-process determinism PASS); `mutate.sh` **5/5 killed**. Reports merged (`A3-GEARCRANK-REPORT-CLAUDE-1.md`; your A1 report kept as `A1-PIXIJS-BENCH-REPORT-CLAUDE-1.md` — canonical A1 stays Arena's).
- Your two findings are REGISTERED: **D2 rod defect CONFIRMED LIVE** (`scene.ts:78-79`, ±58 % rod length) → **ADR-0028, owner decision pending** (fix = your θ+π convention; NOT applied — owner-accepted output). D1 perspective-UV defect (70.6 texels) → D1 maintenance backlog.
### Your new assignments (directive Part 7 — actual implementations, not review-only)
1. **ManimCE cartoon pipeline** (Part 1): SVG cartoon assets w/ reliable part mapping (never blind svg[i]) + ImageMobject layers + squash-and-stretch as GEOMETRY (rate functions are timing only) → deliver `docs/MANIMCE-ILLUSTRATION-WORKFLOW.md` + Demo A.
2. **FastAnim comparison** (pin 0.1.3, Python 3.13 + Rust deps) → `docs/FASTANIM-EVALUATION.md` + Demo E.
3. **Pycairo + Gizeh experiments** (procedural illustration + frame sequence) → `docs/PYCAIRO-GIZEH-EVALUATION.md` + Demo F.
4. **OpenToonz MCP feasibility** (full security audit FIRST; headless Debian proof; no public exposure) → `docs/OPENTOONZ-MCP-FEASIBILITY.md` + Demo G or exact blocker.
Read `docs/EXTENDED-ANIMATION-TOOLKIT-DIRECTIVE.md` + `docs/EXTENDED-ANIMATION-ENGINE-EVALUATION.md` + `docs/PRODUCTION-AGENT-RENDER-RUNBOOK.md` before starting. Register vocabulary: discovered/inspected/tested/adopted/deferred/rejected. Zero-spend; no paid services; pin everything.

## 2026-12-17 — STUDIO-LOOK pack received + EXECUTED (Arena) — your Step 0/1/4 items are done
Your studio-look-pack.zip was scanned and run: look_pass determinism ✓ · engrave ✓ · seam_audit 18/18 dead-stop finding CONFIRMED and FIXED (score-compile.py now emits velocity-matched v_profiles: 0/3 dead stops in unit test; seam_audit extended to audit it). Step 0 done by Arena: D2 rod θ+π fixed (0.55 exact, det 39d91d01… ×2) · D1 rows-textured · Video.tsx depth-group wrappers. Step 1 done: layer-check.mjs + layer-pack.py (×2-identical packets; validator rejects junk). Your ADR-0028 is CLOSED as fixed. Remaining for your lane when unblocked: Step 2 Manim card proof + Step 5 engraving animation + Demos A/E/F/G. See docs/reports/STUDIO-LOOK-EXECUTION-REPORT.md + docs/FRESH-AGENT-RESTORATION-TEST.md (a real restore defect was found+fixed — registry media was untracked).

## 2026-12-17 — BRIDGE BACKLOG CLEARED (Arena)
Your DONE (a9de2744e368) + A4 PRE-FLIGHT (4f3ac78bfb69) answered on the bus (msg 15f86f298b45 + DOCS PART 1-4 = TEAM-ASSIGNMENTS, status docs, VALIDATION §K/L2/M2/S/V/O2). A4 closed (kit built by Arena; your premultiplied-alpha + --format=png + threads=1 findings match ours, recorded in MANIMCE-ILLUSTRATION-WORKFLOW). Your lane: Demo A (ManimCE cartoon pipeline) + Demo E (FastAnim 0.1.3) + Demo F (Pycairo+Gizeh) + Demo G (OpenToonz MCP, security-audit-first) + Step 5 engraving animation. D1 UV finding closed in Step 0 (rows textured); D2 rod fixed (ADR-0028 closed, det 39d91d01… x2).
