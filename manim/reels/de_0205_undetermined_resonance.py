import math
import numpy as np
from topo_studio import *

class DeUndeterminedResonance(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2015))
        t_main = gradient_serif("Hệ Số Bất Định & Trùng Nghiệm", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("y'' - 3y' + 2y = 4e²ᵗ  ⇒  Tại Sao Phải Nhân Thêm t?", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Thử y_p = A·e²ᵗ: bị vế trái triệt tiêu về 0 (vì r=2 là nghiệm thuần nhất!)", color=CORAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def to_p(t, y):
            return np.array([-2.0 + 4.0 * (t / 1.5), -1.3 + 0.16 * y, 0.0])

        ts = np.linspace(0, 1.45, 80)
        y_hom = VMobject(color=CYAN, stroke_width=4, stroke_opacity=0.6).set_points_smoothly([to_p(t, math.exp(2*t)) for t in ts])
        self.play(Create(y_hom), run_time=1.8)
        self.wait(1.4)

        v2 = view_caption("2. Nhân thêm t: y_p = A·t·e²ᵗ thoát khỏi hạt nhân ⇒ A = 4!", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        y_part = VMobject(color=GOLD, stroke_width=5.5).set_points_smoothly([to_p(t, 4*t*math.exp(2*t)*0.35) for t in ts])
        n1 = Text("Quy tắc vàng: trùng nghiệm bội s thì nhân thêm tˢ vào hàm thử!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(y_part), FadeIn(n1), run_time=2.5)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.exp(t*0.3), lambda t: 0.0, lambda t: t*0.3*math.exp(t*0.3)],
            ["Thuần nhất e²ᵗ", "Thử A·e²ᵗ → 0!", "Đúng: 4t·e²ᵗ"],
            [CYAN, CORAL, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
