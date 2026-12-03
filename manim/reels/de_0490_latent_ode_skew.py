import math
import numpy as np
from topo_studio import *

class DeLatentOdeSkew(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=490))
        t_main = gradient_serif("Latent ODE & Ma Trận Ổn Định", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tham Số Hóa Phản Đối Xứng A = [[-d₁, -ω], [ω, -d₂]]", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Ép đường chéo âm (-d₁, -d₂ < 0): đảm bảo hệ AI LUÔN ổn định!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ts = np.linspace(0, 4*math.pi, 140)
        pts = [np.array([1.85*math.exp(-0.15*t)*math.cos(t), 0.35 + 1.85*math.exp(-0.15*t)*math.sin(t), 0]) for t in ts]
        self.play(Create(VMobject(color=MINT, stroke_width=5).set_points_smoothly(pts)), run_time=3.2)
        n1 = Text("Khối phản đối xứng tạo dao động ω, phần chéo âm giữ năng lượng hội tụ!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.2*t)*math.cos(2*t), lambda t: math.exp(-0.2*t)*math.sin(2*t), lambda t: math.exp(-0.4*t)],
            ["Ẩn h₁(t)", "Ẩn h₂(t)", "Năng lượng ||h||² → 0"],
            [MINT, CYAN, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
