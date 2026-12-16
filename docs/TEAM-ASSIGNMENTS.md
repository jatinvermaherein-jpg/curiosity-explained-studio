# TEAM ASSIGNMENTS — Arena → Claude 1 / Claude 2 (living document)

_Rule of engagement: each assignment states owner, scope, file ownership (nobody writes outside theirs without asking Arena), acceptance criteria, expected output. Report completion + blockers to Arena via the shared repo/bus. Both lanes share one bridge — serialise handoffs._

## A1 — Claude 2 (REALLOCATED 2026-12-16 per owner directive — PixiJS/2.5D/mesh lane) — PixiJS Experiment B numeric benchmark [OPEN → ARENA PICKS UP 2026-12-16: both lanes blocked on usage limits]
> Reallocation note: A1 moves from Claude 1 → Claude 2 (owner: "Claude 2: PixiJS and 2.5D experimentation, mesh deformation"). A1 never started (no `experiments/pixi-bench/` yet) — no work is lost. Claude 1's primary lane = A4 + A6.
- **Scope:** isolated benchmark `experiments/pixi-bench/` (new dir; NO writes to `production/kits/**`): compare the D1-style canvas-2D strip-mesh renderer vs PixiJS textured mesh on one identical page-turn/mesh task. Measure: render time, peak RSS, determinism (double-render sha256), visual diff of sampled frames, perspective control fidelity, integration complexity notes.
- **Acceptance:** benchmark script runnable headless; results table + honest verdict (adopt/defer with numbers); PixiJS pinned version + licence recorded (MIT); nothing imported into production until Arena integrates.
- **Context:** baseline numbers in `docs/RENDER-BENCHMARK-BASELINE.md` (D1 seg 225f ≈127–138 s / ~500 MB / 1.7 fps). Kernel reference: `production/kits/antique-book-kit/src/kernel/`.

## A2 — Claude 2 — External skills integration + discovery verification [✅ DELIVERED 2026-12-16 — report `docs/reports/EXTERNAL-SKILLS-INTEGRATION-REPORT.md` committed (bus 781ab1c2ea52 + c289a4d8460b); verdicts absorbed into `registry/skills.md`]
- **Scope:** Workstream C. iArt MIT packs already installed by Arena in `.claude/skills/` (7 packs) — verify discovery from your side (list what your runtime sees), run one representative micro-task citing `explainer-video` + `animation-principles` SKILL.md guidance, and report. Then evaluate (do NOT copy) `remotion-dev/skills` (NO LICENSE found — reference-only), `haidrrrry/claude-remotion-skill` (check licence + duplication), `stephengpope/remotion-media-mcp` (MIT; KIE API = paid → code-path review only), `digitalsamba/agent-video-toolkit` (MIT; selectively reusable QC/timing techniques). Update `registry/skills.md` + draft `docs/reports/EXTERNAL-SKILLS-INTEGRATION-REPORT.md`.
- **Acceptance:** discovery evidence per skill; licence verdicts from authoritative files; security audit of anything installed; zero non-commercial content (news-documentary-video-skill, video-talkcraft = EXCLUDED); no paid service invoked.

## A3 — RELEASED 2026-12-15 — split as agreed [Claude 2 half ✅ DELIVERED 2026-12-16 (scene-diallever.ts sha `f6d0f55b…` + tests 9/9 + depth-audit 0 FAIL + INTERIM review); **Claude 1 half (scene-gearcrank.ts) STILL OUTSTANDING**]
- **Claude 1:** gear-train + crank-slider test scene against `production/kits/mechanism-kit/src/kernel/mech-kernel.ts` (36/36 tests green). Own `production/kits/mechanism-kit/src/tests/scene-gearcrank.ts` ONLY.
- **Claude 2:** dial/lever/linkage test scene + motion-quality review of Claude 1's scene. Own `production/kits/mechanism-kit/src/tests/scene-diallever.ts` ONLY (review = report file `docs/reports/A3-CLAUDE-2-MOTION-REVIEW.md`).
- **Acceptance:** every part = pure function of θ(t) (coupling registry entries per part), depth-order clean (`tools/depth-audit.mjs` on your scene table), no writes outside assigned scene files; deterministic pose at fixed θ (pose snapshot test); report before any merge to scene.ts.
- **Context:** accepted scene reference `src/scene.ts` rev-2 (read-only for you); visual standard = cinematic rev-2 (materials/cast shadows/DOF/grade are Arena's systems — reuse patterns, do not modify).

## A4 — Claude 1 — ManimCE scientific-animation components (ASSIGNED 2026-12-16; sequenced after A1)
- **Outcome:** `production/kits/manim-science-kit/` — ≥3 reusable scientific scenes (cross-section diagram, process loop, graph explainer) via ManimCE 0.22.1 Cairo CPU, deterministic ×2, MK-5b-compatible silent segments (1080×1920@30, crf≤18).
- **File ownership:** `production/kits/manim-science-kit/**` ONLY + `docs/reports/A4-MANIM-SCIENCE-REPORT.md`.
- **Acceptance:** render commands + wall/RAM vs `docs/RENDER-BENCHMARK-BASELINE.md`; double-render sha256; legibility stills; **≥1 scene exported through the actual production chain (MK-5b: emit-sidecar → assemble.py → audio-verify) as proof**; honest limits; Remotion/Reelforge integration verdict per `docs/REELFORGE-REMOTION-CONTRACT.md`.
- **Dependencies:** `/home/user/.manim-tools` (bench `experiments/manim-bench/` = deterministic `d1349a6a`). **Tests:** double-render diff, frame-0 thumbnail, no-leak probe. **Handoff:** report + bus DONE:.

## A5 — Claude 2 — Reusable 2.5D visual-component library (ASSIGNED 2026-12-16; after A2 wrap + A3-2)
- **Outcome:** component contract + spike extracting PROVEN visual systems from accepted D1/D2/D3 (cast-shadow pass, material gradients, DOF edge, deterministic grain, split-tone grade, plate/paper texture motifs) — no new engine.
- **File ownership:** `docs/reports/A5-COMPONENT-LIBRARY-REPORT.md` + `production/kits/component-spikes/**` ONLY.
- **Acceptance:** inventory citing which accepted demo proved each component; one spike render composing ≥3; determinism check; integration notes for both lanes; accepted kits untouched. **Tests:** double-render determinism. **Handoff:** report + bus DONE: (Arena reviews before any adoption).

## A6 — WITHDRAWN (2026-12-16): explanatory-motion utilities idea moves to BACKLOG (owner lane split: Claude 1 = A1 → A4 with production-export demo; Claude 2 = A2 + A3-2 + A5). Re-issue only on owner word.

## Standing rules (all assignments)
Zero-spend (ADR-0020) · 2D/2.5D only (ADR-0018) · kernel scope = ADR-0016 + ADR-0021 only · tested-before-commit · experiments isolated · evidence labels mandatory · never modify `session-002-baseline` history or legacy files · secrets never exposed.


## LANE STATUS NOTE (2026-12-16, owner-confirmed): both collaborator lanes are BLOCKED on platform usage limits. Arena takes over queued work where feasible (A1 first) and keeps A4/A5 warm for lane resumption. Every work order keeps the mandated line: "in inbox and provided every docs (mcp work i mean) — read docs for everything".
