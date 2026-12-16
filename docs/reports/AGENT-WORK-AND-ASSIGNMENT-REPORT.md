# AGENT WORK & ASSIGNMENT REPORT — 2026-12-16

_Org (ADR-0022): Studio Owner → **Arena (Production Lead)** → **Claude 1 / Claude 2 (Development Collaborators)**. Both collaborator sides ride ONE logical bridge surface (bus lanes `claude` / `claude-b`); Arena integrates all contributions and is accountable for the integrated result._

## 1. Responsibility matrix

| Agent | Current assignments | Completed work | Active work | Blockers |
|---|---|---|---|---|
| **Arena** | D3 water-cycle build (owner) · integration & acceptance of collaborator output · architecture coordination · Colab direct integration · ASoIaF pack (done today) | D1 (3 visual passes, accepted) · D2 rev-2 cinematic + battery 8/8 · D3 kit rev-7 (M1–M6) · MK-1..MK-6 · Colab C1–C4/C6/C7 · ManimCE bench · iArt skills install · memory/docs sweep 2026-12-16 | D3 M7 (seg re-render → MK-5b chain) → M8/M9 | SEC-1 owner FLIP; C5 GPU test = owner order (skipped) |
| **Claude 1** | **A1** PixiJS bench (`experiments/pixi-bench/`) · **A3-1** gear/crank test scene (`scene-gearcrank.ts`) · **A4** ManimCE scientific components (NEW, sequenced after A1) | REMOTION-KIT v1 motion review (bus `b2112269d85f`, transcribed to `docs/reports/REMOTION-KIT-V1-MOTION-REVIEW.md`) · Session-002 architecture review (21 findings) | A1 + A3-1 (queued; lane at usage limit, owner-confirmed) | repo access (was blocked `bde8275a60f9`) — **cleared by owner** via materials zip; now = usage limit only |
| **Claude 2** | **A2** external-skills integration (items 2 + report wrap) · **A3-2** dial/lever scene + motion review (`scene-diallever.ts`, `A3-CLAUDE-2-MOTION-REVIEW.md`) · **A5** reusable 2.5D visual components (NEW) | Session-002 skill audit (3 parts) · A2 items 1 & 3 DONE-PARTIAL (bus `781ab1c2ea52`) · A2 ACK (`c3942fe66a6d`) | A2 wrap + A3-2 (queued; lane at usage limit) | usage limit |

## 2. File ownership (nobody writes outside theirs without asking Arena)
| Owner | Paths |
|---|---|
| Arena | `production/kits/**` scene masters, `src/kernel/**` (all kernels), `docs/**`, root records, `infrastructure/**`, `tools/emit-sidecar.mjs`, `production/engine/**` |
| Claude 1 | `experiments/pixi-bench/**` · `production/kits/mechanism-kit/src/tests/scene-gearcrank.ts` · `docs/reports/A1-PIXIJS-BENCH-REPORT.md` · (A4) `production/kits/manim-science-kit/**` (new, when released) |
| Claude 2 | `production/kits/mechanism-kit/src/tests/scene-diallever.ts` · `docs/reports/A3-CLAUDE-2-MOTION-REVIEW.md` · `docs/reports/EXTERNAL-SKILLS-INTEGRATION-REPORT.md` · `registry/skills.md` (drafts; Arena commits) · (A5) `docs/reports/A5-COMPONENT-LIBRARY-REPORT.md` + proposed component specs |

## 3. NEW assignments issued 2026-12-16 (implementation, not review)

### A4 — Claude 1 — ManimCE scientific-animation components (sequenced after A1)
- **Outcome:** a small `manim-science-kit` proving ManimCE as the studio's scientific-graphics lane: ≥3 reusable scenes (e.g. labelled cross-section diagram, process/flow loop, graph-and-curve explainer) rendered via Cairo CPU, deterministic double-render, MK-5b-compatible silent segments (1080×1920, 30 fps, libx264 crf≤18).
- **File ownership:** `production/kits/manim-science-kit/**` (new dir; no writes elsewhere).
- **Acceptance:** scene list + render commands + measured wall/RAM (compare `docs/RENDER-BENCHMARK-BASELINE.md`); determinism sha256 ×2; stills proving legibility (85-char caption law N/A — diagram labels ≤3 words); honest limits section; verdict on Remotion/Reelforge integration path (segment handoff per `docs/REELFORGE-REMOTION-CONTRACT.md`).
- **Dependencies:** ManimCE 0.22.1 at `/home/user/.manim-tools` (Cairo bench = `experiments/manim-bench/`, deterministic `d1349a6a`).
- **Tests:** double-render diff + frame-0 thumbnail + no-leak probe (D2 battery methods).
- **Handoff:** report `docs/reports/A4-MANIM-SCIENCE-REPORT.md` + bus `DONE:` message.

### A5 — Claude 2 — Reusable 2.5D visual-component library (with A3-2 wrap)
- **Outcome:** extract the *proven* visual systems from the accepted D1/D2/D3 work into a written component contract + minimal reference implementations: cast-shadow pass, material-gradient primitives (brushed brass / wood / paper), DOF edge treatment, deterministic grain, split-tone grade block, page/plate texture motifs. No new engine — components must be implementable in existing Remotion/canvas-2D lanes.
- **File ownership:** `docs/reports/A5-COMPONENT-LIBRARY-REPORT.md` + `production/kits/component-spikes/**` (spike code only).
- **Acceptance:** component inventory with source citations (which accepted demo proved each); one spike render demonstrating ≥3 components composed; determinism check; integration notes for both lanes; NO modifications to accepted kits.
- **Dependencies:** register §K/§L visual-system notes; `docs/doctrine/ART-STYLE.md`.
- **Tests:** deterministic double-render of the spike; visual review by Arena before any adoption.
- **Handoff:** report + bus `DONE:` message.

### Sequencing & parallelism
- Parallel tracks: Claude 1 = A1 → A4 · Claude 2 = A2 wrap → A3-2 → A5 · Arena = D3 M7–M9 → MK-7..9 → integration reviews.
- No conflicts: all paths disjoint. No idle work: every lane has implementation work queued, not just reviews.
- Both collaborator lanes are currently at platform usage limits (owner-confirmed). Assignments are **delivered now** (bus + outbox + this doc) so they resume into them without re-briefing.

## 4. Queue state (bus, verified HTTP 200 today, 30 messages served)
Live work orders on the bus: `6f4b9aacc507` (→claude: A1+A3-1), `a0719ee4227a` (→claude-b: A2+A3-2), plus today's A4/A5 posts. Inbox rule standing: every work order states "in inbox and provided every docs (mcp work i mean) — read docs for everything".

---
> **DATED SNAPSHOT — superseded in parts (2026-12-16 late doc audit).** Later same-day events: D3/D4/D5 built + batteried (D3 PASSED w/ quality-compromise caveat; D2 F1–F3 + D3 C1–C5 corrections executed) · MK-7/8/9 delivered · **C5 GPU TESTED PASS on Tesla T4** (owner released the lane; the "C5 skipped/owner-gated" lines above are historical) · ADR-0023 amendment: operative runtime-share = **50/50**, 80/20 = future option only. Live state: `CURRENT_STATE.md` + `docs/VALIDATION-REGISTER.md` + `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.
