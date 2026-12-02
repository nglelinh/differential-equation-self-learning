import math
import numpy as np
from topo_studio import *

class DeLogisticMixing(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1017))
        t_main = gradient_serif("Mô Hình Quần Thể Logistic", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("P'(t) = rP(1 - P/K)  — Sức Chứa Môi Trường K", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Tăng trưởng hàm mũ bùng nổ vô hạn vs Logistic ổn định tại K", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(t, P):
            return np.array([-2.1 + 4.2 * (t / 10.0), -1.4 + 3.2 * (P / 1.5), 0.0])

        K_line = DashedLine(to_p(0, 1.0), to_p(10, 1.0), color=GOLD, stroke_width=3)
        K_lbl = Text("Sức chứa K", font=SERIF, font_size=20, color=GOLD).next_to(K_line, UP, buff=0.06)
        half_line = DashedLine(to_p(0, 0.5), to_p(10, 0.5), color=TEAL, stroke_width=1.5, stroke_opacity=0.6)
        self.play(Create(K_line), FadeIn(K_lbl), Create(half_line), run_time=1.2)

        ts = np.linspace(0, 10, 100)
        for P0, col in [(0.12, CYAN), (0.65, MINT), (1.42, CORAL)]:
            pts = [to_p(t, 1.0 / (1.0 + ((1.0 - P0) / P0) * math.exp(-0.8 * t))) for t in ts]
            c = VMobject(color=col, stroke_width=5).set_points_smoothly(pts)
            self.play(Create(c), run_time=2.2, rate_func=smooth)

        n1 = Text("Tốc độ tăng trưởng CỰC ĐẠI tại điểm uốn P = K/2; mọi P₀ > 0 → K!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 1.0 / (1.0 + 7.0*math.exp(-0.9*t)), lambda t: 0.9*(1.0/(1.0+7*math.exp(-0.9*t)))*(1-1.0/(1.0+7*math.exp(-0.9*t))), lambda t: 1.0],
            ["Quần thể P(t) → K", "Tốc độ P'(t) đỉnh K/2", "Ngưỡng cân bằng K"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
