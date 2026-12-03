import math
import numpy as np
from topo_studio import *

class DeEigenRealSaddle(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=403))
        t_main = gradient_serif("Trị Riêng Thực Phân Biệt", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("x' = [[1, 2], [2, 1]] x  ⇒  λ₁ = 3 (Đẩy), λ₂ = -1 (Hút)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hai vectơ riêng v₁=(1,1) và v₂=(1,-1) tạo thành ĐƯỜNG YÊN NGỰ!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        O = np.array([0, 0.35, 0])
        l1 = Line(O + np.array([-1.9, -1.9, 0]), O + np.array([1.9, 1.9, 0]), color=CORAL, stroke_width=3.5)
        l2 = Line(O + np.array([-1.9, 1.9, 0]), O + np.array([1.9, -1.9, 0]), color=MINT, stroke_width=3.5)
        self.play(Create(l1), Create(l2), run_time=1.4)

        # Hyperbolic saddle trajectories
        ts = np.linspace(-0.85, 0.85, 60)
        trajs = VGroup()
        for s1, s2 in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:
            pts = [O + np.array([0.55*s1*(math.exp(t)+math.exp(-t)), 0.55*s2*(math.exp(t)-math.exp(-t)), 0]) for t in ts]
            trajs.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(pts))
        self.play(Create(trajs), run_time=2.8)
        n1 = Text("Quỹ đạo hút vào theo v₂ (λ₂=-1) rồi vọt ra dọc theo v₁ (λ₁=+3)!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(0.35*t), lambda t: math.exp(-0.5*t), lambda t: math.cosh(t*0.35)],
            ["Thành phần e³ᵗ", "Thành phần e⁻ᵗ", "Điểm yên ngựa (Saddle)"],
            [CORAL, MINT, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
