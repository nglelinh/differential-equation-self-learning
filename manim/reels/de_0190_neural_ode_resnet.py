import math
import numpy as np
from topo_studio import *

class DeNeuralOdeResnet(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1090))
        t_main = gradient_serif("Neural ODE & ResNet", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Khi Bước Nhảy Euler Rời Rạc Tiến Tới Độ Sâu Liên Tục", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. ResNet truyền thống: các bước nhảy Euler rời rạc hₖ₊₁ = hₖ + f(hₖ)", color=CORAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(t, h):
            return np.array([-1.9 + 3.8 * t, -1.25 + 1.15 * h, 0.0])

        ts = np.linspace(0, 1.0, 90)
        exact = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(t, math.exp(t)) for t in ts])
        self.play(Create(exact), run_time=1.4)

        n_tr = ValueTracker(2.0)
        def dyn_euler():
            N = max(2, int(round(n_tr.get_value())))
            dt = 1.0 / N
            pts = [to_p(0, 1.0)]
            h = 1.0
            for k in range(N):
                h = h * (1.0 + dt)
                pts.append(to_p((k + 1) * dt, h))
            g = VGroup()
            for i in range(len(pts) - 1):
                g.add(Line(pts[i], pts[i + 1], color=GOLD, stroke_width=4))
                g.add(Dot(pts[i], radius=0.07, color=CORAL))
            g.add(Dot(pts[-1], radius=0.07, color=CORAL))
            return g

        def dyn_n():
            N = max(2, int(round(n_tr.get_value())))
            return Text(f"Số tầng N = {N} (Δt = {1.0/N:.2f}) → Hội tụ về Neural ODE!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])

        eu = always_redraw(dyn_euler)
        el = always_redraw(dyn_n)
        self.add(eu, el)
        self.play(n_tr.animate.set_value(18.0), run_time=6.0, rate_func=smooth)

        v2 = view_caption("2. Neural ODE dh/dt = f_θ(h, t): Độ sâu vô hạn với bộ nhớ O(1)!", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: (1+0.25)**int(t*1.5), lambda t: math.exp(t*0.3), lambda t: math.exp(-0.5*t)],
            ["ResNet (Euler rời rạc)", "Neural ODE (Liên tục)", "Sai số rời rạc → 0"],
            [GOLD, MINT, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
