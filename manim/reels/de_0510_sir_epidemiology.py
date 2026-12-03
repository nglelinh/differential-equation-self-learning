import math
import numpy as np
from topo_studio import *

class DeSirEpidemiology(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=510))
        t_main = gradient_serif("Mô Hình Dịch Tễ SIR", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Cảm Nhiễm S(t) · Đang Bệnh I(t) · Hồi Phục R(t)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Khi R₀ = βS₀/γ > 1: dịch bùng phát và đạt đỉnh khi S(t) = γ/β!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        S, I, R = 0.98, 0.02, 0.0
        beta, gamma, dt = 1.6, 0.45, 0.05
        s_pts, i_pts, r_pts = [], [], []
        for step in range(180):
            x_scr = -2.1 + 4.2*(step/179.0)
            s_pts.append(np.array([x_scr, -1.2 + 2.8*S, 0]))
            i_pts.append(np.array([x_scr, -1.2 + 2.8*I, 0]))
            r_pts.append(np.array([x_scr, -1.2 + 2.8*R, 0]))
            dS = -beta*S*I
            dI = beta*S*I - gamma*I
            dR = gamma*I
            S += dt*dS; I += dt*dI; R += dt*dR

        self.play(
            Create(VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(s_pts)),
            Create(VMobject(color=CORAL, stroke_width=5).set_points_smoothly(i_pts)),
            Create(VMobject(color=MINT, stroke_width=4.5).set_points_smoothly(r_pts)),
            run_time=3.5
        )
        n1 = Text("Ngưỡng miễn dịch cộng đồng: S < γ/β = 1/R₀ ⇒ I'(t) < 0 (dịch tắt)!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.4*t), lambda t: math.exp(-((t-2.5)**2)*0.8), lambda t: 1-math.exp(-0.4*t)],
            ["S(t) giảm dần", "I(t) đạt đỉnh dịch", "R(t) hồi phục"],
            [CYAN, CORAL, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
