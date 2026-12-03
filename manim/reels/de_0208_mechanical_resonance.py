import math
import numpy as np
from topo_studio import *

class DeMechanicalResonance(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2018))
        t_main = gradient_serif("Dao Động & Cộng Hưởng", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("x'' + 0.4x' + 4x = F₀ cos(ωt)  (Tần Số Riêng ω₀ = 2)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Quét tần số ngoại lực ω từ 0.4 → 3.6 để tìm đỉnh cộng hưởng!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def amp(w):
            return 1.0 / math.sqrt((4.0 - w**2)**2 + (0.4*w)**2)

        def to_p(w, A):
            return np.array([-2.0 + 4.0 * ((w - 0.3) / 3.4), -1.35 + 2.4 * A, 0.0])

        ws = np.linspace(0.4, 3.6, 120)
        res_curve = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(w, amp(w)) for w in ws])
        self.play(Create(res_curve), run_time=2.5)

        w_tr = ValueTracker(0.5)
        dot = always_redraw(lambda: Dot(to_p(w_tr.get_value(), amp(w_tr.get_value())), radius=0.13, color=GOLD))
        lbl = always_redraw(lambda: Text(f"ω = {w_tr.get_value():.2f}  ⇒  Biên độ A(ω) = {amp(w_tr.get_value()):.2f}", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0]))
        self.add(dot, lbl)
        self.play(w_tr.animate.set_value(1.98), run_time=3.5, rate_func=smooth)
        self.wait(1.5)
        self.play(w_tr.animate.set_value(3.4), run_time=2.5, rate_func=smooth)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: 0.4*math.cos(t), lambda t: 1.25*math.cos(2*t), lambda t: 0.3*math.cos(3.4*t)],
            ["ω < ω₀ (Biên độ nhỏ)", "ω ≈ ω₀ = 2 (CỘNG HƯỞNG!)", "ω > ω₀ (Tắt nhanh)"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
