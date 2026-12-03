import math
import numpy as np
from topo_studio import *

class DeSpecialFunctionsHermite(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=607))
        t_main = gradient_serif("Hàm Đặc Biệt: Hermite & Laguerre", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dao Động Tử Điều Hòa Lượng Tử & Nguyên Tử Hydro", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("ψₙ(x) = Hₙ(x) e^(-x²/2) : các hàm sóng trực giao lượng tử hóa năng lượng!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([0.72*x, 0.35 + 1.3*y, 0.0])
        xs = np.linspace(-2.8, 2.8, 120)
        psi0 = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(x, math.exp(-0.5*x**2)) for x in xs])
        psi1 = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly([to_p(x, x*math.exp(-0.5*x**2)*1.2) for x in xs])
        psi2 = VMobject(color=PINK, stroke_width=4.5).set_points_smoothly([to_p(x, (2*x**2-1)*math.exp(-0.5*x**2)*0.7) for x in xs])
        self.play(Create(psi0), Create(psi1), Create(psi2), run_time=3.0)
        n1 = Text("Số nút tăng theo n = 0, 1, 2,... ứng với mức năng lượng rời rạc Eₙ!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*(t-3)**2), lambda t: (t-3)*math.exp(-0.5*(t-3)**2), lambda t: (2*(t-3)**2-1)*math.exp(-0.5*(t-3)**2)],
            ["n=0 (Cơ bản)", "n=1 (1 nút)", "n=2 (2 nút)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
