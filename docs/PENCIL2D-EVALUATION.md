# Pencil2D Evaluation — engine addendum (directive Part 9)

**Date:** 2026-12-20 · **Evaluator:** Arena · **Versions pinned:** Pencil2D v0.7.2 (official, pencil2d.org, last updated 2026-03-13)
**Verdict:** **DEFER** (INSPECTED, engine-not-executed). Solid traditional-2D raster suite with a real headless CLI story, but (a) no current video needs it (owner law: no new engine/kit until a video needs it), (b) native headless rendering unverified on this host (AppImage not run), (c) GPL-2.0 distribution obligations if ever bundled. Re-evaluate when a hand-drawn raster workload appears.

## Identity
- Pencil2D — established open-source traditional 2D animation suite (bitmap + vector + sound + camera layers). **GPL-2.0**.
- Project format `.pclx` = standard ZIP (`main.xml` with `<!DOCTYPE PencilDocument>`, bitmap keyframes as lossless PNG `data/001.001.png`, vectors as `.vec` XML, `data/palette.xml`) — **no proprietary lock-in**; format is agent-writable (proved by pencil2d-mcp audit probe: valid project built in 0.01 s by a third-party library).
- Headless story: official Linux AppImage (v0.7.2+) contains a software rasterizer + internal FFmpeg plugin and documents CLI export; Fedora packaging notes `ffmpeg-free` codec limits (H.264 needs OpenH264/RPM Fusion).

## Measured results
| Step | Result |
|---|---|
| Engine inspection (docs + packaging) | ✅ v0.7.2 current stable; distro packages (apt/pacman/dnf/flatpak/FreeBSD) |
| Native AppImage headless render | ⬜ **NOT RUN on this host** — no GUI/display budget spent; no video needs it yet |
| `.pclx` format programmability | ✅ **MEASURED via pencil2d-mcp 0.3.0 probe** (see `docs/PENCIL2D-MCP-SECURITY-AUDIT.md`): create → validate "valid" → PNG/GIF export all work; GIF deterministic (sha `7c77370910da438e` ×2) |
| GPL-2.0 obligations review | Distribution of Pencil2D itself (or a bundled derivative) triggers source-offer obligations. **We never bundle it**; user-machine optional install = user's own act. |

## Compatibility matrix (our dimensions)
| Dimension | Pencil2D (native) | Note |
|---|---|---|
| Runs on Debian headless | ⬜ unverified (AppImage CLI documented; needs xvfb-run per vendor docs) | Pillow-path fallback of its MCP tooling IS verified (separate doc) |
| Deterministic output | ⬜ unverified native / ✅ fallback path measured | |
| Fits spec-driven pipeline | ◐ `.pclx` writable programmatically; authoring is GUI-anchored | |
| Licence | GPL-2.0 — **never bundle in a release package** | |

## Recommendation
1. **Routing:** stays DEFERRED in the engine set. ManimCE remains the production-approved 2D canvas; kernels remain the motion authority. No install in stable tooling.
2. When a video needs hand-drawn raster FX (roughs, smears, traditional inbetweens): candidate path = author in Pencil2D (user machine) → extract PNG frames (`data/*.png` from `.pclx`) → our kernel/look pipeline. Trigger a re-evaluation then (native headless render test + determinism pass required for TESTED).
3. Keep the `.pclx` format knowledge (registered here) — it is the cheapest interop surface.
