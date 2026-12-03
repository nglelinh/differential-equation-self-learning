import math
import numpy as np
from topo_studio import *

class DePredatorPrey(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=507))
        t_main = gradient_serif("Con Mồi – Thú Săn Mồi", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hệ Lotka–Volterra: Chu Kỳ Đóng Kín Trên Mặt Phẳng Pha", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Thỏ tăng → Cáo tăng → Thỏ giảm → Cáo giảm → Lặp lại mãi mãi!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Simulate Lotka-Volterra closed orbits
        def sim_lv(x0, y0, steps=220, dt=0.04):
            x, y = x0, y0
            pts = []
            for _ in range(steps):
                pts.append(np.array([-1.6 + 1.1*x, -1.2 + 1.1*y, 0.0]))
                dx = x*(1.2 - 0.8*y)
                dy = y*(-1.0 + 0.7*x)
                x += dt*dx; y += dt*dy
            return pts

        for x0, y0, col in [(1.8, 1.5, CYAN), (2.4, 1.5, GOLD), (3.0, 1.5, PINK)]:
            pts = sim_lv(x0, y0)
            self.play(Create(VMobject(color=col, stroke_width=4).set_points_smoothly(pts)), run_time=1.6)
        n1 = Text("Bất biến bảo toàn V(x,y) giữ quỹ đạo đóng kín quanh điểm cân bằng!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.5 + 0.8*math.sin(t), lambda t: 1.5 - 0.7*math.cos(t), lambda t: 1.0],
            ["Con mồi (Thỏ)", "Thú săn (Cáo) lệch pha", "Chu kỳ bảo toàn"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
