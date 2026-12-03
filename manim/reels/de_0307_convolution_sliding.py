import math
import numpy as np
from topo_studio import *

class DeConvolutionSliding(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=307))
        t_main = gradient_serif("Định Lý Tích Chập", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("L{f * g} = F(s)·G(s)  ⇔  Tích Lũy Quá Khứ", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("(1 * sin)(t) = ∫₀ᵗ sin(t - τ) dτ = 1 - cos(t)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/(2*math.pi)), -1.1 + 1.35*y, 0.0])
        t_tr = ValueTracker(0.2)
        ts = np.linspace(0, 2*math.pi, 100)
        def dyn_conv():
            tv = t_tr.get_value()
            sub = [t for t in ts if t <= tv]
            if len(sub) < 2: sub = [0.0, tv]
            pts = [to_p(t, 1.0 - math.cos(t)) for t in sub]
            return VMobject(color=MINT, stroke_width=5.5).set_points_smoothly(pts)

        def dyn_lbl():
            tv = t_tr.get_value()
            return Text(f"t = {tv:.2f} : (1 * sin)(t) = {1.0 - math.cos(tv):.2f}", font=SERIF, font_size=22, color=MINT).move_to([0, -3.30, 0])

        cv = always_redraw(dyn_conv)
        cl = always_redraw(dyn_lbl)
        self.add(cv, cl)
        self.play(t_tr.animate.set_value(2*math.pi), run_time=5.0, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: math.sin(t), lambda t: 1.0 - math.cos(t)],
            ["1/s → f(t)=1", "1/(s²+1) → sin(t)", "Tích chập 1 - cos(t)"],
            [CYAN, PINK, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
