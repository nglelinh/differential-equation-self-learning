import math
import numpy as np
from topo_studio import *

class DeEigenComplexSpiral(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=404))
        t_main = gradient_serif("Trị Riêng Phức & Xoắn Ốc", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("λ = -1 ± 2i  ⇒  Phần Thực Hút Vào, Phần Ảo Xoay Tròn", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Re(λ) = -1 < 0 kéo bán kính e⁻ᵗ; Im(λ) = 2 quay với chu kỳ π!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ts = np.linspace(0, 3.2*math.pi, 160)
        pts = [np.array([1.9*math.exp(-0.28*t)*math.cos(t), 0.35 + 1.9*math.exp(-0.28*t)*math.sin(t), 0]) for t in ts]
        spiral = VMobject(color=CYAN, stroke_width=5).set_points_smoothly(pts)
        dot = Dot(pts[0], radius=0.12, color=GOLD)
        self.play(Create(spiral), MoveAlongPath(dot, spiral), run_time=4.5, rate_func=smooth)
        n1 = Text("Xoắn ốc hút về gốc O (Spiral Sink) khi Re(λ) < 0!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.35*t)*math.cos(2*t), lambda t: math.exp(-0.35*t)*math.sin(2*t), lambda t: math.exp(-0.35*t)],
            ["x₁(t) = e⁻ᵗ cos 2t", "x₂(t) = e⁻ᵗ sin 2t", "Bán kính e⁻ᵗ → 0"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
