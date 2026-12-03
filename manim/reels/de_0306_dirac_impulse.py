import math
import numpy as np
from topo_studio import *

class DeDiracImpulse(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=306))
        t_main = gradient_serif("Hàm Xung Dirac δ(t - π)", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Cú Búa Gõ Tại t = π: y'' + y = 3δ(t - π), y(0)=y'(0)=0", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Đứng yên trước t = π → Búa gõ truyền xung lượng → Dao động!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/(3*math.pi)), 0.35 + 0.52*y, 0.0])
        spike = Arrow(to_p(math.pi, 0), to_p(math.pi, 3.2), buff=0, color=GOLD, stroke_width=6)
        self.play(Create(spike), run_time=1.2)

        ts1 = np.linspace(0, math.pi, 30)
        ts2 = np.linspace(math.pi, 3*math.pi, 90)
        sol = VMobject(color=CYAN, stroke_width=5.5).set_points_smoothly(
            [to_p(t, 0.0) for t in ts1] + [to_p(t, -3.0*math.sin(t)) for t in ts2]
        )
        self.play(Create(sol), run_time=3.0)
        n1 = Text("y(t) = -3·u_π(t)·sin(t)  — vận tốc y'(t) nhảy bước +3 ngay tại t = π!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 3.0 if abs(t-3.14)<0.25 else 0.0, lambda t: 0.0 if t<3.14 else -3*math.sin(t), lambda t: 0.0 if t<3.14 else -3*math.cos(t)],
            ["Xung búa 3δ(t-π)", "Vị trí y(t)", "Vận tốc y'(t) nhảy!"],
            [GOLD, CYAN, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
