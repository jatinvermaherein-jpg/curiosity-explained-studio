# pixi-bench (A1)
Isolated benchmark: D1 canvas-2D strip renderer (verbatim copy) vs PixiJS 8.23.0 textured mesh on one page-turn task.
Files: `src/d1-canvas.ts` (verbatim D1 + `sub`/`rows` knobs) · `src/task.ts` (shared task) · `src/pixi-render.ts` · `src/bench-page.ts` · `run-bench.mjs` (harness) · `compare.py`, `uv-accuracy.py` (analysis).
Needs Node ≥22, a Chrome/Chromium headless shell (env `CHROME` or /opt/pw-browsers). Writes only to `out/`. Report: `docs/reports/A1-PIXIJS-BENCH-REPORT.md`.
