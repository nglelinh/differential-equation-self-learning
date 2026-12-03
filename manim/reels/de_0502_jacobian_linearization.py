import math
import numpy as np
from topo_studio import *

class DeJacobianLinearization(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=502))
        t_main = gradient_serif("Tuyến Tính Hóa Jacobian", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phóng To Gần Điểm Cân Bằng: Hệ Phi Tuyến ≈ Hệ Tuyến Tính", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Con lắc θ'' + sin(θ) = 0 quanh θ = 0: sin(θ) ≈ θ!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ts = np.linspace(0, 2*math.pi, 100)
        for r, col in [(0.55, MINT), (1.05, CYAN), (1.65, GOLD)]:
            pts = [np.array([r*math.cos(t), 0.35 + r*math.sin(t)*(1.0 - 0.08*r*math.cos(t)**2), 0]) for t in ts]
            self.play(Create(VMobject(color=col, stroke_width=4).set_points_smoothly(pts)), run_time=1.2)
        n1 = Text("Ma trận Jacobian J(x*) quyết định dáng điệu cục bộ (Hartman–Grobman)!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: t - 3.14, lambda t: math.cos(t)],
            ["Phi tuyến sin(θ)", "Xấp xỉ Jacobian θ", "Quỹ đạo gần gốc"],
            [GOLD, MINT, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
