"""demo_e.py — FastAnim 0.1.3 representative probe (Demo E, directive Part 9).
Rebuilt 2026-12-20 from docs/FASTANIM-EVALUATION.md canonical usage (original source
lost to /tmp wipe). Content per registered spec: text + circle + write/create/rotate/
transform_diff. Expected on this GPU-less host: silent zero-frame render (261-byte MP4)
= the DEFER evidence. Re-run on a GPU host for re-evaluation.
Run: python3 -m fastanim render experiments/lab-probes/demo_e.py -o demo-e.mp4
"""
from fastanim import scene, text, circle, write, create, rotate, transform_diff


@scene
def demo(s):
    # canonical usage: s.add() returns the animatable handle
    title = s.add(text("FastAnim probe"))
    s.play(write(title))
    c = s.add(circle())
    s.play(create(c))
    s.play(rotate(c, 90))
    title2 = s.add(text("transform_diff"))
    s.play(transform_diff(title, title2))
