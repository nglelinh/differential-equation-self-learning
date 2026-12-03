import math
import numpy as np
from topo_studio import *

class DeEulerCauchyEq(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=603))
        t_main = gradient_serif("Phương Trình Euler–Cauchy", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("x²y'' + a·x·y' + b·y = 0  ⇒  Thử Nghiệm Lũy Thừa xʳ", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("3 dạng nghiệm tại điểm kỳ dị chính quy x = 0: xʳ, xʳ ln x, x^α cos(β ln x)", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/2.5), 0.35 + 1.1*y, 0.0])
        xs = np.linspace(0.08, 2.4, 120)
        c1 = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(x, 0.5*x**1.4) for x in xs])
        c2 = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly([to_p(x, 0.6*x*math.log(x)) for x in xs])
        c3 = VMobject(color=PINK, stroke_width=4.5).set_points_smoothly([to_p(x, 0.9*math.sqrt(x)*math.cos(4*math.log(x))) for x in xs])
        self.play(Create(c1), Create(c2), Create(c3), run_time=3.2)
        n1 = Text("Phép thế x = eᵗ biến Euler–Cauchy thành PTVP hệ số hằng theo t!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: (0.2+t*0.3)**1.3, lambda t: (0.2+t*0.3)*math.log(0.2+t*0.3), lambda t: math.cos(3*math.log(0.2+t*0.4))],
            ["Thực phân biệt xʳ", "Nghiệm kép xʳ ln x", "Phức cos(β ln x)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
