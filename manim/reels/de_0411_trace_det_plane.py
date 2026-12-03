import math
import numpy as np
from topo_studio import *

class DeTraceDetPlane(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=411))
        t_main = gradient_serif("Bản Đồ (τ, Δ) Phân Loại Ma Trận", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Vết τ = tr(A) & Định Thức Δ = det(A) (Không Cần Giải λ!)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Parabol Δ = τ²/4 chia mặt phẳng thành Nút, Xoắn ốc và Yên ngựa!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(tau, det): return np.array([0.8 * tau, 0.35 + 0.8 * det, 0.0])
        ax = VGroup(Line(to_p(-2.6, 0), to_p(2.6, 0), color=WHITE, stroke_width=2, stroke_opacity=0.5),
                    Line(to_p(0, -2.1), to_p(0, 2.5), color=WHITE, stroke_width=2, stroke_opacity=0.5))
        ts = np.linspace(-2.5, 2.5, 90)
        parab = VMobject(color=GOLD, stroke_width=4).set_points_smoothly([to_p(t, 0.25*t**2) for t in ts])
        self.play(Create(ax), Create(parab), run_time=2.0)

        pts = [
            (to_p(-1.2, 1.5), MINT, "Xoắn ốc hút"),
            (to_p(1.2, 1.5), CORAL, "Xoắn ốc đẩy"),
            (to_p(0.0, -1.2), CYAN, "Yên ngựa (Δ < 0)"),
        ]
        for p, col, lb in pts:
            d = Dot(p, radius=0.14, color=col)
            l = Text(lb, font=SERIF, font_size=19, color=col).next_to(d, DOWN, buff=0.12)
            self.play(FadeIn(d), FadeIn(l), run_time=1.1)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: -1.0, lambda t: 0.25*(t-3.14)**2, lambda t: math.exp(-0.4*t)*math.cos(2*t)],
            ["Δ < 0: Yên ngựa", "Parabol Δ = τ²/4", "τ < 0, Δ > τ²/4: Hút"],
            [CYAN, GOLD, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
