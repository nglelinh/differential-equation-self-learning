import math
import numpy as np
from topo_studio import *

class DeCoupledOscillators(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=409))
        t_main = gradient_serif("Dao Động Liên Kết & Phách", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hai Chế Độ Chuẩn: Cùng Pha (ω₁) & Ngược Pha (ω₂)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hai vật nối lò xo trao đổi năng lượng tuần hoàn tạo hiện tượng PHÁCH!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(t, y): return np.array([-2.1 + 4.2*(t/(6*math.pi)), 0.35 + 1.35*y, 0.0])
        ts = np.linspace(0, 6*math.pi, 180)
        x1 = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(t, math.cos(0.15*t)*math.cos(2.5*t)) for t in ts])
        x2 = VMobject(color=PINK, stroke_width=4.5).set_points_smoothly([to_p(t, math.sin(0.15*t)*math.sin(2.5*t)) for t in ts])
        self.play(Create(x1), Create(x2), run_time=3.5)
        n1 = Text("Khi vật 1 dừng lại, toàn bộ năng lượng đã truyền sang vật 2!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.cos(2*t), lambda t: math.cos(2.4*t), lambda t: math.cos(0.2*t)*math.cos(2.2*t)],
            ["Chế độ cùng pha ω₁", "Chế độ ngược pha ω₂", "Sóng phách (Beats)"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
