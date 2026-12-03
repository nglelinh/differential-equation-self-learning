import math
import numpy as np
from topo_studio import *

class DeEigenRepeatedShear(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=405))
        t_main = gradient_serif("Trị Riêng Trùng & Nút Suy Biến", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Thiếu Vectơ Riêng ⇒ Cần Vectơ Suy Rộng & Thừa Số t", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Chỉ có 1 đường thẳng riêng duy nhất: quỹ đạo uốn cong hình chữ S!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        eig_line = Line([-2.0, -0.65, 0], [2.0, 1.35, 0], color=GOLD, stroke_width=3.5)
        self.play(Create(eig_line), run_time=1.0)
        ts = np.linspace(-0.8, 1.8, 80)
        for s in [-1, 1]:
            pts = [np.array([s*(1.0 + 1.2*t)*math.exp(-0.8*t), 0.35 + s*(0.5 + 0.6*t + 0.35)*math.exp(-0.8*t) - 0.5*s*math.exp(-0.8*t), 0]) for t in ts]
            pts = [np.array([max(-2.1, min(2.1, p[0])), max(-1.8, min(2.4, p[1])), 0]) for p in pts]
            self.play(Create(VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts)), run_time=1.5)
        n1 = Text("x(t) = c₁e^(λt)v + c₂e^(λt)(t·v + w) — trượt tiếp xúc theo đường riêng!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t), lambda t: t*math.exp(-0.5*t), lambda t: (1+t)*math.exp(-0.5*t)],
            ["e^(λt)", "Thành phần t·e^(λt)", "Nút suy biến (Improper Node)"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
