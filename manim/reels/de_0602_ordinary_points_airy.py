import math
import numpy as np
from topo_studio import *

class DeOrdinaryPointsAiry(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=602))
        t_main = gradient_serif("Nghiệm Chuỗi Tại Điểm Thường", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phương Trình Airy: y'' - x·y = 0  (Hệ Thức Truy Hồi)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Khi x < 0: dao động | Khi x > 0: tắt dần hoặc bùng nổ (cầu nối lượng tử!)", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Numerical integration of Airy Ai-like / Bi-like behavior
        def to_p(x, y): return np.array([0.48*x, 0.35 + 1.15*y, 0.0])
        xs = np.linspace(-4.2, 2.2, 120)
        # Approximate Ai(x): oscillating for x<0, decaying for x>0
        ai_pts = [to_p(x, math.sin(0.67*((-x)**1.5) + math.pi/4)/((1+(-x))**0.25) if x < 0 else 0.7*math.exp(-0.67*(x**1.5))) for x in xs]
        self.play(Create(VMobject(color=CYAN, stroke_width=5).set_points_smoothly(ai_pts)), run_time=3.2)
        n1 = Text("aₙ₊₃ = aₙ / ((n+3)(n+2))  ⇒  Chuỗi hội tụ với mọi x ∈ ℝ!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(2*t) if t < 3.14 else math.exp(-(t-3.14)), lambda t: math.cos(t), lambda t: math.exp(-0.4*t)],
            ["Airy Ai(x)", "Miền dao động x<0", "Miền suy giảm x>0"],
            [CYAN, MINT, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
