import math
import numpy as np
from topo_studio import *

class DeLyapunovEnergy(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=504))
        t_main = gradient_serif("Hàm Năng Lượng Lyapunov", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Không Cần Giải Nghiệm: Chỉ Cần V(x) > 0 và V'(x) < 0!", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Các đường mức V(x,y) = c như lòng bát: quỹ đạo trượt xuống đáy!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        rings = VGroup(*[Circle(radius=r, color=CYAN, stroke_width=2, stroke_opacity=0.35).move_to([0, 0.35, 0]) for r in [0.5, 1.0, 1.5, 2.0]])
        self.play(Create(rings), run_time=1.4)
        ts = np.linspace(0, 4*math.pi, 140)
        pts = [np.array([1.9*math.exp(-0.22*t)*math.cos(t), 0.35 + 1.9*math.exp(-0.22*t)*math.sin(t), 0]) for t in ts]
        traj = VMobject(color=GOLD, stroke_width=5).set_points_smoothly(pts)
        dot = Dot(pts[0], radius=0.13, color=MINT)
        self.play(Create(traj), MoveAlongPath(dot, traj), run_time=4.0, rate_func=smooth)
        n1 = Text("Năng lượng V(t) giảm ngặt ⇒ Hệ chắc chắn hội tụ về đáy x* = 0!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.4*t), lambda t: -0.4*math.exp(-0.4*t), lambda t: math.cos(t)*math.exp(-0.2*t)],
            ["Năng lượng V(t) > 0", "Đạo hàm V'(t) < 0", "Trạng thái x(t) → 0"],
            [GOLD, CORAL, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
