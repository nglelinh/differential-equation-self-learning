import math
import numpy as np
from topo_studio import *

class DeLorenzChaos(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=509))
        t_main = gradient_serif("Hỗn Loạn & Cánh Bướm Lorenz", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hệ 3D Tất Định Nhưng Không Thể Dự Báo Dài Hạn!", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tập hút lạ Lorenz (Strange Attractor): sai lệch 10⁻⁶ tách rời hẳn!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Integrate Lorenz system
        x, y, z = 1.0, 1.0, 1.0
        dt = 0.012
        pts = []
        for _ in range(950):
            dx = 10.0*(y - x)
            dy = x*(28.0 - z) - y
            dz = x*y - (8.0/3.0)*z
            x += dt*dx; y += dt*dy; z += dt*dz
            pts.append([x*0.075, y*0.075, (z - 25.0)*0.075])
        pts3d = np.array(pts[::4])

        az = ValueTracker(0.4)
        lor = always_redraw(lambda: depth_sorted_glow_tube(pts3d, rot_matrix(0.5, az.get_value()), center_y=0.35, scale=0.95, closed=False, core_color="#e0f2fe", glow_color=PINK, core_w=7.5))
        self.play(FadeIn(lor), run_time=1.0)
        n1 = Text("Số mũ Lyapunov λ_max > 0 ⇒ Hai quỹ đạo sát nhau tách theo hàm mũ!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.2), run_time=5.2, rate_func=linear)

        waves = make_waveform_trio(
            [lambda t: math.sin(2*t)*math.cos(0.7*t), lambda t: math.cos(3*t)*math.sin(0.5*t), lambda t: math.exp(0.25*t)],
            ["x(t) đảo cánh bướm", "z(t) dao động lạ", "Sai số tăng e^(λt)"],
            [CYAN, PINK, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
