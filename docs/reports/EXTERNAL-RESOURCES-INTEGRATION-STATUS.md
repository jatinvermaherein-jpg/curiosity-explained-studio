# EXTERNAL RESOURCES & INTEGRATION STATUS — 2026-12-16

_Stages: 1 Discovered · 2 Source-inspected · 3 Licence-verified · 4 Approved · 5 Installed · 6 Integrated-Arena · 7 Integrated-Claude 1 · 8 Integrated-Claude 2 · 9 Runtime-tested · 10 Used in a production task. "Exists in repo" ≠ "agent can use it"._

| Resource | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Verdict / state |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **iArt Motion Skills ×7** (animated-infographic, animation-principles, chart-animation, explainer-video, javascript-animation, motion-art-direction, remotion-video; MIT) | ✓ | ✓ | ✓ MIT | ✓ | ✓ `.claude/skills/` | ✓ discovery verified | pending runtime check | ✓ discovery (A2 item 1) | discovery only | — | **INSTALLED**; first production use = A4/A5 candidates |
| **Official Remotion skills** (`remotion-dev/skills`) | ✓ | ✓ | ✗ **no LICENSE found** | ✗ | — | — | — | — | — | — | **REJECTED for install — REFERENCE ONLY** (public ≠ licensed) |
| **Community Remotion skill** (`haidrrrry/claude-remotion-skill`) | ✓ | in progress (A2 item 2, Claude 2) | pending | — | — | — | — | — | — | — | licence + duplication check queued |
| **GSAP** | ✓ | ✓ | ✓ proprietary, no charge | ✓ REFERENCE | — | — | — | — | — | — | orchestration reference only; never redistributed |
| **PixiJS** | ✓ | ✓ (MeshPlane-class curl inspected) | ✓ MIT expected (A1 must verify authoritative file) | pending A1 numbers | — | — | — | — | — | — | Experiment B assigned (A1); adoption evidence-gated |
| **Awesome-Claude-video-skills set** (anatomy MIT, anidoodle Apache-2.0, cinematic-skill MIT, huashu-art-motion MIT, stick-scene MIT, lemo-opuscar MIXED, algorithmic-art VAPOURWARE) | ✓ | ✓ (source-audit 3 parts, Claude 2) | ✓ per-file | partial | arena-side repos pinned `productions/reference/skills/` | ref | ref | ref | — | — | anatomy = mechanism reference; anidoodle = engine present, provisioning authorized post-audit; huashu = grammar docs adopted; stick-scene = QC taxonomy adopted; **lemo-opuscar docs NON-COMMERCIAL = reference only**; algorithmic-art = rejected (stub) |
| **ManimCE 0.22.1** | ✓ | ✓ | ✓ MIT | ✓ (Cairo CPU first) | ✓ isolated `.manim-tools` | ✓ bench | A4 assigned | — | ✓ bench deterministic | — | scientific-graphics lane; A4 = first kit |
| **Remotion MCP App** | ✓ | ✓ | — | ✗ | — | — | — | — | — | — | **REJECTED** — hosted MCP endpoint excluded unless billing-free-proven (zero-spend) |
| **Remotion Media MCP** (`stephengpope/remotion-media-mcp`) | ✓ | ✓ code-path | ✓ MIT | techniques only | — | — | — | — | — | — | **KIE API = PAID → never invoke** (ADR-0020); QC/timing code review only |
| **Agent Video Toolkit** (`digitalsamba/agent-video-toolkit`) | ✓ | A2 item (queued) | ✓ MIT | selective | — | — | — | — | — | — | selectively reusable QC/timing techniques — evaluation queued |
| **Official Google Colab CLI** (`googlecolab/google-colab-cli` v0.8.1, Apache-2.0) | ✓ | ✓ | ✓ | ✓ | ✓ pinned `/home/user/.colab-tools` + shim | ✓ C1–C4/C6/C7 | — | — | ✓ T4 ×4, artifact sha-identical | C3 first test | **WORKING direct Arena→Colab path** |
| **Official Google Colab MCP** (`googlecolab/colab-mcp`) | ✓ | ✓ | ✓ Apache-2.0 | fallback only | — | — | — | — | — | — | C8 fallback if CLI path breaks; not needed now |
| **wstcpyt/manim-mcp · paulnegz/manim-mcp** | ✓ | ✓ | — | ✗ | — | — | — | — | — | — | **REJECTED** (insecure / ManimGL) |
| **news-documentary-video-skill · video-talkcraft** | ✓ | ✓ | ✓ BY-NC-SA / PolyForm NC | ✗ | — | — | — | — | — | — | **REJECTED — non-commercial licences, permanently excluded** |
| **Met / Smithsonian CC0 art** | ✓ | ✓ | ✓ CC0 | ✓ | — | — | — | — | — | — | adopted source class for real-plate needs |
| **StPageFlip / openpageflip, turngl / XBPageCurl, tuxbooks#292** | ✓ | ✓ | mixed/unlicensed | ✗/ref | — | — | — | — | — | — | fold/curl REFERENCE benchmarks only; 3D-BOOK-READ + Motion Canvas + Rive + Rapier = rejected/deferred (register) |

## Newly discovered / newly actionable (this cycle)
1. **ManimCE deterministic Cairo bench** (`d1349a6a` / `388e57b7` ×2) upgrades ManimCE from "candidate" to **TESTED lane** — A4 builds the first production components.
2. **google-colab-cli proven end-to-end** (sha-identical artifacts) — the free-compute GPU lane is real; mailbox demoted to fallback.
3. **hydro-kernel 28/28** demonstrates the pattern for phenomenon kernels (pure fns + tsc-strict suites) others can copy.

## Practical capabilities already added to the agents
- **Arena:** direct Colab execution (bounded jobs), deterministic CPU render stack (Remotion + frame-bake + ffmpeg), Drive recovery layer, MK-5b assembly chain, image-gen asset foundry.
- **Claude 1:** full motion-review capability demonstrated (REMOTION-KIT review caught parallax inversion + seam issues at code level); assigned build lanes (PixiJS bench, mechanism test scenes).
- **Claude 2:** source-level licence/security auditing (3-part skill audit), materials verification; assigned build lanes (component library, dial/lever scene).
- **Rule enforced:** no agent may claim a skill usable merely because files exist — discovery evidence per runtime (A2 item 1 pattern).

---
> **DATED SNAPSHOT — superseded in parts (2026-12-16 late doc audit).** Later same-day events: D3/D4/D5 built + batteried (D3 PASSED w/ quality-compromise caveat; D2 F1–F3 + D3 C1–C5 corrections executed) · MK-7/8/9 delivered · **C5 GPU TESTED PASS on Tesla T4** (owner released the lane; the "C5 skipped/owner-gated" lines above are historical) · ADR-0023 amendment: operative runtime-share = **50/50**, 80/20 = future option only. Live state: `CURRENT_STATE.md` + `docs/VALIDATION-REGISTER.md` + `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.
