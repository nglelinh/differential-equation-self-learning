import math
import numpy as np
from topo_studio import *

class DeDalembertLimit(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2022))
        t_main = gradient_serif("Giới Hạn d'Alembert", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tại Sao Nghiệm Kép Lại Sinh Ra Nhân Tử t·eʳᵗ?", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Cho r₂ → r₁ trong thương số (eʳ²ᵗ - eʳ¹ᵗ) / (r₂ - r₁)!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def to_p(t, y):
            return np.array([-2.0 + 4.0 * (t / 3.0), -1.2 + 1.8 * y, 0.0])

        ts = np.linspace(0, 3.0, 90)
        target = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([to_p(t, t*math.exp(-t)) for t in ts])
        self.play(Create(target), run_time=1.6)

        eps_tr = ValueTracker(0.8)
        def dyn_diff():
            eps = max(0.02, eps_tr.get_value())
            r1 = -1.0
            r2 = -1.0 + eps
            pts = [to_p(t, (math.exp(r2*t) - math.exp(r1*t)) / eps) for t in ts]
            return VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts)

        def dyn_el():
            eps = eps_tr.get_value()
            return Text(f"r₂ - r₁ = {eps:.2f} → 0  ⇒  Thương số tiến sát t·e⁻ᵗ!", font=SERIF, font_size=21, color=CYAN).move_to([0, -3.30, 0])

        df = always_redraw(dyn_diff)
        el = always_redraw(dyn_el)
        self.add(df, el)
        self.play(eps_tr.animate.set_value(0.03), run_time=5.5, rate_func=smooth)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t), lambda t: (math.exp(-0.4*t)-math.exp(-0.5*t))/0.1, lambda t: t*0.5*math.exp(-0.5*t)],
            ["eʳ¹ᵗ", "Thương d'Alembert", "Giới hạn t·eʳ¹ᵗ"],
            [PINK, CYAN, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
