import math
import numpy as np
from topo_studio import *

class DeHeatConductionBvp(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=707))
        t_main = gradient_serif("Truyền Nhiệt 1D (Trạng Thái Dừng)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("u_t = α·u_xx  ⇒  Mode Nhiệt Tắt Dần Theo e^(-λₙt)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tần số cao (gồ ghề) nguội CỰC NHANH; chỉ mode cơ bản tồn tại lâu!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*x, -1.0 + 2.3*y, 0.0])
        xs = np.linspace(0, 1, 90)
        t_tr = ValueTracker(0.0)
        def dyn_heat():
            tv = t_tr.get_value()
            pts = [to_p(x, math.exp(-0.4*tv)*math.sin(math.pi*x) + 0.5*math.exp(-3.6*tv)*math.sin(3*math.pi*x)) for x in xs]
            return VMobject(color=CORAL if tv < 0.5 else CYAN, stroke_width=5).set_points_smoothly(pts)
        ht = always_redraw(dyn_heat)
        self.add(ht)
        n1 = Text("Thanh kim loại tự làm phẳng mọi gai nhọn nhiệt độ theo thời gian!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), t_tr.animate.set_value(2.5), run_time=4.8, rate_func=smooth)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.3*t), lambda t: math.exp(-1.5*t), lambda t: math.sin(t/2)],
            ["Mode 1 (nguội chậm)", "Mode 3 (nguội gấp 9x!)", "Phân bố mịn dần"],
            [CYAN, CORAL, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
