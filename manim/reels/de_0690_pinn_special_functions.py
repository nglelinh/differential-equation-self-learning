import math
import numpy as np
from topo_studio import *

class DePinnSpecialFunctions(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=690))
        t_main = gradient_serif("Chuỗi Đặc Biệt Trong AI Khoa Học", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Chebyshev & Legendre KANs Thay Thế MLP Truyền Thống", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Dùng đa thức trực giao làm hàm kích hoạt giúp mạng hội tụ siêu nhanh!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([1.9*x, 0.35 + 1.3*y, 0.0])
        xs = np.linspace(-1.0, 1.0, 100)
        t3 = VMobject(color=CYAN, stroke_width=4).set_points_smoothly([to_p(x, 4*x**3 - 3*x) for x in xs])
        t4 = VMobject(color=MINT, stroke_width=4.5).set_points_smoothly([to_p(x, 8*x**4 - 8*x**2 + 1) for x in xs])
        self.play(Create(t3), Create(t4), run_time=2.8)
        n1 = Text("Chebyshev-KAN & PINNs học nghiệm đa quy mô không bị trôi phổ!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.cos(3*math.acos(max(-1,min(1,(t-3.14)/3.14)))), lambda t: math.cos(4*math.acos(max(-1,min(1,(t-3.14)/3.14)))), lambda t: math.exp(-0.5*t)],
            ["Chebyshev T₃(x)", "Chebyshev T₄(x)", "Sai số phổ → 0"],
            [CYAN, MINT, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
