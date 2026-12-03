import math
import numpy as np
from topo_studio import *

class DeFourierSquareHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=810))
        t_main = gradient_serif("Tranh Luận Sóng Vuông (1807)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Joseph Fourier: Sóng Vuông Góc Cạnh = Tổng Các Sóng Sin Mượt!", size=25, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("4/π [sin(x) + ⅓ sin(3x) + ⅕ sin(5x)] dựng nên sóng vuông gián đoạn!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.1 + 4.2*(x/(2*math.pi)), 0.35 + 1.2*y, 0.0])
        xs = np.linspace(0, 2*math.pi, 140)
        s3 = VMobject(color=GOLD, stroke_width=5).set_points_smoothly([to_p(x, (4/math.pi)*(math.sin(x)+math.sin(3*x)/3+math.sin(5*x)/5)) for x in xs])
        self.play(Create(s3), run_time=2.8)
        n1 = Text("Khám phá chấn động năm 1807 mở ra toàn bộ Giải tích Điều hòa hiện đại!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.sin(3*t)/3, lambda t: (4/3.14)*(math.sin(t)+math.sin(3*t)/3+math.sin(5*t)/5)],
            ["sin(x)", "⅓ sin(3x)", "3 số hạng sóng vuông"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
