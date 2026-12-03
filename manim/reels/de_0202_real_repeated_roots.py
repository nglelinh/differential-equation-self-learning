import math
import numpy as np
from topo_studio import *

class DeRealRepeatedRoots(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2012))
        t_main = gradient_serif("Nghiệm Thực & Nghiệm Kép", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Δ > 0 (eʳ¹ᵗ, eʳ²ᵗ)  vs  Δ = 0 (eʳᵗ, t·eʳᵗ)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Δ > 0: Hai nghiệm mũ phân biệt tắt dần độc lập", color=CYAN, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def to_p(t, y):
            return np.array([-2.0 + 4.0 * (t / 4.0), -0.8 + 2.4 * y, 0.0])

        ts = np.linspace(0, 4.0, 100)
        c_dist = VMobject(color=CYAN, stroke_width=5).set_points_smoothly([to_p(t, 1.5*math.exp(-t) - 0.5*math.exp(-2*t)) for t in ts])
        c_rep = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([to_p(t, (1.0 + 1.5*t)*math.exp(-1.2*t)) for t in ts])
        n1 = Text("Δ > 0 : y = c₁e⁻ᵗ + c₂e⁻²ᵗ  (tổng hai hàm mũ đơn thuần)", font=SERIF, font_size=20, color=CYAN).move_to([0, -3.30, 0])
        self.play(Create(c_dist), FadeIn(n1), run_time=2.5)
        self.wait(1.8)

        v2 = view_caption("2. Δ = 0: Nhân thêm t để cứu tính độc lập tuyến tính: (c₁ + c₂t)eʳᵗ!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(n1), run_time=0.7)
        n2 = Text("Nhân tử t tạo đỉnh nhô lên rồi mới tắt về 0!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        self.play(Create(c_rep), FadeIn(n2), run_time=2.8)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t), lambda t: t*math.exp(-0.6*t), lambda t: (1+t)*math.exp(-0.6*t)],
            ["eʳᵗ (suy giảm)", "Nhân tử t·eʳᵗ", "Nghiệm kép Δ=0"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
