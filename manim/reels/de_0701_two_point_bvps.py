import math
import numpy as np
from topo_studio import *

class DeTwoPointBvps(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=701))
        t_main = gradient_serif("Bài Toán Giá Trị Biên (BVP)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("IVP (1 Điểm Đầu) vs BVP (2 Đầu Mút y(0)=0, y(L)=0)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("BVP có thể có: 1 nghiệm duy nhất, VÔ SỐ nghiệm, hoặc VÔ NGHIỆM!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*(x/math.pi), 0.35 + 1.35*y, 0.0])
        xs = np.linspace(0, math.pi, 90)
        for amp, col in [(0.5, CYAN), (1.0, GOLD), (1.5, PINK)]:
            self.play(Create(VMobject(color=col, stroke_width=4.5).set_points_smoothly([to_p(x, amp*math.sin(x)) for x in xs])), run_time=1.0)
        pL, pR = Dot(to_p(0, 0), radius=0.13, color=MINT), Dot(to_p(math.pi, 0), radius=0.13, color=MINT)
        self.play(FadeIn(pL), FadeIn(pR), run_time=0.8)
        n1 = Text("Với y'' + y = 0, y(0)=0, y(π)=0: mọi y = C·sin(x) đều thỏa mãn (VÔ SỐ)!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 0.5*math.sin(t/2), lambda t: math.sin(t/2), lambda t: 1.5*math.sin(t/2)],
            ["C = 0.5", "C = 1.0", "C = 1.5 (cùng biên 0)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
