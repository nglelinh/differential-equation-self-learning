import math
import numpy as np
from topo_studio import *

class DePendulumLyapunov(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=512))
        t_main = gradient_serif("Lịch Sử Ổn Định Lyapunov", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Con Lắc V(x,y) = ½y² + (1 - cos x) & Pha Mắt Mèo", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Đường đồng mức năng lượng cho thấy ngay ổn định mà KHÔNG cần giải!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Separatrix eye-shape of pendulum + inner closed orbits
        xs = np.linspace(-math.pi*0.98, math.pi*0.98, 90)
        sep_u = VMobject(color=CORAL, stroke_width=4).set_points_smoothly([np.array([x*0.62, 0.35 + 1.1*math.sqrt(max(0, 2*(1+math.cos(x)))*0.5), 0]) for x in xs])
        sep_d = VMobject(color=CORAL, stroke_width=4).set_points_smoothly([np.array([x*0.62, 0.35 - 1.1*math.sqrt(max(0, 2*(1+math.cos(x)))*0.5), 0]) for x in xs])
        inn = Ellipse(width=2.1, height=1.3, color=MINT, stroke_width=4).move_to([0, 0.35, 0])
        self.play(Create(sep_u), Create(sep_d), Create(inn), run_time=3.0)
        n1 = Text("Bên trong đường phân ly: dao động tuần hoàn ổn định; ngoài: quay tròn!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: 1-math.cos(t), lambda t: 0.5],
            ["Dao động góc x(t)", "Thế năng 1 - cos x", "Năng lượng V bảo toàn"],
            [MINT, CYAN, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
