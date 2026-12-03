import math
import numpy as np
from topo_studio import *

class DeNeuralGreenOperators(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=790))
        t_main = gradient_serif("Hàm Green Học Được (GNO)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Toán Tử Tích Phân Thần Kinh Giải PTVP Biên Tức Thì", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Thay vì giải lại cho mỗi vế phải f(x), mạng AI học trực tiếp nhân G(x, ξ)!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*x, -1.0 + 2.4*y, 0.0])
        xs = np.linspace(0, 1, 90)
        f_in = VMobject(color=PINK, stroke_width=4).set_points_smoothly([to_p(x, 0.5 + 0.35*math.sin(3*math.pi*x)) for x in xs])
        u_out = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(x, 0.8*math.sin(math.pi*x)) for x in xs])
        self.play(Create(f_in), run_time=1.5)
        self.play(Create(u_out), run_time=1.8)
        n1 = Text("u(x) = ∫ G_θ(x, ξ) f(ξ) dξ — tổng quát hóa cho mọi lưới và hình học!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(3*t), lambda t: math.sin(t/2), lambda t: math.exp(-0.4*t)],
            ["Nguồn vào f(x)", "Nghiệm u = G_θ(f)", "Tốc độ suy luận O(1)"],
            [PINK, MINT, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
