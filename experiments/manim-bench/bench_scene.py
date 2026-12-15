"""ManimCE Cairo CPU benchmark — representative scientific 2D moment (no LaTeX)."""
from manim import *

class BenchScene(Scene):
    def construct(self):
        axes = Axes(x_range=[-2, 2, 1], y_range=[-1.5, 1.5, 1], tips=False, axis_config={"stroke_width": 2})
        curve = axes.plot(lambda x: 0.5 * x ** 2, x_range=[-1.8, 1.8], color=RED)
        dot = Dot(color=YELLOW).move_to(axes.c2p(-1.5, 0.5 * 2.25))
        circ = Circle(radius=0.6, color="#566C5B", fill_opacity=0.35).shift(RIGHT * 2.2)
        sq = Square(side_length=1.0, color="#F5EAD4").shift(LEFT * 2.2)
        arrow = Arrow(sq.get_right(), circ.get_left(), buff=0.15, color="#302B26")
        self.play(Create(axes), run_time=0.6)
        self.play(Create(curve), run_time=0.6)
        self.play(FadeIn(dot), Transform(sq.copy().scale(0.001), sq), run_time=0.5)
        self.play(GrowArrow(arrow), circ.animate.scale(1.25), run_time=0.7)
        self.play(dot.animate.move_to(axes.c2p(1.5, 0.5 * 2.25)), run_time=0.8)
        self.wait(0.2)
