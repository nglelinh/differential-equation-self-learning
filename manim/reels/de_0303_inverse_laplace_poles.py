import math
import numpy as np
from topo_studio import *

class DeInverseLaplacePoles(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=303))
        t_main = gradient_serif("Biến Đổi Laplace Ngược", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phân Tích Phân Thức Đơn & Hoàn Thành Bình Phương", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("F(s) = (3s+5) / ((s-1)(s²+2s+5)) → Cực tại s=1 và s=-1±2i", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/3.0), -0.5 + 0.85*y, 0.0])
        ts = np.linspace(0, 3.0, 100)
        m1 = VMobject(color=CORAL, stroke_width=4).set_points_smoothly([to_p(t, math.exp(t*0.6)-1) for t in ts])
        m2 = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(t, math.exp(-t)*(-math.cos(2*t) + 0.5*math.sin(2*t))) for t in ts])
        self.play(Create(m1), Create(m2), run_time=3.0)
        n1 = Text("f(t) = eᵗ - e⁻ᵗ(cos 2t - ½ sin 2t)  (tổ hợp cực thực & phức!)", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(0.2*t), lambda t: math.exp(-0.5*t)*math.cos(2*t), lambda t: math.exp(-0.5*t)*math.sin(2*t)],
            ["1/(s-1) → eᵗ", "(s+1)/((s+1)²+4)", "2/((s+1)²+4)"],
            [CORAL, CYAN, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
