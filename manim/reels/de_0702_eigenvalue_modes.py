import math
import numpy as np
from topo_studio import *

class DeEigenvalueModes(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=702))
        t_main = gradient_serif("Bài Toán Trị Riêng & Hàm Riêng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("y'' + λy = 0, y(0)=y(π)=0  ⇒  λₙ = n², yₙ = sin(nx)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Chỉ những tần số rời rạc λ = 1, 4, 9,... mới khép vừa vào hai đầu!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/math.pi), 0.35 + 1.35*y, 0.0])
        xs = np.linspace(0, math.pi, 100)
        for n, col in [(1, CYAN), (2, GOLD), (3, PINK)]:
            self.play(Create(VMobject(color=col, stroke_width=4.5).set_points_smoothly([to_p(x, math.sin(n*x)) for x in xs])), run_time=1.1)
        n1 = Text("Phổ trị riêng rời rạc: các họa âm đứng yên trên dây đàn!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(0.5*t), lambda t: math.sin(t), lambda t: math.sin(1.5*t)],
            ["n=1 (λ=1)", "n=2 (λ=4)", "n=3 (λ=9)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
