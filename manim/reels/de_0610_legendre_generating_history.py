import math
import numpy as np
from topo_studio import *

class DeLegendreGeneratingHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=610))
        t_main = gradient_serif("Lịch Sử Hàm Sinh Legendre", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Thế Hấp Dẫn 1/√(1 - 2xt + t²) = ∑ Pₙ(x) tⁿ (1782)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Từ bài toán lực hút hành tinh, Legendre phát hiện họ đa thức P₀, P₁, P₂!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([1.9*x, 0.35 + 1.4*y, 0.0])
        xs = np.linspace(-1.0, 1.0, 80)
        p0 = Line(to_p(-1, 1), to_p(1, 1), color=CYAN, stroke_width=4)
        p1 = Line(to_p(-1, -1), to_p(1, 1), color=GOLD, stroke_width=4)
        p2 = VMobject(color=PINK, stroke_width=4.5).set_points_smoothly([to_p(x, 0.5*(3*x**2-1)) for x in xs])
        self.play(Create(p0), Create(p1), Create(p2), run_time=2.8)
        n1 = Text("P₀ = 1, P₁ = x, P₂ = ½(3x² - 1) — nền tảng giải phương trình Laplace!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: (t-3.14)/3.14, lambda t: 0.5*(3*((t-3.14)/3.14)**2-1)],
            ["P₀(x) = 1", "P₁(x) = x", "P₂(x) = ½(3x²-1)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
