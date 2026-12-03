import math
import numpy as np
from topo_studio import *

class DeKoopmanSindy(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=590))
        t_main = gradient_serif("Koopman & Khám Phá SINDy", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Từ Dữ Liệu Quan Sát Tìm Lại Phương Trình Vi Phân Ẩn", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Nâng hệ phi tuyến lên không gian hàm quan sát để tuyến tính hóa!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Noisy data points -> smooth sparse SINDy curve
        ts = np.linspace(-1.8, 1.8, 22)
        rng = np.random.default_rng(590)
        dots = VGroup(*[Dot([t, 0.35 + 0.45*t**2 - 0.6 + rng.normal(0, 0.08), 0], radius=0.08, color=CORAL) for t in ts])
        curve = VMobject(color=MINT, stroke_width=5).set_points_smoothly([np.array([t, 0.35 + 0.45*t**2 - 0.6, 0]) for t in np.linspace(-1.8, 1.8, 80)])
        self.play(FadeIn(dots), run_time=1.4)
        self.play(Create(curve), run_time=2.2)
        n1 = Text("SINDy chọn thưa đúng 2–3 số hạng cốt lõi thay vì mạng đen khổng lồ!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.sin(2*t)*0.5, lambda t: math.cos(t)],
            ["Dữ liệu đo (x, x')", "Hồi quy thưa SINDy", "Toán tử Koopman"],
            [CORAL, MINT, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
