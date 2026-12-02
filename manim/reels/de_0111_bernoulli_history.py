import math
import numpy as np
from topo_studio import *

class DeBernoulliHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1021))
        t_main = gradient_serif("Bài Toán Jakob Bernoulli (1695)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Biến Phi Tuyến y' + y = y² Thành Tuyến Tính Nhờ u = y⁻¹", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Phương trình phi tuyến y' + y = y² (trông rất khó giải trực tiếp!)", color=CORAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(x, y):
            return np.array([-1.8 + 1.2 * x, -1.2 + 1.1 * y, 0.0])

        xs = np.linspace(0, 3.0, 90)
        y_curves = VGroup()
        for C, col in [(0.5, CYAN), (1.0, GOLD), (2.0, PINK)]:
            y_curves.add(VMobject(color=col, stroke_width=4.5).set_points_smoothly([to_p(x, 1.0 / (1.0 + C * math.exp(x))) for x in xs]))
        self.play(LaggedStart(*[Create(c) for c in y_curves], lag_ratio=0.3), run_time=2.6)
        self.wait(1.5)

        v2 = view_caption("2. Phép thế Leibniz u = 1/y ⇒ u' - u = -1 (PT TUYẾN TÍNH!)", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        u_curves = VGroup()
        for C, col in [(0.5, CYAN), (1.0, GOLD), (2.0, PINK)]:
            u_curves.add(VMobject(color=col, stroke_width=3, stroke_opacity=0.6).set_points_smoothly([to_p(x, min(3.2, 1.0 + C * math.exp(x))) for x in xs]))
        n1 = Text("u(x) = 1 + C·eˣ ⇒ Nghiệm y(x) = 1 / (1 + C·eˣ)!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        self.play(ReplacementTransform(y_curves, u_curves), FadeIn(n1), run_time=2.4)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 1.0 / (1.0 + math.exp(t*0.5)), lambda t: 1.0 + 0.5*math.exp(t*0.3), lambda t: math.sin(t)],
            ["Nghiệm y(x)", "Biến tuyến tính u=1/y", "Mở khoá PTVP Bernoulli"],
            [CYAN, MINT, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
