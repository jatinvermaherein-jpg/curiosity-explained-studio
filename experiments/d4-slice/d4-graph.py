from manim import *
import numpy as np

# --- D4 slice: lossless RGBA PNG-sequence export hook (native cairo buffer, no lossy intermediate) ---
# Env-gated: D4_PNG_OUT=<dir> dumps every queued frame as PNG via the segment writer's put() entry.
import os as _os
from PIL import Image as _Image
import manim.scene.scene_file_writer as _sfw
_D4_I = [0]  # module-global counter (one writer instance per partial segment — per-instance counters collide)
for _n in dir(_sfw):
    _c = getattr(_sfw, _n)
    if isinstance(_c, type) and hasattr(_c, 'put') and hasattr(_c, '_listen_and_write'):
        _orig_put = _c.put
        def _put_png(self, repeat, frame, _o=_orig_put):
            d = _os.environ.get('D4_PNG_OUT')
            if d:
                for _k in range(repeat):
                    _Image.fromarray(frame).save(f'{d}/{_D4_I[0]:05d}.png')
                    _D4_I[0] += 1
            return _o(self, repeat, frame)
        _c.put = _put_png
# --- end hook ---

config.frame_rate = 30
config.pixel_width = 1600
config.pixel_height = 900


class D4Graph(Scene):
    """D4 slice graph: labelled parabola + axes + point marker (transparent bg)."""
    def construct(self):
        ax = Axes(x_range=[-2.2, 2.2, 1], y_range=[-0.5, 4.5, 1],
                  x_length=8, y_length=5.6, axis_config={"stroke_width": 3, "color": "#3A2818"})
        graph = ax.plot(lambda x: 0.55 * x * x, x_range=[-2.05, 2.05], color="#8A2B1E", stroke_width=5)
        lab = Text("y = 0.55 x^2", font_size=40, color="#2E1D10").to_corner(UR).shift(DOWN * 0.6 + LEFT * 0.4)
        pt = Dot(ax.c2p(1.5, 0.55 * 2.25), color="#2E4A66", radius=0.09)
        plab = Text("P(1.5, 1.24)", font_size=30, color="#2E1D10").next_to(pt, UR, buff=0.18)
        self.play(Create(ax), run_time=1.0)
        self.play(Create(graph), run_time=1.0)
        self.play(FadeIn(lab), run_time=0.5)
        self.play(GrowFromCenter(pt), FadeIn(plab), run_time=0.5)
        self.wait(0.5)
