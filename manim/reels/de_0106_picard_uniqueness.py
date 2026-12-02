import math
import numpy as np
from topo_studio import *

class DePicardUniqueness(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1016))
        t_main = gradient_serif("Tồn Tại & Duy Nhất (Picard)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Lặp Picard y' = y, y(0) = 1 vs Phản Ví Dụ Rẽ Nhánh", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Lặp Picard: mỗi vòng lặp uốn đường cong tiến sát vào eˣ!", color=CYAN, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(x, y):
            return np.array([-0.3 + 1.5 * x, -1.25 + 0.72 * y, 0.0])

        xs = np.linspace(-1.0, 1.45, 90)
        exact = VMobject(color=WHITE, stroke_width=3, stroke_opacity=0.45).set_points_smoothly([to_p(x, math.exp(x)) for x in xs])
        self.play(Create(exact), run_time=1.0)

        polys = [
            (lambda x: 1.0, CYAN, "y₀(x) = 1"),
            (lambda x: 1.0 + x, TEAL, "y₁(x) = 1 + x"),
            (lambda x: 1.0 + x + 0.5*x**2, GOLD, "y₂(x) = 1 + x + x²/2"),
            (lambda x: 1.0 + x + 0.5*x**2 + (x**3)/6.0, MINT, "y₃(x) = 1 + x + x²/2 + x³/6"),
        ]
        prev = None
        for fn, col, lb in polys:
            c = VMobject(color=col, stroke_width=5).set_points_smoothly([to_p(x, fn(x)) for x in xs])
            t = Text(lb, font=SERIF, font_size=22, color=col).move_to([0, -3.30, 0])
            if prev is None:
                self.play(Create(c), FadeIn(t), run_time=1.5)
            else:
                self.play(ReplacementTransform(prev[0], c), ReplacementTransform(prev[1], t), run_time=1.5)
            prev = (c, t)
            self.wait(0.8)

        # Act 2: Non-uniqueness counterexample y' = 3y^{2/3}
        self.play(FadeOut(exact), FadeOut(prev[0]), FadeOut(prev[1]), run_time=0.7)
        v2 = view_caption("2. Mất Lipschitz (y' = 3y²/³): hai nghiệm RẼ NHÁNH từ cùng (0, 0)!", color=CORAL, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        xs2 = np.linspace(0, 1.35, 70)
        br0 = Line([-1.8, 0.0, 0], [1.9, 0.0, 0], color=CYAN, stroke_width=5)
        br1 = VMobject(color=CORAL, stroke_width=5).set_points_smoothly([np.array([-1.8 + 2.7*x, 0.0 + 0.85*(x**3), 0]) for x in xs2])
        n2 = Text("∂f/∂y = 2y⁻¹/³ → ∞ tại y = 0 ⇒ Không duy nhất!", font=SERIF, font_size=21, color=CORAL).move_to([0, -3.30, 0])
        self.play(Create(br0), Create(br1), FadeIn(n2), run_time=2.5)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.exp(t*0.3), lambda t: (t*0.2)**3, lambda t: math.exp(-0.6*t)],
            ["Chuỗi Picard → eˣ", "Rẽ nhánh y = x³", "Sai số hội tụ → 0"],
            [MINT, CORAL, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
