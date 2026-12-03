import math
import numpy as np
from topo_studio import *

class DeFourierTransformLimit(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=808))
        t_main = gradient_serif("Biến Đổi Fourier Liên Tục", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Khi Chu Kỳ L → ∞: Phổ Rời Rạc Thành Phổ Liên Tục F(ω)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Xung vuông miền thời gian biến đổi thành hàm sinc(ω) miền tần số!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(w, y): return np.array([0.45*w, 0.35 + 1.5*y, 0.0])
        ws = np.linspace(-4.5, 4.5, 160)
        sinc_c = VMobject(color=CYAN, stroke_width=5).set_points_smoothly([to_p(w, 1.0 if abs(w)<1e-3 else math.sin(2.5*w)/(2.5*w)) for w in ws])
        self.play(Create(sinc_c), run_time=3.0)
        n1 = Text("F(ω) = ∫ f(t) e^(-iωt) dt  — từ tổng ∑ sang tích phân ∫!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.0 if 2.0<t<4.2 else 0.0, lambda t: 1.0 if abs(t-3.14)<1e-2 else math.sin(3*(t-3.14))/(3*(t-3.14)), lambda t: math.cos(t)],
            ["Xung chữ nhật f(t)", "Phổ sinc(ω)", "Nguyên lý bất định Δt·Δω"],
            [GOLD, CYAN, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
