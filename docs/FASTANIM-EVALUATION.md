# FastAnim Evaluation — Demo E (directive Part 9)

**Date:** 2026-12-20 · **Evaluator:** Arena (studio build phase) · **Version pinned:** fastanim 0.1.3 (PyPI, 2026-10-24, Trusted Publishing, sigstore attested)
**Verdict:** **DEFER** — engine quality is real, but the 0.1.3 renderer (Rust/Vello → wgpu) **fails silently headless** on a GPU-less host. Re-evaluate on a GPU/display machine before any adoption. Not a stable-engine candidate in this environment.

## Identity
- `simonhdickson/fastanim` — "Animated math and code scenes in Python, in the spirit of manim". Rust engine, **Vello** (linebender) 2D GPU renderer, **Typst** typesetting (no LaTeX dependency). Myers-diff-based `transform_diff` keeps unchanged equation/code parts in place — the genuinely novel capability vs ManimCE.
- Licensing/attestations: PyPI Trusted Publishing via GitHub Actions (commit `40f7ec27…`). Wheel = `cp310-abi3-manylinux_2_28_x86_64` (59.6 MB). sdist 247.7 kB (`697f70e9…`).

## Measured results (this host: 2 vCPU, no GPU, Python 3.13)
| Step | Result |
|---|---|
| `pip install fastanim==0.1.3` | ✅ **abi3 wheel installs directly — NO rust toolchain needed** (the directive-era blocker "rust 1.88+/python3.13" applies to sdist only; DISPROVEN for the wheel path) |
| import + API surface | ✅ 0.14 s, 106 public names (factories `circle/text/math_tex/code/axes…`, anims `write/create/fade_in/transform_diff…`, `@scene` builder, CLI `python -m fastanim render/preview/still`) |
| CLI `render demo.py -o out.mp4` | ❌ **261-byte zero-frame MP4** (container header only; wall 17.7 s / CPU 0.86 s — the Rust renderer spun without rasterizing) |
| CLI `still --at 2s -o f.png` | ❌ no output file; silent hang 154 s, exit 2 |
| retry `WGPU_BACKEND=gl LIBGL_ALWAYS_SOFTWARE=1` | ❌ silent hang 60 s (timeout) |
| Canonical usage (PyPI README) | `title = s.add(text(...)); s.play(write(title))` — `s.add()` returns the animatable handle. Hand-written usage that passes factory output straight to `fade_in()` raises `not an instance of 'Mobject'` — **usage error, not an engine defect** (recorded to prevent re-litigating). |

## Representative demo
`experiments/lab-probes/demo_e.py` (text + circle + `write/create/rotate/transform_diff`) — **rebuilt 2026-12-20** from the canonical usage above (original source lost to /tmp wipe; DECISION: rebuild-and-reprobe over restore-point, since the doc spec was complete). Reprobe on this host reproduced the failure signature exactly: `demo-e.mp4` = **261 bytes** (zero-frame container), `python -m fastanim render` rc=1 with traceback → `demo-e-error.txt`. Ready to re-run on a GPU host.

## Recommendation
1. **Engine routing:** ManimCE remains the PRODUCTION-APPROVED 2D canvas; FastAnim = **LAB ONLY (deferred)** per runbook vocabulary. Do not install in the stable engine set.
2. The **`transform_diff` idea (Myers diff on semantic tokens)** is worth borrowing for Step 0b stills/type crossfades — record as an ADR-level technique note if pursued.
3. Re-test trigger: any GPU-equipped host (or a Vello software fallback shipping later) → re-run `demo_e.py`, measure fps/RAM, compare against ManimCE 16–21 ms/frame baseline.

## Register vocabulary
**discovered → tested → deferred** (functional API, non-functional headless rendering here).
