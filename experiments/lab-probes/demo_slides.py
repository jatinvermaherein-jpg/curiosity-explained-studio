"""Demo: manim-slides 5.7.1 on ManimCE 0.22.1 — two-slide scene, measured."""
import time
from manim import *
from manim_slides import Slide


class TwoSlides(Slide):
    def construct(self):
        t = Text("SLIDE 1 - THE MECHANISM", font="sans-serif").scale(0.8)
        self.play(Write(t))
        self.next_slide()
        t2 = Text("SLIDE 2 - THE CONSEQUENCE", font="sans-serif").scale(0.8)
        self.play(ReplacementTransform(t, t2))
        self.next_slide()
