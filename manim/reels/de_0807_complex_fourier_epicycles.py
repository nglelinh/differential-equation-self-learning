import math
import numpy as np
from topo_studio import *

class DeComplexFourierEpicycles(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=807))
        t_main = gradient_serif("Chuỗi Fourier Phức ∑ cₙ e^(inx)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Các Vòng Tròn Quay Phức (Epicycles) Vẽ Mọi Hình Dạng", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Công thức Euler e^(inx) = cos(nx) + i sin(nx) biến mỗi số hạng thành 1 tay quay!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        O = np.array([0, 0.35, 0])
        th = ValueTracker(0.0)
        def dyn_epi():
            t = th.get_value()
            p1 = O + np.array([1.2*math.cos(t), 1.2*math.sin(t), 0])
            p2 = p1 + np.array([0.55*math.cos(3*t), 0.55*math.sin(3*t), 0])
            return VGroup(
                Circle(radius=1.2, color=CYAN, stroke_width=2, stroke_opacity=0.45).move_to(O),
                Circle(radius=0.55, color=PINK, stroke_width=2, stroke_opacity=0.45).move_to(p1),
                Arrow(O, p1, buff=0, color=CYAN, stroke_width=4),
                Arrow(p1, p2, buff=0, color=PINK, stroke_width=4),
                Dot(p2, radius=0.11, color=GOLD),
            )
        epi = always_redraw(dyn_epi)
        ts = np.linspace(0, 2*math.pi, 140)
        path = VMobject(color=GOLD, stroke_width=3.5).set_points_smoothly([O + np.array([1.2*math.cos(t)+0.55*math.cos(3*t), 1.2*math.sin(t)+0.55*math.sin(3*t), 0]) for t in ts])
        self.add(path, epi)
        self.play(th.animate.set_value(2*math.pi), run_time=4.8, rate_func=linear)
        n1 = Text("cₙ = (1/2π) ∫ f(x) e^(-inx) dx  — gói gọn cả aₙ và bₙ thành 1 công thức!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.cos(t)+0.4*math.cos(3*t), lambda t: math.sin(t)+0.4*math.sin(3*t), lambda t: 1.0],
            ["Phần thực Re(f)", "Phần ảo Im(f)", "Tay quay e^(inx)"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
