# Pencil2D ↔ OpenToonz — routing addendum (directive Part 9)

**Date:** 2026-12-20 · **Evaluator:** Arena · **Purpose:** when a video needs traditional hand-drawn raster work, which engine routes where — decided now so the decision is not re-litigated under deadline.

## Comparison (as inspected)
| Dimension | Pencil2D v0.7.2 | OpenToonz |
|---|---|---|
| Licence | **GPL-2.0** — distribution obligations if bundled | **BSD-3-Clause** — permissive |
| Project format | `.pclx` = open ZIP (PNG + XML) — **agent-writable, measured** | `.tnz` scene + XML/plist (complex, less documented) |
| Headless story | AppImage CLI export documented (unverified here); xvfb-run per vendor | gproc/headless Debian feasibility **unknown** (ledger blocker stands) |
| Programmatic ecosystem | pencil2d-mcp (MIT, audited 2026-12-20: NOT approved as MCP; library OK w/ mitigations) | OpenToonz MCP (konkomaji, MIT declared — **full security audit still required**, unreviewed) |
| Fit to our stack | bitmap-keyframe import to our kernel/look pipeline = clean interop | scan/cleanup + FX nodes = stronger for paper-scan pipelines |
| Determinism | fallback path measured deterministic (camera fidelity absent in fallback) | unverified |

## Routing verdict (binding until a video re-opens it)
1. **Default when a hand-drawn raster need appears: Pencil2D** — open format interop (extract `data/*.png` from `.pclx` → our pipeline), smaller surface, audited tooling exists (library-grade). Native render must be TESTED at that point.
2. **OpenToonz routes only if the workload is paper-scan/cleanup/FX-node** (its native strengths) — and only after (a) headless feasibility test, (b) MCP security audit (konkomaji) if any agent integration is proposed. Licence advantage (BSD-3) matters only if bundling — which we don't do.
3. **Both stay DEFERRED in the engine ledger** (owner law: no new engine/kit until a video needs it). ManimCE + kernels remain the production path in all cases; hand-drawn raster would feed parts (frames/stills), never replace the kernel motion authority.
4. Pencil2D MCP: see `docs/PENCIL2D-MCP-SECURITY-AUDIT.md` (NOT approved as server; library-only w/ M1–M3). OpenToonz MCP: audit not started — do not connect.
