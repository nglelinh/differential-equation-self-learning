import math
import numpy as np
from topo_studio import *

class DeReductionOfOrder(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2014))
        t_main = gradient_serif("Phương Pháp Hạ Bậc", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tìm y₂ = v(t)·y₁ Từ Một Nghiệm Đã Biết y₁", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("t²y'' - 3ty' + 4y = 0 : Biết nghiệm đầu y₁(t) = t²", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def to_p(t, y):
            return np.array([-2.0 + 4.0 * ((t - 0.2) / 2.2), -1.2 + 0.65 * y, 0.0])

        ts = np.linspace(0.25, 2.35, 90)
        y1_c = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(t, t**2) for t in ts])
        self.play(Create(y1_c), run_time=2.0)

        v2 = view_caption("Đặt y₂ = v(t)·t² ⇒ Hạ về cấp 1 theo v' ⇒ v(t) = ln(t)!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        v_c = VMobject(color=PINK, stroke_width=3.5, stroke_opacity=0.75).set_points_smoothly([to_p(t, math.log(t)) for t in ts])
        y2_c = VMobject(color=GOLD, stroke_width=5.5).set_points_smoothly([to_p(t, (t**2)*math.log(t)) for t in ts])
        n1 = Text("Nghiệm thứ hai y₂(t) = t²·ln(t) độc lập tuyến tính với y₁ = t²!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(v_c), run_time=1.8)
        self.play(Create(y2_c), FadeIn(n1), run_time=2.4)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: (0.3+t*0.3)**2, lambda t: math.log(0.3+t*0.3), lambda t: ((0.3+t*0.3)**2)*math.log(0.3+t*0.3)],
            ["Nghiệm y₁ = t²", "Hàm nhân v = ln(t)", "Nghiệm y₂ = t²ln(t)"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
