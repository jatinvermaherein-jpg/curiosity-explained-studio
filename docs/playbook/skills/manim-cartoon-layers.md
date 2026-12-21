---
name: manim-cartoon-layers
description: Use when making ManimCE illustrations, cartoons or science layers for compositing (SVG parts, squash-and-stretch, transparent export).
---
Pin manim 0.22.1; system libs libpango1.0-dev libcairo2-dev pkg-config (+dvisvgm for MathTex). Parts by `id_to_vgroup_dict` via a `load_parts()` that raises on missing ids; never `svg[i]`; remove parts by member identity. Squash/stretch: `restore()` then `stretch(1/s,0,about_point=contact)`, `stretch(s,1,about_point=contact)`; all poses pure functions of t; `rate_func=linear`. Frame 0 = full composition. Export `--format=png-sequence --transparent` (premultiplied alpha) + `layer.json`; mp4 with ffmpeg `-threads 1`. Reference implementation: demoA-pack (bean.svg, demoA_bean.py, run_demoA.sh).
