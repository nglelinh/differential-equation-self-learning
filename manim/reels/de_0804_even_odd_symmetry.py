import math
import numpy as np
from topo_studio import *

class DeEvenOddSymmetry(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=804))
        t_main = gradient_serif("Hàm Chẵn & Hàm Lẻ (Fourier)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đối Xứng Trục Tung (Chỉ Cos) vs Đối Xứng Tâm (Chỉ Sin)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hàm chẵn f(-x) = f(x) ⇒ bₙ = 0 | Hàm lẻ f(-x) = -f(x) ⇒ aₙ = 0!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([1.2*x, 0.35 + 0.85*y, 0.0])
        xs = np.linspace(-1.6, 1.6, 80)
        even_c = VMobject(color=CYAN, stroke_width=5).set_points_smoothly([to_p(x, x**2 - 0.8) for x in xs])
        odd_c = VMobject(color=PINK, stroke_width=5).set_points_smoothly([to_p(x, 0.5*x**3) for x in xs])
        self.play(Create(even_c), Create(odd_c), run_time=2.8)
        n1 = Text("Tận dụng tính chẵn/lẻ giúp GIẢM NỬA công thức tích phân!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.sin(t), lambda t: 0.0],
            ["Chẵn: chỉ cos(nx)", "Lẻ: chỉ sin(nx)", "Thành phần triệt tiêu"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
