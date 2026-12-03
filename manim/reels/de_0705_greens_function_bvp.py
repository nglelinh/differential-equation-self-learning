import math
import numpy as np
from topo_studio import *

class DeGreensFunctionBvp(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=705))
        t_main = gradient_serif("Hàm Green G(x, ξ) Cho BVP", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đáp Ứng Của Sợi Dây Căng Khi Bị Kéo Tại Điểm ξ", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hàm Green dạng lều: liên tục tại x = ξ nhưng gãy góc với bước nhảy -1!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*x, -1.0 + 6.5*y, 0.0])
        xi_tr = ValueTracker(0.3)
        def dyn_tent():
            xi = xi_tr.get_value()
            h = xi*(1.0 - xi)
            return VGroup(
                Line(to_p(0, 0), to_p(xi, h), color=CYAN, stroke_width=5),
                Line(to_p(xi, h), to_p(1, 0), color=PINK, stroke_width=5),
                Dot(to_p(xi, h), radius=0.13, color=GOLD),
            )
        tent = always_redraw(dyn_tent)
        self.add(tent)
        n1 = Text("Nghiệm tổng quát: y(x) = ∫₀¹ G(x, ξ) f(ξ) dξ (chồng chất mọi điểm lực!)", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), xi_tr.animate.set_value(0.75), run_time=4.2, rate_func=smooth)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: min(t/6.28, 1-t/6.28), lambda t: math.sin(t/2), lambda t: 1.0],
            ["Lều Green G(x, ξ)", "Tải phân bố f(ξ)", "Tích phân y = ∫G·f dξ"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
