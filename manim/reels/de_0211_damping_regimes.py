import math
import numpy as np
from topo_studio import *

class DeDampingRegimes(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2021))
        t_main = gradient_serif("Ba Chế Độ Tắt Dần", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("x'' + c·x' + 4x = 0  (Ngưỡng Tới Hạn c_crit = 4)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("So sánh c = 1 (Dưới tắt dần), c = 4 (Tới hạn) và c = 8 (Quá tắt dần)", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def to_p(t, x):
            return np.array([-2.1 + 4.2 * (t / 6.0), 0.35 + 1.5 * x, 0.0])

        ts = np.linspace(0, 6.0, 120)
        zero_l = DashedLine(to_p(0, 0), to_p(6, 0), color=WHITE, stroke_width=1.5, stroke_opacity=0.4)
        self.play(Create(zero_l), run_time=0.6)

        under = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(t, math.exp(-0.5*t)*math.cos(1.93*t)) for t in ts])
        crit = VMobject(color=MINT, stroke_width=5.5).set_points_smoothly([to_p(t, (1 + 2*t)*math.exp(-2*t)) for t in ts])
        over = VMobject(color=CORAL, stroke_width=4.5).set_points_smoothly([to_p(t, 1.08*math.exp(-0.54*t) - 0.08*math.exp(-7.46*t)) for t in ts])

        for c, lb, col in [(under, "c = 1 : Dưới tắt dần (dao động)", CYAN), (crit, "c = 4 : Tới hạn (về 0 NHANH NHẤT!)", MINT), (over, "c = 8 : Quá tắt dần (lê chậm)", CORAL)]:
            t = Text(lb, font=SERIF, font_size=21, color=col).move_to([0, -3.30, 0])
            self.play(Create(c), FadeIn(t), run_time=2.2)
            self.wait(1.0)
            self.play(FadeOut(t), run_time=0.4)

        n_end = Text("Giảm xóc ô tô thiết kế gần c_crit để êm và không nảy!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(n_end), run_time=1.0)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t)*math.cos(2*t), lambda t: (1+2*t)*math.exp(-2*t), lambda t: math.exp(-0.5*t)],
            ["Dưới tắt dần (c=1)", "Tới hạn (c=4)", "Quá tắt dần (c=8)"],
            [CYAN, MINT, CORAL],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
