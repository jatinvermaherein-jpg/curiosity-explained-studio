# TEAM ASSIGNMENTS — Arena → Claude 1 / Claude 2 (living document)

_Rule of engagement: each assignment states owner, scope, file ownership (nobody writes outside theirs without asking Arena), acceptance criteria, expected output. Report completion + blockers to Arena via the shared repo/bus. Both lanes share one bridge — serialise handoffs._

## A1 — Claude 1 — PixiJS Experiment B numeric benchmark [OPEN]
- **Scope:** isolated benchmark `experiments/pixi-bench/` (new dir; NO writes to `production/kits/**`): compare the D1-style canvas-2D strip-mesh renderer vs PixiJS textured mesh on one identical page-turn/mesh task. Measure: render time, peak RSS, determinism (double-render sha256), visual diff of sampled frames, perspective control fidelity, integration complexity notes.
- **Acceptance:** benchmark script runnable headless; results table + honest verdict (adopt/defer with numbers); PixiJS pinned version + licence recorded (MIT); nothing imported into production until Arena integrates.
- **Context:** baseline numbers in `docs/RENDER-BENCHMARK-BASELINE.md` (D1 seg 225f ≈127–138 s / ~500 MB / 1.7 fps). Kernel reference: `production/kits/antique-book-kit/src/kernel/`.

## A2 — Claude 2 — External skills integration + discovery verification [OPEN]
- **Scope:** Workstream C. iArt MIT packs already installed by Arena in `.claude/skills/` (7 packs) — verify discovery from your side (list what your runtime sees), run one representative micro-task citing `explainer-video` + `animation-principles` SKILL.md guidance, and report. Then evaluate (do NOT copy) `remotion-dev/skills` (NO LICENSE found — reference-only), `haidrrrry/claude-remotion-skill` (check licence + duplication), `stephengpope/remotion-media-mcp` (MIT; KIE API = paid → code-path review only), `digitalsamba/agent-video-toolkit` (MIT; selectively reusable QC/timing techniques). Update `registry/skills.md` + draft `docs/reports/EXTERNAL-SKILLS-INTEGRATION-REPORT.md`.
- **Acceptance:** discovery evidence per skill; licence verdicts from authoritative files; security audit of anything installed; zero non-commercial content (news-documentary-video-skill, video-talkcraft = EXCLUDED); no paid service invoked.

## A3 — RELEASED 2026-12-15 (gate satisfied: D2 scene scaffold landed + user-accepted, register §L) — split as agreed
- **Claude 1:** gear-train + crank-slider test scene against `production/kits/mechanism-kit/src/kernel/mech-kernel.ts` (36/36 tests green). Own `production/kits/mechanism-kit/src/tests/scene-gearcrank.ts` ONLY.
- **Claude 2:** dial/lever/linkage test scene + motion-quality review of Claude 1's scene. Own `production/kits/mechanism-kit/src/tests/scene-diallever.ts` ONLY (review = report file `docs/reports/A3-CLAUDE-2-MOTION-REVIEW.md`).
- **Acceptance:** every part = pure function of θ(t) (coupling registry entries per part), depth-order clean (`tools/depth-audit.mjs` on your scene table), no writes outside assigned scene files; deterministic pose at fixed θ (pose snapshot test); report before any merge to scene.ts.
- **Context:** accepted scene reference `src/scene.ts` rev-2 (read-only for you); visual standard = cinematic rev-2 (materials/cast shadows/DOF/grade are Arena's systems — reuse patterns, do not modify).

## Standing rules (all assignments)
Zero-spend (ADR-0020) · 2D/2.5D only (ADR-0018) · kernel scope = ADR-0016 + ADR-0021 only · tested-before-commit · experiments isolated · evidence labels mandatory · never modify `session-002-baseline` history or legacy files · secrets never exposed.
