# SKILL UTILISATION REGISTER (permanent)

_Authorized by owner master governance update 2026-12-16 §3.3. One row per approved skill: name · source · version/commit · licence · which agents can discover it · intended use · **actual tasks used in** · implementations contributed · test evidence · status. Evidence law: "used in" rows require proof — empty = honestly "no recorded use yet". Install nothing irrelevant; never fabricate utilisation statistics._

**Stage vocabulary (owner §3.1):** DISCOVERED · SOURCE-INSPECTED · LICENCE-VERIFIED · SECURITY-REVIEWED · APPROVED · INSTALLED · INTEGRATED · RUNTIME-TESTED · PRODUCTION-VALIDATED · DEFERRED · REJECTED · PERMISSION-RESTRICTED.

## A. Installed agent skills — `.claude/skills/` (7 × iArt, MIT, commercial OK)

| Skill | Source | Licence | Discoverable by | Intended use | Actual recorded use | Status |
|---|---|---|---|---|---|---|
| iArt skill set (7 files) | iArt public release (session install 2026-12-15) | MIT | Arena + Claude 1 + Claude 2 (`.claude/skills/`) | image/asset generation assist, art-direction consistency | visual QC pipelines of ASoIaF pack used the SKILL-DERIVED QC discipline (crumb lists) — skill files themselves consulted during ASoIaF kit authoring [User-directed install; per-file call logs not kept] | **INSTALLED** (per-file usage evidence to be logged from next task onward) |

## B. Evaluated skills/tools — not installed

| Skill/Tool | Source | Licence | Decision & reason | Status |
|---|---|---|---|---|
| remotion-dev/skills (agent skills) | github.com/remotion-dev/remotion packages/skills | **no licence found inside skills package** (append-only correction 2026-12-16: earlier register inference of repo-licence coverage superseded — skill files' licence UNVERIFIED) | reference-only reading for kit authoring patterns | **DEFERRED** (licence unverified) |
| GSAP skills | github.com/greensock/gsap-skills | GSAP Standard No-Charge (not OSI; Webflow terms; AI-gen code permitted) | reference only; any adoption needs written decision + fresh terms review | **DEFERRED** |
| pixijs-skills | github.com/pixijs/pixijs-skills | MIT | bundle with A1 PixiJS benchmark (Claude 1) | **DISCOVERED** |
| Manim extensions/skills | (search ongoing per charter §3) | — | A4 manim-science-kit may surface candidates | **DISCOVERED** (register when found) |
| news-documentary-video-skill | public repo | BY-NC-SA | **excluded** — non-commercial licence incompatible with commercial production | **REJECTED** |
| video-talkcraft | public repo | PolyForm NC | **excluded** — non-commercial | **REJECTED** |
| wstcpyt/manim-mcp | github | n/a | **excluded** — insecure MCP | **REJECTED** |
| paulnegz/manim-mcp | github | n/a | **excluded** — insecure MCP | **REJECTED** |

## C. Utilisation logging protocol (from this document's creation)

1. Before using any approved skill in a task, the acting agent adds a "use" line to the row: task ID + what it contributed.
2. After the task, add test evidence (file path / commit) or mark the contribution "no measurable effect".
3. A2 (Claude 2) skill-integration report feeds this register — Arena commits its findings; rows update via append-only corrections.
4. Reconciliation happens at each Lab checkpoint: rows with no use after N cycles are re-triaged (keep installed vs defer), never deleted silently.

## D. Reconciliation 2026-12-16 (late doc audit) — "are all skills merged?" = NO, honestly
| Class | Count | Detail |
|---|---|---|
| PRODUCTION-VALIDATED external skills | **0** | nothing external has passed the full ladder into a shipped deliverable |
| ADOPTED PATTERN (docs-level) | 2 | stick-scene QC taxonomy · huashu film_gate/subzone_gate philosophy (candidate INTEGRATE rows in A2 audit; not yet run) |
| INSTALLED (7 × iArt MIT) | 7 | per-file call logging starts from the next task (§A note) |
| LICENCE-CLEARED, reference-only | 1 | haidrrrry (MIT, needs rules diff) |
| TECHNIQUES-ONLY | 1 | digitalsamba (qc report-only rule) |
| DEFERRED (licence) | 2 | remotion-dev/skills (no licence) · GSAP (proprietary terms) |
| REJECTED | 4 | 2 × non-commercial + 2 × insecure MCP |
| PENDING | 2 | pixijs-skills (bundles with A1 — now Arena's) · Manim extensions (A4 may surface) |
Standing owner law holds: **do not claim every skill has been integrated.**

## 2026-12-16 — A4 ManimCE kit + hybrid engine: 6 SKILLS APPLIED (techniques only)

| Skill | What was borrowed | Where it landed | Depth |
|---|---|---|---|
| playwright (timing canon) + js-timing | entry 0.5–1.2 s · stagger 0.04–0.12 s | `fusion/gsap-choreo.mjs` CANON | full (timing law) |
| remotion-advanced-animations | never-fully-stops loop law | S2 flow pulses | full |
| remotion-quality | one focal action per beat | S1 spark sweep | full |
| photoshop | 5-layer depth → 3-layer adapt | scenes + journal dressing | partial |
| heygen (V2/day-timing) | ≤3-word labels, ≥1 s on screen | all 3 scenes | full |
| digitalsamba (techniques) | still-strip QC every stage | `still/*` strips | partial — **`qc.py --fix` FORBIDDEN, never used** |

External-skills integration count unchanged: 0 at PRODUCTION-VALIDATED (these are technique adoptions, not integrations).
