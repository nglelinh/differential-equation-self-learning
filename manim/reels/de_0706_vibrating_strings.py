import math
import numpy as np
from topo_studio import *

class DeVibratingStrings(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=706))
        t_main = gradient_serif("Dao Động Sợi Dây Đàn", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tách Biến Sóng Đứng u(x, t) = ∑ sin(nπx/L) cos(ωₙt)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Sóng đứng mode n = 1 (âm cơ bản) + mode n = 2 (quãng tám)!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*x, 0.35 + 1.35*y, 0.0])
        xs = np.linspace(0, 1, 90)
        t_tr = ValueTracker(0.0)
        def dyn_str():
            tv = t_tr.get_value()
            m1 = [to_p(x, 0.75*math.sin(math.pi*x)*math.cos(tv)) for x in xs]
            m2 = [to_p(x, 0.45*math.sin(2*math.pi*x)*math.cos(2*tv)) for x in xs]
            return VGroup(
                VMobject(color=CYAN, stroke_width=5).set_points_smoothly(m1),
                VMobject(color=PINK, stroke_width=4).set_points_smoothly(m2),
            )
        st = always_redraw(dyn_str)
        self.add(st)
        n1 = Text("Mọi tiếng đàn là tổng hòa của vô hạn sóng đứng trực giao!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), t_tr.animate.set_value(2*math.pi), run_time=4.8, rate_func=linear)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.cos(2*t), lambda t: 0.7*math.cos(t)+0.4*math.cos(2*t)],
            ["Họa âm bậc 1 (ω₁)", "Họa âm bậc 2 (2ω₁)", "Âm sắc tổng hợp"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
