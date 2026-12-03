import math
import numpy as np
from topo_studio import *

class DeSturmLiouville(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=703))
        t_main = gradient_serif("Lý Thuyết Sturm–Liouville", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("(p(x)y')' + q(x)y + λw(x)y = 0  (Tự Liên Hợp & Trực Giao)", size=25, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Các hàm riêng ứng với λₘ ≠ λₙ luôn TRỰC GIAO với trọng số w(x)!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/math.pi), 0.35 + 1.25*y, 0.0])
        xs = np.linspace(0, math.pi, 100)
        y1 = VMobject(color=CYAN, stroke_width=4).set_points_smoothly([to_p(x, math.sin(x)) for x in xs])
        y2 = VMobject(color=PINK, stroke_width=4).set_points_smoothly([to_p(x, math.sin(2*x)) for x in xs])
        prod = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([to_p(x, math.sin(x)*math.sin(2*x)) for x in xs])
        self.play(Create(y1), Create(y2), run_time=1.8)
        self.play(Create(prod), run_time=1.6)
        n1 = Text("∫₀^π sin(x)·sin(2x) dx = 0  (phần dương triệt tiêu đúng phần âm!)", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t/2), lambda t: math.sin(t), lambda t: math.sin(t/2)*math.sin(t)],
            ["y₁(x)", "y₂(x)", "Tích y₁·y₂ (tích phân = 0)"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
