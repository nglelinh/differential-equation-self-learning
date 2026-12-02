import math
import numpy as np
from topo_studio import *

class DeSubstitutionHomogeneous(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1015))
        t_main = gradient_serif("Phương Pháp Phép Thế", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("PT Đẳng Cấp dy/dx = (x + y)/x  bằng  y = vx", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Đặc trưng đẳng cấp: độ dốc KHÔNG ĐỔI dọc theo mọi tia y = vx", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        O = np.array([-1.75, -0.85, 0])
        rays = VGroup()
        for ang, col in [(0.18, CYAN), (0.55, GOLD), (0.95, PINK)]:
            p_end = O + np.array([3.6 * math.cos(ang), 3.6 * math.sin(ang), 0])
            rays.add(DashedLine(O, p_end, color=col, stroke_width=2.5))
            for r in [1.0, 2.0, 3.0]:
                pt = O + np.array([r * math.cos(ang), r * math.sin(ang), 0])
                sl = 1.0 + math.tan(ang)
                dv = np.array([1.0, sl, 0.0]); dv = dv / np.linalg.norm(dv) * 0.18
                rays.add(Line(pt - dv, pt + dv, color=col, stroke_width=4))
        self.play(Create(rays), run_time=2.8)
        self.wait(1.8)

        v2 = view_caption("2. Đặt y = v·x ⇒ x·v' + v = 1 + v ⇒ x·v' = 1 (tách biến cực gọn!)", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        xs = np.linspace(0.18, 2.0, 90)
        sol_pts = [np.array([-1.75 + 1.9 * x, -0.85 + 1.2 * (x * math.log(x) + 0.6 * x), 0.0]) for x in xs]
        sol = VMobject(color=MINT, stroke_width=5.5).set_points_smoothly(sol_pts)
        n1 = Text("Nghiệm: y(x) = x·ln|x| + C·x  (tách biến hoàn toàn sau phép thế!)", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(sol), FadeIn(n1), run_time=2.8)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.log(0.4 + t), lambda t: (0.4 + t) * math.log(0.4 + t), lambda t: math.sin(t)],
            ["Biến phụ v = ln|x| + C", "Nghiệm y = x·v(x)", "Độ dốc 1 + v"],
            [GOLD, MINT, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
