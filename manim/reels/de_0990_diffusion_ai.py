import math
import numpy as np
from topo_studio import *

class DeDiffusionAi(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=5309))
        t_main = gradient_serif("Mô Hình Khuếch Tán AI (Diffusion Models)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phá Hủy Dữ Liệu Bằng PT Nhiệt → Đảo Ngược Thời Gian Tạo Ảnh!", size=25, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Forward SDE làm mờ ảnh thành nhiễu Gauss; Reverse SDE tái tạo ảnh!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.1)

        xs = np.linspace(-2.0, 2.0, 120)
        mode = "diffusion_reverse"
        if mode in ("gaussian_spread", "gaussian_delta", "diffusion_reverse"):
            sigmas = [0.28, 0.55, 1.05] if mode != "diffusion_reverse" else [1.15, 0.55, 0.28]
            cols = [CORAL, GOLD, CYAN]
            for s, col in zip(sigmas, cols):
                pts = [np.array([x, -1.1 + 2.6*math.exp(-0.5*(x/s)**2)/(s*2.2), 0]) for x in xs]
                self.play(Create(VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)), run_time=1.0)
        elif mode == "cfl_blowup":
            good = [np.array([x, 0.35 + 1.1*math.cos(x), 0]) for x in xs]
            bad = [np.array([x, 0.35 + 1.1*((-1)**i)*0.75, 0]) for i, x in enumerate(np.linspace(-2.0, 2.0, 28))]
            self.play(Create(VMobject(color=MINT, stroke_width=4.5).set_points_smoothly(good)), run_time=1.2)
            self.play(Create(VMobject(color=CORAL, stroke_width=3.5).set_points_as_corners(bad)), run_time=1.4)
        elif mode == "brownian_sqrt":
            ts = np.linspace(0.05, 4.0, 100)
            up = [np.array([-2.0 + t, 0.35 + 0.9*math.sqrt(t), 0]) for t in ts]
            dn = [np.array([-2.0 + t, 0.35 - 0.9*math.sqrt(t), 0]) for t in ts]
            self.play(Create(VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(up)),
                      Create(VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(dn)), run_time=2.2)
        else:
            for amp, k, col in [(1.35, 1.0, CORAL), (0.85, 1.0, GOLD), (0.45, 1.0, CYAN)]:
                pts = [np.array([x, -0.5 + amp*math.cos(k*x*0.75), 0]) for x in xs]
                self.play(Create(VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)), run_time=1.0)

        n1 = Text("Trái tim của Stable Diffusion, Sora và sinh phân tử 2024–2026!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.6)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.3*t), lambda t: math.exp(-0.5*(t-3.14)**2), lambda t: math.sin(t)],
            ["Suy giảm e^(-λt)", "Phân bố nhiệt u(x,t)", "Khuếch tán đều"],
            [CORAL, CYAN, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.1)
        self.wait(1.8)
