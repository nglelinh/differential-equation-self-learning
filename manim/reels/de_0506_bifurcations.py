import math
import numpy as np
from topo_studio import *

class DeBifurcations(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=506))
        t_main = gradient_serif("Rẽ Nhánh Chạc Ba (Pitchfork)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("x' = μx - x³ : Khi Tham Số μ Vượt 0, 1 Đáy Tách Làm 2!", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Biểu đồ rẽ nhánh: μ < 0 (1 nhánh ổn định) → μ > 0 (tách đôi ±√μ)", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(mu, x): return np.array([1.1 * mu, 0.35 + 1.1 * x, 0.0])
        pre = Line(to_p(-1.8, 0), to_p(0, 0), color=MINT, stroke_width=5)
        post_mid = DashedLine(to_p(0, 0), to_p(1.8, 0), color=CORAL, stroke_width=4)
        ms = np.linspace(0, 1.8, 70)
        up = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(m, math.sqrt(m)) for m in ms])
        dn = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(m, -math.sqrt(m)) for m in ms])
        self.play(Create(pre), run_time=1.4)
        self.play(Create(post_mid), Create(up), Create(dn), run_time=2.5)
        n1 = Text("Thay đổi nhỏ của tham số μ làm cấu trúc cân bằng biến đổi đột ngột!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sqrt(max(0, t-3.14)), lambda t: -math.sqrt(max(0, t-3.14)), lambda t: 0.0],
            ["Nhánh +√μ (ổn định)", "Nhánh -√μ (ổn định)", "Nhánh giữa (mất ổn định)"],
            [MINT, CYAN, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
