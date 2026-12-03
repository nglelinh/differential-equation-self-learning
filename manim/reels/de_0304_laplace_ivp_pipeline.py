import math
import numpy as np
from topo_studio import *

class DeLaplaceIvpPipeline(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=304))
        t_main = gradient_serif("Đường Ống Giải IVP Laplace", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("y'' + 4y = 8t,  y(0)=1, y'(0)=2  (Không Cần Tìm Nghiệm Riêng!)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Miền t (Đạo hàm)  →L→  Miền s (Đại số)  →L⁻¹→  Nghiệm y(t)", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/4.0), -1.1 + 0.35*y, 0.0])
        ts = np.linspace(0, 4.0, 100)
        y_hom = VMobject(color=CYAN, stroke_width=3.5, stroke_opacity=0.6).set_points_smoothly([to_p(t, math.cos(2*t)) for t in ts])
        y_tot = VMobject(color=GOLD, stroke_width=5.5).set_points_smoothly([to_p(t, 2*t + math.cos(2*t)) for t in ts])
        self.play(Create(y_hom), run_time=1.8)
        self.play(Create(y_tot), run_time=2.5)
        n1 = Text("Y(s) = (s+2+8/s²)/(s²+4)  ⇒  y(t) = 2t + cos(2t)!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: t*0.3, lambda t: math.cos(2*t), lambda t: t*0.3 + math.cos(2*t)],
            ["Cưỡng bức 2t", "Tự do cos(2t)", "Nghiệm tổng y(t)"],
            [PINK, CYAN, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
