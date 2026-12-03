import math
import numpy as np
from topo_studio import *

class DePeriodicFourier(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=801))
        t_main = gradient_serif("Hàm Tuần Hoàn & Chuỗi Fourier", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phân Tích Mọi Tín Hiệu Tuần Hoàn Thành Sóng Sin & Cos", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tổng hợp 3 sóng hài n=1, 3, 5 tạo thành sóng răng cưa!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.1 + 4.2*(x/(2*math.pi)), 0.35 + 1.1*y, 0.0])
        xs = np.linspace(0, 2*math.pi, 140)
        s1 = VMobject(color=CYAN, stroke_width=3.5, stroke_opacity=0.6).set_points_smoothly([to_p(x, math.sin(x)) for x in xs])
        s_sum = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([to_p(x, sum((2.0/((-1)**(k+1)*k))*math.sin(k*x) for k in range(1, 7))*0.6) for x in xs])
        self.play(Create(s1), run_time=1.4)
        self.play(Create(s_sum), run_time=2.4)
        n1 = Text("f(x) = a₀/2 + ∑ [aₙ cos(nx) + bₙ sin(nx)] — ngôn ngữ của mọi dao động!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: 0.5*math.sin(2*t), lambda t: math.sin(t)+0.5*math.sin(2*t)],
            ["Hài bậc 1", "Hài bậc 2", "Tổng hợp Fourier"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
