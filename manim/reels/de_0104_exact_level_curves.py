import math
import numpy as np
from topo_studio import *

class DeExactLevelCurves(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1014))
        t_main = gradient_serif("Phương Trình Toàn Phần", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("(2xy + 3)dx + (x² - 1)dy = 0  ⇔  dF = 0", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Kiểm tra điều kiện toàn phần: ∂M/∂y = 2x = ∂N/∂x", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        # Level curves of F(x, y) = x^2 y + 3x - y = C => y = (C - 3x) / (x^2 - 1) for x > 1.15 or x in (-0.8, 0.8)
        def to_p(x, y):
            return np.array([1.8 * x, 0.35 + 0.55 * y, 0.0])

        c_tr = ValueTracker(-1.5)
        xs = np.linspace(-0.78, 0.78, 80)
        def dyn_lvl():
            C = c_tr.get_value()
            pts = [to_p(x, (C - 3 * x) / (x**2 - 1.0)) for x in xs]
            return VMobject(color=GOLD, stroke_width=5).set_points_smoothly(pts)

        def dyn_lbl():
            C = c_tr.get_value()
            return Text(f"Đường mức F(x, y) = x²y + 3x - y = {C:.2f}", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])

        # Background static family curves
        bg_curves = VGroup()
        for Cv, col in [(-2.0, CYAN), (-0.5, TEAL), (0.8, PINK), (2.0, LAVENDER)]:
            pts = [to_p(x, (Cv - 3 * x) / (x**2 - 1.0)) for x in xs]
            bg_curves.add(VMobject(color=col, stroke_width=2.5, stroke_opacity=0.45).set_points_smoothly(pts))
        self.play(LaggedStart(*[Create(c) for c in bg_curves], lag_ratio=0.25), run_time=2.5)

        v2 = view_caption("2. Tích phân M và khớp N: họ nghiệm chính là các đường mức F = C!", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        live_c = always_redraw(dyn_lvl)
        live_l = always_redraw(dyn_lbl)
        self.add(live_c, live_l)
        self.play(c_tr.animate.set_value(2.0), run_time=5.5, rate_func=smooth)
        self.wait(2.0)

        # Act 3: Gradient orthogonal to level curves
        v3 = view_caption("3. Gradient ∇F = (M, N) luôn vuông góc với đường mức nghiệm!", color=PINK, size=21, y=4.08)
        self.play(ReplacementTransform(v2, v3), run_time=0.7)
        pt0 = to_p(0.0, -2.0)
        grad_arr = Arrow(pt0, pt0 + np.array([0.85, -0.35, 0]), buff=0, color=PINK, stroke_width=5)
        self.play(Create(grad_arr), run_time=1.5)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 2*math.cos(t), lambda t: 2*math.cos(t), lambda t: math.sin(t)],
            ["∂M/∂y = 2x", "∂N/∂x = 2x", "Đường mức F(x,y)=C"],
            [CYAN, TEAL, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
