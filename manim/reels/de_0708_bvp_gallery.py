import math
import numpy as np
from topo_studio import *

class DeBvpGallery(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=708))
        t_main = gradient_serif("Trực Quan Hóa BVP & Trị Riêng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Thay Đổi Điều Kiện Biên: Dirichlet vs Neumann", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Biên cố định u(0)=u(L)=0 (sin) vs Biên cách nhiệt u'(0)=u'(L)=0 (cos)!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*x, 0.35 + 1.35*y, 0.0])
        xs = np.linspace(0, 1, 90)
        s_c = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(x, math.sin(math.pi*x)) for x in xs])
        c_c = VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly([to_p(x, math.cos(math.pi*x)) for x in xs])
        self.play(Create(s_c), Create(c_c), run_time=2.8)
        n1 = Text("Điều kiện biên quyết định hoàn toàn họ hàm riêng cơ sở của hệ!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t/2), lambda t: math.cos(t/2), lambda t: 1.0],
            ["Dirichlet: sin(nπx/L)", "Neumann: cos(nπx/L)", "Cân bằng λ₀ = 0"],
            [CYAN, GOLD, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
