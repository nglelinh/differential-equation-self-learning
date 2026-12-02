import math
import numpy as np
from topo_studio import *

class DeIsoclinesGallery(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1020))
        t_main = gradient_serif("Đường Đẳng Khuynh", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Vẽ Trường Hướng y' = y - t Bằng Tay Trong 3 Bước", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Trên mỗi đường y - t = c, mọi tiếp tuyến có CÙNG độ dốc c!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(t, y):
            return np.array([1.0 * t, 0.35 + 0.75 * y, 0.0])

        for c_val, col in [(-1.0, CYAN), (0.0, GOLD), (1.0, PINK)]:
            ts = np.linspace(-1.8, 1.8, 7)
            iso = DashedLine(to_p(-1.8, -1.8 + c_val), to_p(1.8, 1.8 + c_val), color=col, stroke_width=2, stroke_opacity=0.5)
            ticks = VGroup()
            dv = np.array([1.0, 0.75 * c_val, 0.0]); dv = dv / np.linalg.norm(dv) * 0.16
            for t in ts:
                y = t + c_val
                if -2.4 <= y <= 2.4:
                    p = to_p(t, y)
                    ticks.add(Line(p - dv, p + dv, color=col, stroke_width=3.5))
            self.play(Create(iso), Create(ticks), run_time=1.5)

        v2 = view_caption("2. Đường thẳng đặc biệt y = t + 1 phân chia các nghiệm cong!", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        ts_c = np.linspace(-1.8, 1.3, 80)
        sol_line = Line(to_p(-1.8, -0.8), to_p(1.8, 2.8), color=MINT, stroke_width=5)
        sol_up = VMobject(color=GOLD, stroke_width=4).set_points_smoothly([to_p(t, t + 1 + 0.3*math.exp(t)) for t in ts_c])
        sol_dn = VMobject(color=CYAN, stroke_width=4).set_points_smoothly([to_p(t, t + 1 - 0.3*math.exp(t)) for t in ts_c])
        n1 = Text("Nghiệm tổng quát: y(t) = t + 1 + C·eᵗ", font=SERIF, font_size=22, color=MINT).move_to([0, -3.30, 0])
        self.play(Create(sol_line), Create(sol_up), Create(sol_dn), FadeIn(n1), run_time=2.8)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: t/3.0 - 1, lambda t: t/3.0, lambda t: t/3.0 + 1],
            ["Đẳng khuynh c=-1", "Đẳng khuynh c=0", "Đẳng khuynh c=+1"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
