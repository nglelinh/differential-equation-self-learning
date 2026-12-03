import math
import numpy as np
from topo_studio import *

class DeHopfBifurcation(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=511))
        t_main = gradient_serif("Rẽ Nhánh Hopf", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("r' = r(μ - r²), θ' = 1 : Điểm Cân Bằng Nở Thành Vòng Tròn!", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Khi μ đi từ âm → dương, gốc O mất ổn định & sinh chu trình r = √μ!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        mu_tr = ValueTracker(-0.5)
        def dyn_hopf():
            mu = mu_tr.get_value()
            if mu <= 0.02:
                return Dot([0, 0.35, 0], radius=0.14, color=CYAN)
            r = 1.45 * math.sqrt(mu)
            return VGroup(
                Dot([0, 0.35, 0], radius=0.10, color=CORAL),
                Circle(radius=r, color=MINT, stroke_width=5).move_to([0, 0.35, 0]),
            )
        def dyn_ml():
            mu = mu_tr.get_value()
            if mu <= 0.02:
                return Text(f"μ = {mu:.2f} ≤ 0 : Điểm cân bằng ổn định tại gốc O", font=SERIF, font_size=21, color=CYAN).move_to([0, -3.30, 0])
            return Text(f"μ = {mu:.2f} > 0 : Nở thành Chu trình giới hạn r = √μ!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])

        hp = always_redraw(dyn_hopf)
        hl = always_redraw(dyn_ml)
        self.add(hp, hl)
        self.play(mu_tr.animate.set_value(1.2), run_time=5.0, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 0.0 if t < 2.2 else math.sqrt(t-2.2)*0.7, lambda t: math.cos(3*t), lambda t: math.sin(3*t)],
            ["Bán kính r = √μ", "Dao động x(t)", "Dao động y(t)"],
            [MINT, CYAN, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
