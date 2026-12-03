import math
import numpy as np
from topo_studio import *

class DeCompartmentModels(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=410))
        t_main = gradient_serif("Mô Hình Ngăn (Dược Động Học)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dạ Dày (x₁) →k₁=2→ Máu (x₂) →k₂=1→ Thải Trừ", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Lượng thuốc trong dạ dày giảm dần e⁻²ᵗ; trong máu đạt ĐỈNH rồi giảm!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/4.0), -1.2 + 2.8*y, 0.0])
        ts = np.linspace(0, 4.0, 100)
        x1_c = VMobject(color=CORAL, stroke_width=5).set_points_smoothly([to_p(t, math.exp(-2*t)) for t in ts])
        x2_c = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(t, 2.0*(math.exp(-t) - math.exp(-2*t))) for t in ts])
        self.play(Create(x1_c), Create(x2_c), run_time=3.2)
        n1 = Text("Nồng độ máu x₂(t) đạt cực đại C_max tại t = ln(2) ≈ 0.69h!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-1.5*t), lambda t: 2*(math.exp(-0.7*t)-math.exp(-1.5*t)), lambda t: 1-math.exp(-0.7*t)],
            ["Dạ dày x₁(t)", "Máu x₂(t) (đỉnh C_max)", "Lượng thải trừ"],
            [CORAL, MINT, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
