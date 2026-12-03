import math
import numpy as np
from topo_studio import *

class DeCompetingSpecies(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=508))
        t_main = gradient_serif("Hai Loài Cạnh Tranh", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Cùng Tồn Tại Hòa Bình vs Loại Trừ Cạnh Tranh", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hai đường nullcline cắt nhau tạo điểm cân bằng trong góc phần tư I!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-1.6 + 1.2*x, -1.2 + 1.2*y, 0.0])
        n1_l = Line(to_p(0, 2.5), to_p(2.0, 0), color=CYAN, stroke_width=4)
        n2_l = Line(to_p(0, 1.8), to_p(2.7, 0), color=PINK, stroke_width=4)
        eq = Dot(to_p(1.12, 1.10), radius=0.14, color=MINT)
        self.play(Create(n1_l), Create(n2_l), FadeIn(eq), run_time=2.2)

        for x0, y0 in [(0.3, 2.4), (2.5, 0.3), (2.4, 2.2)]:
            arr = Arrow(to_p(x0, y0), to_p(1.12, 1.10), buff=0.18, color=GOLD, stroke_width=4)
            self.play(Create(arr), run_time=1.0)
        n1 = Text("Khi cạnh tranh nội loài > liên loài, hai loài cùng tồn tại ổn định!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.1 + 0.8*math.exp(-0.5*t), lambda t: 1.1 - 0.6*math.exp(-0.5*t), lambda t: 1.1],
            ["Loài 1 tiến về x*", "Loài 2 tiến về y*", "Cân bằng cộng sinh"],
            [CYAN, PINK, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
