import math
import numpy as np
from topo_studio import *

class DeSturmLiouvilleHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=709))
        t_main = gradient_serif("Dạng Tự Liên Hợp (1836)", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đưa Mọi PTVP Bậc 2 Về Dạng Sturm–Liouville Nhờ μ(x)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Sturm & Liouville (1836): Nhân thừa số tích phân μ(x) để lộ cấu trúc đối xứng!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.0 + 4.0*x, 0.35 + 1.25*y, 0.0])
        xs = np.linspace(0, 1, 100)
        for n, col in [(1, CYAN), (2, GOLD), (3, PINK)]:
            pts = [to_p(x, math.sin(n*math.pi*x)*(1 - 0.3*x)) for x in xs]
            self.play(Create(VMobject(color=col, stroke_width=4).set_points_smoothly(pts)), run_time=1.0)
        n1 = Text("Định lý dao động Sturm: hàm riêng thứ n có ĐÚNG n - 1 không điểm!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(0.5*t), lambda t: math.sin(t), lambda t: math.sin(1.5*t)],
            ["n=1 (0 nút trong)", "n=2 (1 nút trong)", "n=3 (2 nút trong)"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
