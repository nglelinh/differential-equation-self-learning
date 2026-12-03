import math
import numpy as np
from topo_studio import *

class DeLimitCycles(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=505))
        t_main = gradient_serif("Chu Trình Giới Hạn", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dao Động Tự Duy Trì Van der Pol (Limit Cycle)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Trong xoắn ra, ngoài xoắn vào — cùng hội tụ về 1 vòng kín!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        lc = Circle(radius=1.25, color=GOLD, stroke_width=5.5).move_to([0, 0.35, 0])
        ts = np.linspace(0, 3*math.pi, 140)
        in_pts = [np.array([(1.25 - 0.95*math.exp(-0.3*t))*math.cos(t), 0.35 + (1.25 - 0.95*math.exp(-0.3*t))*math.sin(t), 0]) for t in ts]
        out_pts = [np.array([(1.25 + 0.95*math.exp(-0.3*t))*math.cos(t), 0.35 + (1.25 + 0.95*math.exp(-0.3*t))*math.sin(t), 0]) for t in ts]
        self.play(Create(lc), run_time=1.4)
        self.play(Create(VMobject(color=CYAN, stroke_width=4).set_points_smoothly(in_pts)),
                  Create(VMobject(color=PINK, stroke_width=4).set_points_smoothly(out_pts)), run_time=3.2)
        n1 = Text("Nhịp tim và mạch dao động điện tử đều là Chu trình giới hạn ổn định!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.25 - 0.9*math.exp(-0.4*t), lambda t: 1.25 + 0.9*math.exp(-0.4*t), lambda t: math.cos(2*t)],
            ["Từ trong xoắn ra", "Từ ngoài xoắn vào", "Dao động bền vững"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
