import math
import numpy as np
from topo_studio import *

class DeHeavisideHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=310))
        t_main = gradient_serif("Phép Tính Toán Tử Heaviside", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Biến Đạo Hàm Thành Đại Số: (p + 2)y = u₀(t)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Oliver Heaviside (1890s): Thay d/dt bằng p để giải mạch RC tức thì!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/3.0), -1.1 + 3.8*y, 0.0])
        ts = np.linspace(0, 3.0, 90)
        rc_curve = VMobject(color=CYAN, stroke_width=5.5).set_points_smoothly([to_p(t, 0.5*(1 - math.exp(-2*t))) for t in ts])
        asym = DashedLine(to_p(0, 0.5), to_p(3, 0.5), color=GOLD, stroke_width=2.5)
        self.play(Create(asym), Create(rc_curve), run_time=2.8)
        n1 = Text("y(t) = ½(1 - e⁻²ᵗ) — sau này Bromwich & Laplace chuẩn hóa bằng tích phân!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 0.5*(1 - math.exp(-2*t*0.6)), lambda t: math.exp(-2*t*0.6)],
            ["Bước nhảy u₀(t)", "Nghiệm y(t) = ½(1-e⁻²ᵗ)", "Đạo hàm y'(t) = e⁻²ᵗ"],
            [GOLD, CYAN, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
