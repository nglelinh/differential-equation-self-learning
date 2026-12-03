import math
import numpy as np
from topo_studio import *

class DePowerSeriesTaylor(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=601))
        t_main = gradient_serif("Chuỗi Lũy Thừa & Bán Kính R", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Xấp Xỉ Đa Thức Taylor Tiến Tới Hàm Giải Tích", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tăng bậc đa thức N: đường cong ôm khít sin(x) trên miền hội tụ!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([0.62*x, 0.35 + 1.1*y, 0.0])
        xs = np.linspace(-3.3, 3.3, 120)
        exact = VMobject(color=WHITE, stroke_width=3, stroke_opacity=0.45).set_points_smoothly([to_p(x, math.sin(x)) for x in xs])
        self.play(Create(exact), run_time=1.0)

        t1 = VMobject(color=CYAN, stroke_width=4).set_points_smoothly([to_p(x, x) for x in np.linspace(-2.0, 2.0, 40)])
        t3 = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly([to_p(x, x - x**3/6) for x in np.linspace(-2.8, 2.8, 70)])
        t5 = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(x, x - x**3/6 + x**5/120) for x in xs])
        self.play(Create(t1), run_time=1.2)
        self.play(ReplacementTransform(t1, t3), run_time=1.4)
        self.play(ReplacementTransform(t3, t5), run_time=1.4)
        n1 = Text("Trong |x - x₀| < R, chuỗi hội tụ tuyệt đối & lấy đạo hàm từng số hạng!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: t-3.14, lambda t: (t-3.14)-(t-3.14)**3/6, lambda t: math.sin(t-3.14)],
            ["Bậc 1: x", "Bậc 3: x - x³/6", "Chính xác: sin(x)"],
            [CYAN, GOLD, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
