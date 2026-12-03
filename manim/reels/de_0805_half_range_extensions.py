import math
import numpy as np
from topo_studio import *

class DeHalfRangeExtensions(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=805))
        t_main = gradient_serif("Khai Triển Nửa Khoảng [0, L]", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Thác Triển Chẵn (Cos) vs Thác Triển Lẻ (Sin)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Cùng 1 hàm f(x) = x trên [0, 1], ta có 2 cách lật sang [-1, 0]!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([1.8*x, 0.35 + 1.4*y, 0.0])
        orig = Line(to_p(0, 0), to_p(1, 1), color=GOLD, stroke_width=6)
        even_ext = Line(to_p(-1, 1), to_p(0, 0), color=CYAN, stroke_width=4.5)
        odd_ext = Line(to_p(-1, -1), to_p(0, 0), color=PINK, stroke_width=4.5)
        self.play(Create(orig), run_time=1.2)
        self.play(Create(even_ext), Create(odd_ext), run_time=2.0)
        n1 = Text("Biên Neumann → thác triển Chẵn (cos); Biên Dirichlet → thác triển Lẻ (sin)!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: abs(t-3.14)/3.14, lambda t: (t-3.14)/3.14, lambda t: 1.0],
            ["Thác triển chẵn |x|", "Thác triển lẻ x", "Chọn theo biên PDE"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
