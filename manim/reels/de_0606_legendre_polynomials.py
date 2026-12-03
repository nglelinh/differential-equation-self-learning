import math
import numpy as np
from topo_studio import *

class DeLegendrePolynomials(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=606))
        t_main = gradient_serif("Đa Thức Legendre Pₙ(x)", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("(1 - x²)y'' - 2xy' + n(n+1)y = 0  — Trực Giao Trên [-1, 1]", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Chỉ khi λ = n(n+1), chuỗi mới CẮT CỤT thành đa thức hữu hạn tại ±1!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([1.9*x, 0.35 + 1.5*y, 0.0])
        xs = np.linspace(-1.0, 1.0, 90)
        p1 = VMobject(color=CYAN, stroke_width=4).set_points_smoothly([to_p(x, x) for x in xs])
        p2 = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly([to_p(x, 0.5*(3*x**2 - 1)) for x in xs])
        p3 = VMobject(color=PINK, stroke_width=4.5).set_points_smoothly([to_p(x, 0.5*(5*x**3 - 3*x)) for x in xs])
        self.play(Create(p1), Create(p2), Create(p3), run_time=3.0)
        n1 = Text("P₁(x)=x, P₂(x)=½(3x²-1), P₃(x)=½(5x³-3x) trực giao trên [-1, 1]!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: (t-3.14)/3.14, lambda t: 0.5*(3*((t-3.14)/3.14)**2-1), lambda t: 0.5*(5*((t-3.14)/3.14)**3-3*((t-3.14)/3.14))],
            ["P₁(x)", "P₂(x)", "P₃(x)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
