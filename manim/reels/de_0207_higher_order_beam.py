import math
import numpy as np
from topo_studio import *

class DeHigherOrderBeam(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2017))
        t_main = gradient_serif("PTVP Tuyến Tính Bậc Cao", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dầm Đàn Hồi y⁽⁴⁾ - 16y = 0  ⇔  r⁴ = 16", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. 4 nghiệm đặc trưng r = ±2, ±2i nằm đối xứng trên mặt phẳng phức!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        c_ring = Circle(radius=1.55, color=TEAL, stroke_width=2.5, stroke_opacity=0.6).move_to([0, 0.35, 0])
        roots = [
            (np.array([1.55, 0.35, 0]), CORAL, "r₁=+2 (e²ᵗ)"),
            (np.array([-1.55, 0.35, 0]), CYAN, "r₂=-2 (e⁻²ᵗ)"),
            (np.array([0, 1.90, 0]), GOLD, "r₃=+2i (cos 2t)"),
            (np.array([0, -1.20, 0]), PINK, "r₄=-2i (sin 2t)"),
        ]
        self.play(Create(c_ring), run_time=1.0)
        for p, col, txt in roots:
            d = Dot(p, radius=0.14, color=col)
            l = Text(txt, font=SERIF, font_size=19, color=col).next_to(d, UP if p[1] >= 0.35 else DOWN, buff=0.12)
            self.play(FadeIn(d), FadeIn(l), run_time=0.9)
        self.wait(1.5)

        n1 = Text("4 nghiệm đặc trưng ⇒ Không gian nghiệm 4 chiều kết hợp mũ & sóng!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t), lambda t: math.cos(2*t), lambda t: math.sin(2*t)],
            ["Thành phần mũ e⁻²ᵗ", "Dao động cos(2t)", "Dao động sin(2t)"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
