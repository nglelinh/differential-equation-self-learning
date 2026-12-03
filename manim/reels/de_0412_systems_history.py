import math
import numpy as np
from topo_studio import *

class DeSystemsHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=412))
        t_main = gradient_serif("Lịch Sử Hệ PTVP (Cauchy–Poincaré)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("y'' + 3y' + 2y = 0  ⇒  Hệ Ma Trận Trong Mặt Phẳng Pha", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Bước ngoặt thế kỷ 19: Chuyển phương trình bậc 2 thành dòng chảy vectơ 2D!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ts = np.linspace(0, 3.0, 80)
        for y0, v0, col in [(1.5, 0.0, CYAN), (-1.5, 0.5, PINK), (0.5, 1.5, MINT)]:
            pts = [np.array([(2*y0+v0)*math.exp(-t) - (y0+v0)*math.exp(-2*t), 0.35 + (-(2*y0+v0)*math.exp(-t) + 2*(y0+v0)*math.exp(-2*t))*0.6, 0]) for t in ts]
            self.play(Create(VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts)), run_time=1.2)
        n1 = Text("Poincaré đặt nền móng Lý thuyết Định tính Hệ Động lực!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t), lambda t: math.exp(-t), lambda t: math.sin(t)],
            ["Mode chậm λ₁=-1", "Mode nhanh λ₂=-2", "Quỹ đạo pha (y, y')"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
