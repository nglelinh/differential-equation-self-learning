import math
import numpy as np
from topo_studio import *

class DeAutonomousPhasePlane(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=501))
        t_main = gradient_serif("Mặt Phẳng Pha Tự Trị", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đường Đẳng Không (Nullclines) x' = 0 và y' = 0", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Giao điểm của 2 đường nullcline chính là ĐIỂM CÂN BẰNG!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        xs = np.linspace(-1.8, 1.8, 80)
        n1_c = VMobject(color=CYAN, stroke_width=4).set_points_smoothly([np.array([x, 0.35 + 0.55*x**2 - 0.6, 0]) for x in xs])
        n2_c = VMobject(color=PINK, stroke_width=4).set_points_smoothly([np.array([x, 0.35 + 0.6*x, 0]) for x in xs])
        eq1 = Dot([1.41, 0.35 + 0.85, 0], radius=0.14, color=GOLD)
        eq2 = Dot([-0.68, 0.35 - 0.41, 0], radius=0.14, color=GOLD)
        self.play(Create(n1_c), Create(n2_c), run_time=2.4)
        self.play(FadeIn(eq1), FadeIn(eq2), run_time=1.0)
        n1 = Text("Nullcline chia mặt phẳng thành các vùng có hướng dòng đồng nhất!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 0.5*(t-3)**2 - 1, lambda t: 0.4*(t-3), lambda t: math.sin(t)],
            ["Nullcline x'=0", "Nullcline y'=0", "Quỹ đạo pha"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
