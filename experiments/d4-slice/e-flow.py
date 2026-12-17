from manim import *

config.frame_rate = 30
config.pixel_width = 1600
config.pixel_height = 900

# D4 hook: lossless RGBA PNG dump via the frame-queue put() entry (see d4-graph.py).
import os as _os
from PIL import Image as _Image
import manim.scene.scene_file_writer as _sfw
_D4_I = [0]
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


class EFlow(Scene):
    """Shot B diagram: panel -> wire -> bulb, electron dots flowing (transparent bg)."""
    def construct(self):
        ink = "#3A2818"
        wire = Line([-5.2, -1, 0], [3.4, -1, 0], color=ink, stroke_width=6)
        up = Line([3.4, -1, 0], [3.4, 1.1, 0], color=ink, stroke_width=6)
        panel = Square(1.5, color=ink, stroke_width=5).move_to([-5.6, -1, 0]).rotate(0.18)
        panel_in = Square(1.1, color="#8A2B1E", stroke_width=3).move_to(panel.get_center())
        bulb = Circle(0.55, color=ink, stroke_width=5).move_to([3.4, 1.9, 0])
        bulb_glow = Circle(0.32, color="#C98A2B", fill_opacity=0.85, stroke_width=0).move_to(bulb.get_center())
        self.play(Create(panel), Create(panel_in), run_time=0.5)
        self.play(Create(wire), Create(up), Create(bulb), run_time=0.7)
        self.play(FadeIn(bulb_glow), run_time=0.3)
        dots = VGroup(*[Dot(radius=0.11, color="#2E4A66") for _ in range(6)])
        for i, d in enumerate(dots):
            d.move_to([-5.0 + i * 1.15, -1, 0])
        self.add(dots)
        # electrons slide right along the wire
        self.play(*[d.animate.move_to([-1.6 + i * 0.9, -1, 0]) for i, d in enumerate(dots)], run_time=1.6, rate_func=linear)
        self.wait(0.4)
