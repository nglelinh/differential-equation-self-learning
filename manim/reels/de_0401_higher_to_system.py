import math
import numpy as np
from topo_studio import *

class DeHigherToSystem(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=401))
        t_main = gradient_serif("Hệ PTVP & Không Gian Pha", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Chuyển PTVP Bậc 3 Thành Hệ Bậc 1 Trong ℝ³", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Đặt x₁ = y, x₂ = y', x₃ = y'' ⇒ Quỹ đạo 3D x'(t) = Ax + b(t)", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ts = np.linspace(0, 4*math.pi, 180)
        pts3d = np.array([[1.4*math.exp(-0.08*t)*math.cos(t), 1.4*math.exp(-0.08*t)*math.sin(t), -1.0 + 2.0*(t/(4*math.pi))] for t in ts])
        az = ValueTracker(0.5)
        traj = always_redraw(lambda: depth_sorted_glow_tube(pts3d, rot_matrix(0.55, az.get_value()), center_y=0.35, scale=0.92, closed=False, core_color="#e0f2fe", glow_color=CYAN, core_w=9.5))
        self.play(FadeIn(traj), run_time=1.0)
        n1 = Text("Mọi PTVP bậc n đều quy về 1 hệ bậc nhất duy nhất trong ℝⁿ!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.8), run_time=5.2, rate_func=linear)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.15*t)*math.cos(2*t), lambda t: -math.exp(-0.15*t)*math.sin(2*t), lambda t: math.sin(t)],
            ["x₁ = y(t)", "x₂ = y'(t)", "x₃ = y''(t)"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
