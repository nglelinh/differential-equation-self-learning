import math
import numpy as np
from topo_studio import *

class DePoleMapGallery(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=309))
        t_main = gradient_serif("Bản Đồ Cực Mặt Phẳng Phức", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đọc Ngay Hành Vi Hệ Từ Vị Trí Cực s = σ ± iω", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Nửa trái (σ < 0): tắt dần | Trục ảo (σ = 0): dao động | Nửa phải: bùng nổ", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        im_axis = DashedLine([0, -1.9, 0], [0, 2.6, 0], color=GOLD, stroke_width=2.5)
        re_axis = Line([-2.2, 0.35, 0], [2.2, 0.35, 0], color=WHITE, stroke_width=1.5, stroke_opacity=0.4)
        self.play(Create(im_axis), Create(re_axis), run_time=0.8)

        poles = [
            ([-1.55, 1.35, 0], [-1.55, -0.65, 0], MINT, "σ < 0"),
            ([0.0, 1.35, 0], [0.0, -0.65, 0], GOLD, "σ = 0"),
            ([1.55, 1.35, 0], [1.55, -0.65, 0], CORAL, "σ > 0"),
        ]
        for p1, p2, col, lb in poles:
            d1, d2 = Dot(p1, radius=0.14, color=col), Dot(p2, radius=0.14, color=col)
            t = Text(lb, font=SERIF, font_size=22, color=col).next_to(d1, UP, buff=0.14)
            self.play(FadeIn(d1), FadeIn(d2), FadeIn(t), run_time=1.3)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t)*math.cos(3*t), lambda t: math.cos(3*t), lambda t: math.exp(0.25*t)*math.cos(3*t)],
            ["σ < 0: Tắt dần", "σ = 0: Điều hòa", "σ > 0: Bùng nổ"],
            [MINT, GOLD, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
