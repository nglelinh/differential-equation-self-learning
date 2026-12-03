import math
import numpy as np
from topo_studio import *

class DeLaplaceAiPoles(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=390))
        t_main = gradient_serif("Laplace Trong AI Khoa Học", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Cực Học Được p = -0.5  ⇔  Nhân Tích Chập Bộ Nhớ e⁻⁰·⁵ᵗ", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Mô hình S4 / Neural Laplace học vị trí cực thay vì từng bước rời rạc!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/5.0), -1.1 + 2.4*y, 0.0])
        ts = np.linspace(0, 5.0, 90)
        ker = VMobject(color=MINT, stroke_width=5.5).set_points_smoothly([to_p(t, math.exp(-0.5*t)) for t in ts])
        self.play(Create(ker), run_time=2.5)
        n1 = Text("Re(p) càng gần 0 ⇒ Bộ nhớ hàm nhân e^(pt) lưu giữ càng lâu!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.2*t), lambda t: math.exp(-0.5*t), lambda t: math.exp(-1.5*t)],
            ["p = -0.2 (Nhớ dài)", "p = -0.5 (Cân bằng)", "p = -1.5 (Quên nhanh)"],
            [MINT, CYAN, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
