import math
import numpy as np
from topo_studio import *

class DeWronskianAbel(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2020))
        t_main = gradient_serif("Wronskian & Định Lý Abel", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Diện Tích Hình Bình Hành Của (y₁, y₁') Và (y₂, y₂')", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("W(t) = det([y₁, y₂; y₁', y₂']) = diện tích có hướng của hai vectơ!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        O = np.array([0, 0.35, 0])
        t_tr = ValueTracker(0.0)
        def dyn_para():
            tv = t_tr.get_value()
            v1 = np.array([1.45*math.cos(tv), -1.45*math.sin(tv), 0])
            v2 = np.array([1.45*math.sin(tv), 1.45*math.cos(tv), 0])
            poly = Polygon(O, O+v1, O+v1+v2, O+v2, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.5)
            a1 = Arrow(O, O+v1, buff=0, color=CYAN, stroke_width=4.5)
            a2 = Arrow(O, O+v2, buff=0, color=PINK, stroke_width=4.5)
            return VGroup(poly, a1, a2)

        para_g = always_redraw(dyn_para)
        self.add(para_g)
        n1 = Text("Với (cos t, sin t): W(t) = cos²t + sin²t = 1 ≠ 0 ⇒ Độc lập!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), t_tr.animate.set_value(2*math.pi), run_time=5.5, rate_func=linear)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.sin(t), lambda t: 1.0],
            ["y₁ = cos(t)", "y₂ = sin(t)", "W(t) = 1 (Abel)"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
