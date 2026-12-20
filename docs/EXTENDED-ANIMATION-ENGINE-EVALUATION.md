# EXTENDED ANIMATION ENGINE EVALUATION — living ledger

**Status vocabulary (register law):** DISCOVERED → INSPECTED → TESTED → ADOPTED / DEFERRED / REJECTED. A demo with measured results is required for any TESTED verdict (directive Part 6 — never README-only).
**Directive source:** `docs/EXTENDED-ANIMATION-TOOLKIT-DIRECTIVE.md` (2026-12-16). **Owner of this ledger:** Arena.

## Candidates

| # | Candidate | Licence | Status | Blockers / notes | Demo |
|---|---|---|---|---|---|
| 1 | HyperFrames (heygen-com) | Apache-2.0 | DISCOVERED | **Node 22.19+ vs production Node 20.20.2 → isolated runtime mandatory**; no paid cloud features | Demo B |
| 2 | Motion Canvas | MIT | DISCOVERED | reopened per directive; compare vs Remotion | Demo C |
| 3 | Revideo (midrender) | MIT | DISCOVERED | maintenance warning — verify upstream activity, pin revision, no hosted Midrender | Demo D |
| 4 | FastAnim 0.1.3 | MIT | DISCOVERED | young project; pin 0.1.3; Python 3.13 + Rust deps to verify | Demo E |
| 5 | MotionPy | unknown | **IDENTITY UNCONFIRMED — DO NOT ADOPT** | PyPI motionpy = 0.0.0 (2022, robotics metadata); identify intended project first | — |
| 6 | Pycairo | LGPL-2.1/MPL-1.1 | DISCOVERED | native Cairo deps + licence obligations to verify | Demo F |
| 7 | Gizeh | MIT | DISCOVERED | Cairo dep; Python 3.13 compat | Demo F |
| 8 | OpenToonz | BSD-3-Clause | DISCOVERED | headless Debian feasibility unknown | Demo G |
| 9 | OpenToonz MCP (konkomaji) | MIT (declared) | DISCOVERED | **full security audit required** before any integration; 59 tools/214 tests = repo claims | Demo G |
| 10 | Pencil2D | GPL-2.0 | INSPECTED / DEFER | v0.7.2 current; NEVER bundle (GPL obligations); `.pclx` = open ZIP, agent-writable (measured 2026-12-20); native headless render unverified — `docs/PENCIL2D-EVALUATION.md` | Pencil demo |
| 11 | Pencil2D MCP (chriz-3656) | MIT (verified in wheel) | TESTED (fallback path) / **NOT APPROVED as MCP server** | Audit `docs/PENCIL2D-MCP-SECURITY-AUDIT.md`: F1 /tmp exec-scan · F2 silent fallback · F3 instruction channel; library-only LAB use w/ M1–M3; fallback IGNORES camera keys (measured) | Pencil demo |
| 12 | ManimCE SVG cartoon pipeline | MIT | IN PROGRESS (Demo A) | character-part mapping discipline (no blind svg[i]) | Demo A |
| 13 | manim-voiceover | MIT | DISCOVERED | SoX native dep; WAV authoritative — complementary only | — |
| 14 | manim-slides | MIT | DISCOVERED | optional; never required for ordinary rendering | — |

## ManimCE expansion (Part 1) — workstream status
SVG cartoon assets: PENDING · PNG/raster layers: PENDING · cartoon motion (squash-and-stretch = geometry, not rate functions): PENDING · voiceover evaluation: PENDING · slides evaluation: PENDING. Workflow doc: `docs/MANIMCE-ILLUSTRATION-WORKFLOW.md` (to create with Demo A).

## Demo results (fill as measured; recommendation required per demo)
| Demo | Result | Recommendation |
|---|---|---|
| A — ManimCE cartoon | PENDING | — |
| B — HyperFrames | PENDING (isolated runtime) | — |
| C — Motion Canvas | PENDING | — |
| D — Revideo | PENDING | — |
| E — FastAnim | PENDING | — |
| F — Pycairo + Gizeh | PENDING | — |
| G — OpenToonz MCP | PENDING (feasibility first) | — |
| Pencil demo — Pencil2D + MCP | 2026-12-20 library probe: build 0.01 s · det GIF `7c773709…` ×2 · camera-fidelity FAIL (fallback ignores keys) | DEFER both · MCP server NOT approved · routing `docs/PENCIL2D-OPENTOONZ-ROUTING.md` |

## Compatibility matrix (fill during tests)
| Dimension | HyperFrames | Motion Canvas | Revideo | FastAnim | Pycairo | Gizeh | OpenToonz | Pencil2D |
|---|---|---|---|---|---|---|---|---|
| Runs on Debian headless | ? | ? | ? | ? | ? | ? | ? | | ◐ fallback YES (measured) / native unverified |
| Deterministic output | ? | ? | ? | ? | ? | ? | ? | | ◐ fallback YES (sha x2) / native unverified |
| CPU/RAM measured | ? | ? | ? | ? | ? | ? | ? | | 0.11 s / 3 f 320x240 (fallback) |
| Pipeline assembly fit | ? | ? | ? | ? | ? | ? | ? | ? |
