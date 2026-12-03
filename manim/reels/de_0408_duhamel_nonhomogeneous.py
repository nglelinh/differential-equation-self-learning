import math
import numpy as np
from topo_studio import *

class DeDuhamelNonhomogeneous(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=408))
        t_main = gradient_serif("Hệ Không Thuần Nhất & Duhamel", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("x(t) = e^(At)x₀ + ∫₀ᵗ e^(A(t-s)) b(s) ds", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tách nghiệm: Quá độ (tắt dần về 0) + Cưỡng bức (bám theo nguồn ngoài!)", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/6.0), 0.35 + 1.0*y, 0.0])
        ts = np.linspace(0, 6.0, 120)
        c_ss = VMobject(color=GOLD, stroke_width=3.5, stroke_opacity=0.6).set_points_smoothly([to_p(t, math.sin(2*t)) for t in ts])
        c_tot = VMobject(color=CYAN, stroke_width=5).set_points_smoothly([to_p(t, 1.5*math.exp(-0.7*t) + math.sin(2*t)) for t in ts])
        self.play(Create(c_ss), run_time=1.8)
        self.play(Create(c_tot), run_time=2.8)
        n1 = Text("Khi t lớn: trạng thái đầu phai mờ, hệ dao động đồng bộ với ngoại lực b(t)!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.7*t), lambda t: math.sin(2*t), lambda t: math.exp(-0.7*t)+math.sin(2*t)],
            ["Quá độ e^(At)x₀", "Cưỡng bức (Duhamel)", "Nghiệm tổng x(t)"],
            [PINK, GOLD, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
