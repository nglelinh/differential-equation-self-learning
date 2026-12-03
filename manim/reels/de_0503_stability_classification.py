import math
import numpy as np
from topo_studio import *

class DeStabilityClassification(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=503))
        t_main = gradient_serif("Phân Loại Tính Ổn Định", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Ổn Định Tiệm Cận vs Ổn Định Lyapunov vs Bất Ổn", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Vòng tròn δ: mọi điểm xuất phát bên trong giữ được vùng ε!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        eps_c = Circle(radius=1.75, color=GOLD, stroke_width=2.5, stroke_opacity=0.6).move_to([0, 0.35, 0])
        del_c = Circle(radius=0.75, color=CYAN, stroke_width=2.5, stroke_opacity=0.6).move_to([0, 0.35, 0])
        self.play(Create(eps_c), Create(del_c), run_time=1.0)

        ts = np.linspace(0, 3*math.pi, 120)
        asym = VMobject(color=MINT, stroke_width=4.5).set_points_smoothly([np.array([1.2*math.exp(-0.25*t)*math.cos(t), 0.35 + 1.2*math.exp(-0.25*t)*math.sin(t), 0]) for t in ts])
        lyap = VMobject(color=CYAN, stroke_width=4).set_points_smoothly([np.array([0.85*math.cos(t), 0.35 + 0.85*math.sin(t), 0]) for t in ts])
        unst = VMobject(color=CORAL, stroke_width=4).set_points_smoothly([np.array([0.35*math.exp(0.18*t)*math.cos(t), 0.35 + 0.35*math.exp(0.18*t)*math.sin(t), 0]) for t in ts])
        self.play(Create(asym), Create(lyap), Create(unst), run_time=3.4)
        n1 = Text("Xanh lá: Hút về gốc (Tiệm cận) | Xanh dương: Quay quanh (Lyapunov) | Đỏ: Văng ra!", font=SERIF, font_size=19, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.4*t), lambda t: 0.85, lambda t: math.exp(0.2*t)],
            ["Tiệm cận (→ 0)", "Lyapunov (≤ ε)", "Bất ổn (> ε)"],
            [MINT, CYAN, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
