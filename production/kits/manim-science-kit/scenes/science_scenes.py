"""A4 manim-science-kit — three reusable scientific-graphics scenes in the studio identity
(Vintage Scrapbook / Victorian field-journal: warm ivory, engraved ink, rust accent, sage badges).

Scenes (all 1080x1920 @30, Cairo CPU, no LaTeX, deterministic — no unseeded randomness):
  1. AntikytheraGears   — labelled cross-section diagram (coupled gear train; ports the
                          studio mech-kernel mesh-phase law into Manim).
  2. ThreeHearts        — process/flow loop (octopus three-heart circulation; channel-native).
  3. HalfLife           — graph-and-curve explainer (deterministic count decay).

Label law (A4): diagram labels <= 3 words.  Motion law: nothing on screen is ever fully
still during flow beats (studio MOTION.md).  Skills fused: iArt animation-principles
(stagger 40-80 ms), huashu grammar (one focal action per beat), explainer-video (one stage).
"""
from manim import (
    Scene, VGroup, VMobject, Text, Circle, Arc, Line, DashedLine, Dot, RoundedRectangle, Axes,
    Create, FadeIn, FadeOut, Write, Rotate, MoveAlongPath, AnimationGroup, LaggedStart,
    UP, DOWN, LEFT, RIGHT, ORIGIN, DEGREES, PI, TAU, rate_functions, interpolate, config,
)
import numpy as np

# portrait frame units: ManimCE derives frame_height = frame_width / (pixel_w/pixel_h) and the
# height setter silently no-ops (observed), so scale via frame_width -> 14.222 x 25.283 units
config.frame_width = 14.2222

# ── studio identity constants (ART-STYLE.md) ──
INK = "#302B26"
PAPER = "#F5EAD4"
RUST = "#AD4032"
SAGE = "#566C5B"
WASH_RUST = "#C9A227"  # light wash tint used at low opacity only


def badge(label):
    """Sage pill badge, top of frame (quiet-zone safe: small)."""
    t = Text(label, font="Lilita One", color=PAPER, font_size=30)
    box = RoundedRectangle(corner_radius=0.18, width=t.width + 0.7, height=t.height + 0.34,
                           fill_color=SAGE, fill_opacity=1.0, stroke_width=0)
    b = VGroup(box, t).move_to([0, 10.4, 0])
    return b


def gear(n_teeth, r_root, r_tip, fill=WASH_RUST, fill_op=0.16, stroke_w=3.0):
    """Engraved gear: polygon of alternating root/tip radii (pure function of n_teeth).
    One tooth per pitch span TAU/n: root -> tip -> tip -> root."""
    pts = []
    for i in range(n_teeth):
        a0 = TAU * i / n_teeth
        for frac, r in ((0.00, r_root), (0.25, r_tip), (0.55, r_tip), (0.80, r_root)):
            a = a0 + (TAU / n_teeth) * frac
            pts.append([r * np.cos(a), r * np.sin(a), 0])
    g = VMobject(fill_color=fill, fill_opacity=fill_op, stroke_color=INK, stroke_width=stroke_w)
    g.set_points_as_corners(pts + [pts[0]])
    hub = Circle(radius=r_root * 0.22, color=INK, stroke_width=stroke_w, fill_color=PAPER, fill_opacity=1)
    spokes = VGroup()
    for k in range(4):
        a = TAU * k / 4
        spokes.add(Line([r_root * 0.22 * np.cos(a), r_root * 0.22 * np.sin(a), 0],
                        [r_root * 0.82 * np.cos(a), r_root * 0.82 * np.sin(a), 0],
                        color=INK, stroke_width=stroke_w * 0.7))
    return VGroup(g, hub, spokes)


def leader(label_txt, anchor, tip, label_side=1, size=26):
    """Rust leader line + small circle at the anchor + label (<=3 words enforced by author)."""
    circ = Circle(radius=0.12, color=RUST, stroke_width=3).move_to(anchor)
    ln = Line(anchor, tip, color=RUST, stroke_width=2.5)
    lab = Text(label_txt, font="Manrope", color=INK, font_size=size).move_to(tip + label_side * RIGHT * 1.6 + UP * 0.28)
    return VGroup(circ, ln, lab)


# ══════════════════════════════════════════════════════════════════
# SCENE 1 — labelled cross-section: Antikythera gear train
# ══════════════════════════════════════════════════════════════════
class AntikytheraGears(Scene):
    def construct(self):
        bg_badge = badge("ANTIKYTHERA · GEAR TRAIN")

        # pitch radii: N24/N16/N32, module 1 -> r = N/2
        g1 = gear(24, 1.20, 1.40).move_to([-3.4, 1.0, 0])   # DRIVE
        g2 = gear(16, 0.80, 1.00).move_to([-1.2, 1.0, 0])   # IDLER  (centre distance 2.2? = 1.2+0.8+gap)
        g3 = gear(32, 1.60, 1.80).move_to([2.1, 1.0, 0])    # RING
        # set exact pitch contact: centre distance = r1_root_pitch sum (1.2+0.8=2.0 -> x2=-1.4)
        g2.move_to([-1.4, 1.0, 0])  # pitch contact: centre distance = 1.2 + 0.8
        g3.move_to([1.0, 1.0, 0])   # pitch contact: centre distance = 0.8 + 1.6

        # mesh-phase law (ports production/kernel meshA: Aj = mu + pi + pi/Nj + (Ni/Nj)*mu)
        n1, n2, n3 = 24, 16, 32
        mu = 0.0
        phase2 = PI + PI / n2 + (n1 / n2) * mu
        phase3 = PI + PI / n3 + (n2 / n3) * (PI + PI / n2)
        g2.rotate(phase2 * 0.12)  # visual tooth interleaving offset (tuned for Cairo renderer)
        g3.rotate(phase3 * 0.12)

        plate = RoundedRectangle(corner_radius=0.3, width=11.6, height=8.6, fill_color=PAPER,
                                 fill_opacity=1.0, stroke_color=INK, stroke_width=3.5)
        plate.shift(DOWN * 0.2)
        grid = VGroup()
        for gx in np.arange(-5, 6, 1.0):
            grid.add(Line([gx, -4.2, 0], [gx, 4.2, 0], color=INK, stroke_width=1.1, stroke_opacity=0.22))
        for gy in np.arange(-4, 5, 1.0):
            grid.add(Line([-5.6, gy, 0], [5.6, gy, 0], color=INK, stroke_width=1.1, stroke_opacity=0.22))
        grid.shift(DOWN * 0.2)
        plate_grp = VGroup(plate, grid)

        # annotation: centre lines
        cline = DashedLine([-5.4, 1.0, 0], [5.4, 1.0, 0], color=RUST, stroke_width=1.6, dash_length=0.18)

        lab1 = leader("DRIVE", g1.get_center() + LEFT * 0.9 + UP * 1.1, [-3.7, 3.6, 0], label_side=1)
        lab2 = leader("IDLER", g2.get_center() + UP * 0.8, [-1.2, 3.6, 0], label_side=1)
        lab3 = leader("RING GEAR", g3.get_center() + RIGHT * 1.3 + UP * 1.2, [1.3, 3.8, 0], label_side=1)

        spec = Text("N24 · N16 · N32", font="STIX Two Math", color=INK, font_size=30).move_to([0, -3.2, 0])
        note = Text("tooth-phase locked", font="Caveat", color=SAGE, font_size=34).move_to([0, -4.0, 0])

        # fill the portrait frame: scale the whole diagram world (badge stays small at top)
        world = VGroup(plate_grp, cline, g1, g2, g3, lab1, lab2, lab3, spec, note)
        world.scale(1.72).move_to([0, -0.55, 0])

        # ── choreography (iArt: stagger 60-80 ms between sequential items) ──
        self.play(FadeIn(plate_grp), FadeIn(bg_badge), run_time=0.8)
        self.play(Create(cline), run_time=0.4)
        self.play(LaggedStart(FadeIn(g1), FadeIn(g2), FadeIn(g3), lag_ratio=0.22), run_time=1.0)
        self.play(LaggedStart(Write(lab1), Write(lab2), Write(lab3), lag_ratio=0.22), run_time=1.1)
        self.play(Write(spec), Write(note), run_time=0.7)

        # coupled rotation — pure function of one master angle (studio coupling invariant)
        master = 2.6 * TAU / 8  # ~117 deg of master rotation
        a1 = master
        a2 = -master * n1 / n2
        a3 = master * n1 / n3
        self.play(
            Rotate(g1, angle=a1, about_point=g1.get_center(), rate_func=rate_functions.linear),
            Rotate(g2, angle=a2, about_point=g2.get_center(), rate_func=rate_functions.linear),
            Rotate(g3, angle=a3, about_point=g3.get_center(), rate_func=rate_functions.linear),
            run_time=2.6,
        )
        # rust highlight sweep on the mesh point (focal action)
        spark = Dot(radius=0.16, color=RUST).move_to(g2.get_center() + LEFT * 1.0)
        self.play(FadeIn(spark), run_time=0.25)
        self.play(spark.animate.scale(2.2).set_opacity(0.0), run_time=0.45)
        self.wait(0.6)


# ══════════════════════════════════════════════════════════════════
# SCENE 2 — process/flow loop: octopus three hearts
# ══════════════════════════════════════════════════════════════════
class ThreeHearts(Scene):
    def construct(self):
        bg_badge = badge("THREE HEARTS · OCTOPUS")

        # teal wash behind gills (teal = water/depth law)
        gill_wash = RoundedRectangle(corner_radius=0.5, width=4.6, height=3.4, fill_color=SAGE,
                                     fill_opacity=0.18, stroke_width=0).move_to([0, 4.2, 0])

        hL = Circle(radius=1.05, color=INK, stroke_width=4, fill_color=RUST, fill_opacity=0.30).move_to([-2.4, 4.2, 0])
        hR = Circle(radius=1.05, color=INK, stroke_width=4, fill_color=RUST, fill_opacity=0.30).move_to([2.4, 4.2, 0])
        hB = Circle(radius=1.55, color=INK, stroke_width=5, fill_color=RUST, fill_opacity=0.38).move_to([0, -1.2, 0])

        labL = Text("GILL L", font="Manrope", color=INK, font_size=30).move_to([-2.4, 4.2, 0])
        labR = Text("GILL R", font="Manrope", color=INK, font_size=30).move_to([2.4, 4.2, 0])
        labB = Text("BODY", font="Manrope", color=INK, font_size=38).move_to([0, -1.2, 0])
        sub = Text("two for gills · one for body", font="Caveat", color=SAGE, font_size=36).move_to([0, -4.6, 0])

        # vessel paths (arcs) — one loop per leg
        v1 = Arc(radius=2.6, start_angle=PI * 1.15, angle=PI * 0.72, color=RUST, stroke_width=5).move_to([0, 1.4, 0])  # L -> B
        v2 = Arc(radius=2.6, start_angle=PI * 0.35, angle=-PI * 0.72, color=RUST, stroke_width=5).move_to([0, 1.4, 0])  # B -> R (reverse visual)
        v3 = Arc(radius=4.9, start_angle=-PI * 0.28, angle=PI * 0.56, color=SAGE, stroke_width=4).move_to([0, 2.6, 0])  # return over top
        vessels = VGroup(v1, v2, v3)

        world2 = VGroup(gill_wash, hL, hR, hB, labL, labR, labB, sub, vessels)
        world2.scale(1.8).move_to([0, -0.15, 0])

        self.play(FadeIn(gill_wash), FadeIn(bg_badge), run_time=0.6)
        self.play(LaggedStart(FadeIn(hL), FadeIn(hR), FadeIn(hB), lag_ratio=0.25), run_time=1.0)
        self.play(Write(labL), Write(labR), Write(labB), Write(sub), run_time=0.8)
        self.play(Create(vessels), run_time=0.9)

        # flow pulses — staggered dots (never-fully-stops law), 3 waves
        for wave in range(3):
            dots = VGroup(*[Dot(radius=0.13, color=RUST) for _ in range(9)])
            anims = []
            paths = [v1, v2, v3]
            for i, d in enumerate(dots):
                anims.append(MoveAlongPath(d, paths[i % 3], rate_func=rate_functions.linear))
            wave_grp = AnimationGroup(*anims, lag_ratio=0.12)
            self.play(FadeIn(dots), run_time=0.15)
            self.play(wave_grp, run_time=1.3)
            self.play(FadeOut(dots), run_time=0.15)

        # heartbeat phases (pure sin offsets, explicit plays)
        self.play(
            AnimationGroup(hL.animate.scale(1.07), hR.animate.scale(1.07), lag_ratio=0.2),
            run_time=0.35, rate_func=rate_functions.ease_out_sine,
        )
        self.play(hL.animate.scale(1 / 1.07), hR.animate.scale(1 / 1.07), run_time=0.3)
        self.play(hB.animate.scale(1.06), run_time=0.35, rate_func=rate_functions.ease_out_sine)
        self.play(hB.animate.scale(1 / 1.06), run_time=0.3)
        self.wait(0.7)


# ══════════════════════════════════════════════════════════════════
# SCENE 3 — graph-and-curve explainer: half-life decay
# ══════════════════════════════════════════════════════════════════
class HalfLife(Scene):
    def construct(self):
        bg_badge = badge("HALF-LIFE · DECAY")

        ax = Axes(x_range=[0, 3.6, 1], y_range=[0, 34, 8], x_length=9.2, y_length=8.2,
                  tips=False, axis_config={"stroke_color": INK, "stroke_width": 3}).move_to([0, 0.2, 0])
        curve = ax.plot(lambda t: 32 * 0.5 ** t, x_range=[0, 3.4], color=RUST, stroke_width=5)
        curve_lab = Text("N(t)", font="STIX Two Math", color=RUST, font_size=38).move_to(ax.c2p(3.35, 30))
        formula = Text("N(t) = N0 · 1/2^(t/t½)", font="STIX Two Math", color=INK, font_size=34).move_to([0, -6.4, 0])

        # deterministic particle cloud: 32 dots in a 8x4 grid
        cloud = VGroup()
        for i in range(32):
            r, c = divmod(i, 8)
            cloud.add(Dot(radius=0.11, color=INK, fill_opacity=0.9).move_to([-4.4 + c * 0.55, 5.6 - r * 0.55, 0]))
        counter = Text("32", font="Lilita One", color=SAGE, font_size=44).move_to([4.6, 5.4, 0])
        note = Text("each t½ halves the count", font="Caveat", color=SAGE, font_size=36).move_to([0, -7.4, 0])

        world3 = VGroup(ax, curve, curve_lab, formula, cloud, counter, note)
        world3.scale(1.42).move_to([0, -0.4, 0])

        self.play(FadeIn(bg_badge), Create(ax), run_time=0.8)
        self.play(Create(curve), Write(curve_lab), run_time=1.0)
        self.play(LaggedStart(*[FadeIn(d) for d in cloud], lag_ratio=0.015), Write(counter), run_time=1.0)

        # three half-life steps — deterministic counts 32→16→8→4
        for step, (kill, remain) in enumerate(((16, "16"), (8, "8"), (4, "4"))):
            x = step + 1
            guide = DashedLine(ax.c2p(x, 0), ax.c2p(x, 32 * 0.5 ** x), color=SAGE, stroke_width=2, dash_length=0.16)
            tlab = Text(f"t½ × {x}", font="Manrope", color=SAGE, font_size=26).move_to(ax.c2p(x, -2.2))
            # kill exactly half of what remains: step0 32→16, step1 16→8, step2 8→4
            n_now = 32 // (2 ** step)
            n_next = 16 // (2 ** step)
            victims = cloud[n_next:n_now]
            self.play(Create(guide), Write(tlab), run_time=0.35)
            self.play(LaggedStart(*[FadeOut(v) for v in victims], lag_ratio=0.03),
                      counter.animate.become(Text(remain, font="Lilita One", color=SAGE, font_size=44)
                                             .scale(1.42).move_to(counter.get_center())),
                      run_time=0.8)

        self.play(Write(note), Write(formula), run_time=0.8)
        self.wait(0.9)
