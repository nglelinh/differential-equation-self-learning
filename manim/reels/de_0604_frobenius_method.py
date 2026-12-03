import math
import numpy as np
from topo_studio import *

class DeFrobeniusMethod(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=604))
        t_main = gradient_serif("Phương Pháp Frobenius", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Giải Quanh Điểm Kỳ Dị Chính Quy: y = xʳ ∑ aₙxⁿ", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Phương trình chỉ số (Indicial Eq) quyết định bậc r ngay tại x = 0!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/2.0), -0.8 + 1.5*y, 0.0])
        xs = np.linspace(0.05, 1.95, 100)
        y_reg = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(x, math.sqrt(x)*(1 - 0.3*x)) for x in xs])
        y_log = VMobject(color=CORAL, stroke_width=4.5).set_points_smoothly([to_p(x, 0.5 + 0.4*math.log(x)) for x in xs])
        self.play(Create(y_reg), Create(y_log), run_time=3.0)
        n1 = Text("Khi r₁ - r₂ ∈ ℤ: nghiệm thứ hai có thể xuất hiện thêm số hạng ln(x)!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sqrt(0.1+t*0.3), lambda t: 0.4*math.log(0.1+t*0.3), lambda t: math.sin(t)],
            ["Nghiệm y₁ = xʳ¹ ∑aₙxⁿ", "Khi r₁-r₂∈ℤ: có ln x", "Mở rộng chuỗi Taylor"],
            [MINT, CORAL, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
