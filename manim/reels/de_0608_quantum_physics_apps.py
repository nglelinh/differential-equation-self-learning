import math
import numpy as np
from topo_studio import *

class DeQuantumPhysicsApps(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=608))
        t_main = gradient_serif("Ứng Dụng Vật Lý: Cầu Điều Hòa", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Từ PTVP Chuỗi Đến Quỹ Đạo Electron & Sóng Điện Từ", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hàm cầu điều hòa Y_l^m(θ, φ) = P_l^m(cos θ) e^(imφ) trên mặt cầu!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ts = np.linspace(0, 2*math.pi, 180, endpoint=False)
        pts3d = np.array([[1.4*(1 + 0.35*math.cos(3*t))*math.cos(t), 1.4*(1 + 0.35*math.cos(3*t))*math.sin(t), 0.7*math.sin(3*t)] for t in ts])
        az = ValueTracker(0.4)
        orb = always_redraw(lambda: depth_sorted_glow_tube(pts3d, rot_matrix(0.55, az.get_value()), center_y=0.35, scale=0.92, core_color="#fdf2f8", glow_color=LAVENDER, core_w=9.5))
        self.play(FadeIn(orb), run_time=1.0)
        n1 = Text("Nghiệm Frobenius sinh ra hình dạng orbital s, p, d, f trong hóa lượng tử!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.6), run_time=4.8, rate_func=linear)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: 0.5*(3*math.cos(t)**2-1), lambda t: math.sin(3*t)],
            ["Orbital p (l=1)", "Orbital d (l=2)", "Pha phương vị e^(imφ)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
