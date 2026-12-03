import math
import numpy as np
from topo_studio import *

class DeFourierCoefficients(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=802))
        t_main = gradient_serif("Công Thức Hệ Số Fourier", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Bộ Lọc Tích Vô Hướng Lọc Đúng Tần Số n", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Nhân f(x) với sin(nx) rồi tích phân: mọi tần số khác n đều TRIỆT TIÊU!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/(2*math.pi)), 0.35 + 1.25*y, 0.0])
        xs = np.linspace(0, 2*math.pi, 120)
        f_prod = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(x, math.sin(2*x)**2) for x in xs])
        f_orth = VMobject(color=CORAL, stroke_width=3.5, stroke_opacity=0.65).set_points_smoothly([to_p(x, math.sin(2*x)*math.sin(3*x)) for x in xs])
        self.play(Create(f_orth), run_time=1.6)
        self.play(Create(f_prod), run_time=1.8)
        n1 = Text("Khi m = n: sin²(nx) ≥ 0 (diện tích = π); khi m ≠ n: diện tích = 0!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(2*t)**2, lambda t: math.sin(2*t)*math.sin(3*t), lambda t: 1.0],
            ["Trùng tần số (∫=π)", "Khác tần số (∫=0)", "Hệ số bₙ = (1/π)∫f·sin"],
            [MINT, CORAL, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
