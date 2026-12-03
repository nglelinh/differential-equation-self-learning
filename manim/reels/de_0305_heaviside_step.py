import math
import numpy as np
from topo_studio import *

class DeHeavisideStep(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=305))
        t_main = gradient_serif("Hàm Bậc Thang Heaviside", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Công Tắc Bật Trễ: y' + y = u₂(t),  y(0) = 0", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Trước t = 2: nguồn tắt (y ≡ 0). Tại t = 2: công tắc bật ⇒ y tăng!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/6.0), -1.1 + 2.4*y, 0.0])
        sw_l = DashedLine(to_p(2.0, -0.2), to_p(2.0, 1.3), color=GOLD, stroke_width=2.5)
        self.play(Create(sw_l), run_time=0.8)

        ts1 = np.linspace(0, 2.0, 30)
        ts2 = np.linspace(2.0, 6.0, 80)
        u_step = VGroup(
            Line(to_p(0, 0), to_p(2, 0), color=CORAL, stroke_width=3.5),
            Line(to_p(2, 1), to_p(6, 1), color=CORAL, stroke_width=3.5),
        )
        y_sol = VMobject(color=MINT, stroke_width=5.5).set_points_smoothly(
            [to_p(t, 0.0) for t in ts1] + [to_p(t, 1.0 - math.exp(-(t - 2.0))) for t in ts2]
        )
        self.play(Create(u_step), run_time=1.6)
        self.play(Create(y_sol), run_time=2.8)
        n1 = Text("y(t) = u₂(t)·(1 - e⁻⁽ᵗ⁻²⁾)  — liên tục nhưng gãy góc tại t = 2!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 0.0 if t < 2.2 else 1.0, lambda t: 0.0 if t < 2.2 else 1.0 - math.exp(-(t-2.2)), lambda t: math.exp(-0.5*t)],
            ["Công tắc u₂(t)", "Đáp ứng y(t)", "e⁻²ˢ / s(s+1)"],
            [CORAL, MINT, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
