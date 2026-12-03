import math
import numpy as np
from topo_studio import *

class DeFourierQualityGallery(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=809))
        t_main = gradient_serif("Đọc Chất Lượng Xấp Xỉ Fourier", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Sai Số L² vs Sai Số Đều Cực Đại (L∞)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hàm trơn: hệ số giảm nhanh 1/n² | Hàm nhảy bậc: chỉ giảm chậm 1/n!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(n, y): return np.array([-2.0 + 4.0*(n/10.0), -1.2 + 2.6*y, 0.0])
        ns = np.linspace(1, 10, 80)
        c_jump = VMobject(color=CORAL, stroke_width=4.5).set_points_smoothly([to_p(n, 1.0/n) for n in ns])
        c_smooth = VMobject(color=MINT, stroke_width=4.5).set_points_smoothly([to_p(n, 1.0/(n**2)) for n in ns])
        self.play(Create(c_jump), Create(c_smooth), run_time=2.8)
        n1 = Text("Hàm càng trơn, phổ Fourier tắt càng nhanh ⇒ ít số hạng đã cực chuẩn!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.0/(1+t), lambda t: 1.0/((1+t)**2), lambda t: math.exp(-0.5*t)],
            ["Gián đoạn (~1/n)", "Liên tục (~1/n²)", "Giải tích (~e⁻ᵃⁿ)"],
            [CORAL, MINT, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
