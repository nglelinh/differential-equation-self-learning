import math
import numpy as np
from topo_studio import *

class DeEigenfunctionExpansions(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=704))
        t_main = gradient_serif("Khai Triển Theo Hàm Riêng", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("f(x) = ∑ cₙ φₙ(x)  — Chiếu Vectơ Trong Không Gian Hàm", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Cộng dần các hàm riêng sin(nx) để dựng lại hàm bất kỳ f(x)!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/math.pi), 0.35 + 1.15*y, 0.0])
        xs = np.linspace(0, math.pi, 100)
        target = Line(to_p(0, 1), to_p(math.pi, 1), color=WHITE, stroke_width=2.5, stroke_opacity=0.5)
        self.play(Create(target), run_time=0.8)

        def approx(N, x):
            return sum((4.0/(math.pi*k))*math.sin(k*x) for k in range(1, 2*N, 2))

        prev = None
        for N, col in [(1, CYAN), (3, GOLD), (8, MINT)]:
            c = VMobject(color=col, stroke_width=4.5).set_points_smoothly([to_p(x, approx(N, x)) for x in xs])
            if prev is None: self.play(Create(c), run_time=1.4)
            else: self.play(ReplacementTransform(prev, c), run_time=1.4)
            prev = c
        n1 = Text("Hệ số cₙ = ⟨f, φₙ⟩ / ⟨φₙ, φₙ⟩ nhờ tính trực giao Sturm–Liouville!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: approx(1, t/2), lambda t: approx(3, t/2), lambda t: approx(8, t/2)],
            ["1 số hạng", "3 số hạng", "8 số hạng → f(x)"],
            [CYAN, GOLD, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
