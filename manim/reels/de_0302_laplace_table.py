import math
import numpy as np
from topo_studio import *

class DeLaplaceTable(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=302))
        t_main = gradient_serif("Bảng Biến Đổi Laplace", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dịch Chuyển Tần Số & Nhân t Cho t·e⁻²ᵗ cos(3t)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Sóng cos(3t) → e⁻²ᵗ cos(3t) (dịch s → s + 2)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/3.0), 0.35 + 1.35*y, 0.0])
        ts = np.linspace(0, 3.0, 120)
        c1 = VMobject(color=CYAN, stroke_width=3.5, stroke_opacity=0.5).set_points_smoothly([to_p(t, math.cos(3*t)) for t in ts])
        c2 = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([to_p(t, math.exp(-t)*math.cos(3*t)) for t in ts])
        c3 = VMobject(color=PINK, stroke_width=5).set_points_smoothly([to_p(t, t*math.exp(-t)*math.cos(3*t)*1.8) for t in ts])
        self.play(Create(c1), run_time=1.8)
        self.play(Create(c2), run_time=2.0)

        v2 = view_caption("2. Nhân thêm t ⇒ lấy -d/ds trong miền Laplace!", color=PINK, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), Create(c3), run_time=2.2)
        n1 = Text("L{t·e⁻²ᵗ cos(3t)} = ((s+2)² - 9) / ((s+2)² + 9)²", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.cos(3*t), lambda t: math.exp(-0.5*t)*math.cos(3*t), lambda t: t*0.3*math.exp(-0.5*t)*math.cos(3*t)],
            ["cos(3t)", "e⁻²ᵗ cos(3t)", "t·e⁻²ᵗ cos(3t)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
