import math
import numpy as np
from topo_studio import *

class DeGibbsConvergence(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=803))
        t_main = gradient_serif("Hội Tụ & Hiện Tượng Gibbs", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tai Nhọn ~9% Không Biến Mất Tại Điểm Nhảy Gián Đoạn!", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tăng số hài N = 3 → 15 → 45: tai Gibbs thu hẹp lại nhưng vẫn nhô 9%!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/math.pi), 0.35 + 1.15*y, 0.0])
        xs = np.linspace(0, math.pi, 160)
        def sq_fourier(N, x):
            return sum((4.0/(math.pi*k))*math.sin(k*x) for k in range(1, 2*N, 2))
        prev = None
        for N, col in [(2, CYAN), (6, GOLD), (18, CORAL)]:
            c = VMobject(color=col, stroke_width=4.5).set_points_smoothly([to_p(x, sq_fourier(N, x)) for x in xs])
            if prev is None: self.play(Create(c), run_time=1.3)
            else: self.play(ReplacementTransform(prev, c), run_time=1.5)
            prev = c
        n1 = Text("Tại điểm gián đoạn: S_N(x) → ½[f(x⁺) + f(x⁻)] (Định lý Dirichlet)!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: sq_fourier(2, t/2), lambda t: sq_fourier(6, t/2), lambda t: sq_fourier(18, t/2)],
            ["N = 2 hài", "N = 6 hài", "N = 18 (Vọt lố ~9%)"],
            [CYAN, GOLD, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
