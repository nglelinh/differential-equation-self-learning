import math
import numpy as np
from topo_studio import *

class DeVariationOfParameters(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2016))
        t_main = gradient_serif("Biến Thiên Hằng Số", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Giải y'' + y = sec(t) Khi Hệ Số Bất Định Bó Tay", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Cho hằng số biến thiên: y_p(t) = u₁(t)cos(t) + u₂(t)sin(t)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def to_p(t, y):
            return np.array([1.45 * t, 0.35 + 0.65 * y, 0.0])

        ts = np.linspace(-1.25, 1.25, 90)
        f_sec = VMobject(color=CORAL, stroke_width=3.5, stroke_opacity=0.7).set_points_smoothly([to_p(t, 1.0 / math.cos(t)) for t in ts])
        self.play(Create(f_sec), run_time=1.8)

        v2 = view_caption("Giải hệ Cramer qua Wronskian W = 1 ⇒ u₁ = ln|cos t|, u₂ = t!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        yp = VMobject(color=MINT, stroke_width=5.5).set_points_smoothly([to_p(t, math.log(math.cos(t))*math.cos(t) + t*math.sin(t)) for t in ts])
        n1 = Text("y_p(t) = cos(t)·ln|cos t| + t·sin(t)  trên (-π/2, π/2)!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(yp), FadeIn(n1), run_time=2.6)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.sin(t), lambda t: math.log(max(0.2, abs(math.cos(t*0.4))))*math.cos(t*0.4)],
            ["cos(t)", "sin(t)", "Nghiệm riêng y_p(t)"],
            [CYAN, PINK, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
