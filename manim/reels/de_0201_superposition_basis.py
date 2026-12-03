import math
import numpy as np
from topo_studio import *

class DeSuperpositionBasis(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2011))
        t_main = gradient_serif("Nguyên Lý Chồng Chất", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("y'' - y = 0 : Ghép Hai Nghiệm Cơ Sở eᵗ và e⁻ᵗ", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Hai nghiệm cơ sở độc lập: y₁ = eᵗ (tăng) và y₂ = e⁻ᵗ (giảm)", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def to_p(t, y):
            return np.array([1.25 * t, 0.35 + 0.55 * y, 0.0])

        ts = np.linspace(-1.5, 1.5, 90)
        c1_curve = VMobject(color=CYAN, stroke_width=3.5, stroke_opacity=0.65).set_points_smoothly([to_p(t, math.exp(t)) for t in ts])
        c2_curve = VMobject(color=PINK, stroke_width=3.5, stroke_opacity=0.65).set_points_smoothly([to_p(t, math.exp(-t)) for t in ts])
        self.play(Create(c1_curve), Create(c2_curve), run_time=2.2)
        self.wait(1.2)

        v2 = view_caption("2. Trượt (c₁, c₂) để ghép y = c₁eᵗ + c₂e⁻ᵗ khớp đúng (y(0), y'(0))!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)

        a_tr = ValueTracker(0.0)
        def dyn_comb():
            a = a_tr.get_value()
            c1 = 0.5 + 0.8 * a
            c2 = 1.5 - 0.8 * a
            pts = [to_p(t, c1 * math.exp(t) + c2 * math.exp(-t)) for t in ts]
            return VMobject(color=GOLD, stroke_width=5.5).set_points_smoothly(pts)

        def dyn_lbl():
            a = a_tr.get_value()
            c1 = 0.5 + 0.8 * a
            c2 = 1.5 - 0.8 * a
            return Text(f"c₁ = {c1:.2f}, c₂ = {c2:.2f}  ⇒  y(0) = {c1+c2:.2f}, y'(0) = {c1-c2:.2f}", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])

        comb = always_redraw(dyn_comb)
        lbl = always_redraw(dyn_lbl)
        self.add(comb, lbl)
        self.play(a_tr.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(t*0.3), lambda t: math.exp(-t*0.4), lambda t: 1.3*math.exp(t*0.3)+0.7*math.exp(-t*0.4)],
            ["Cơ sở y₁ = eᵗ", "Cơ sở y₂ = e⁻ᵗ", "Chồng chất c₁y₁+c₂y₂"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
