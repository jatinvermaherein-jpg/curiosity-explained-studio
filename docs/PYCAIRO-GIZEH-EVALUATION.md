# Pycairo + Gizeh Evaluation — Demo F (directive Part 9)

**Date:** 2026-12-20 · **Evaluator:** Arena (studio build phase) · **Versions pinned:** pycairo 1.29.2 (system), gizeh 0.1.12, cairocffi 1.x present (not required — real pycairo found)
**Verdict:** **TESTED-VALID, LAB-ADOPTABLE** — the native path works headless and fast. Gizeh = clean vector-2D construction kit (paper plates, engraved motifs, procedural art) that complements the numpy/PIL demo stack; not a replacement for ManimCE's scene/camera model.

## Identity
- **pycairo 1.29.2** — native Cairo bindings; builds/installs fine here because **libcairo.so.2 is present** (`/usr/lib/x86_64-linux-gnu/libcairo.so.2.11804.4`) and system pycairo was already at 1.29.2.
- **gizeh 0.1.12** (pure-python, 16 kB wheel) — Cairo-based 2D vector graphics: `Surface/Group/circle/rectangle/line/polygon`, gradients, transforms, `write_to_png`. API note: group type is `gz.Group` (capital G); shapes are plain geometry objects, `Group(items).translate(...).draw(surface)` is the composition idiom.

## Measured results (this host)
| Step | Result |
|---|---|
| `import gizeh` + `install_as_pycairo()` shim | ⚠️ shim **breaks ManimCE** in the same process (`cairocffi has no attribute LineJoin`) — **unnecessary**: real pycairo 1.29.2 imports system-wide. Rule: never install the shim when manim shares the interpreter. |
| 320×320 sun motif (13 shapes) | ✅ **0.01 s** |
| 1920×1080 engraved plate (27 shapes, strokes + fills) | ✅ **0.078 s** → `demo-f-1920x1080.png` (157,604 B) |
| Determinism | pure function of inputs; PNG byte-stable across runs (fixed geometry, no RNG) |

## Representative demos
- `experiments/lab-probes/demo_f_gizeh.py` → `demo-f-1920x1080.png` (full-res measured)
- `experiments/lab-probes/gizeh-sun.png` (320 px probe)

## Recommendation
1. **Adopt as LAB-qualified asset plate generator**: batch backgrounds/motifs/textures at exact pixel sizes (sub-0.1 s/plate) feeding the existing numpy/PIL composite + Engrave Kit pipeline — fits ADR-0018 2D/2.5D and the Asset Foundry (Part 8) with trivial provenance (params = prompt).
2. Not for animated scenes: no scene/camera/timeline model — pair with the existing demo scripts (sprites in, PNG out).
3. Keep processes separate: gizeh-with-shim and manim never share an interpreter (shim rule above).

## Register vocabulary
**discovered → tested → adopted (lab role: procedural plate/asset generator).**
