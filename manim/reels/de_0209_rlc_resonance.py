import math
import numpy as np
from topo_studio import *

class DeRlcResonance(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2019))
        t_main = gradient_serif("Mạch Điện RLC Nối Tiếp", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("L·q'' + R·q' + q/C = E₀ sin(ωt)  — Bắt Sóng Cộng Hưởng", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tương đồng cơ–điện: L ↔ m, R ↔ c, 1/C ↔ k!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        def curr(w):
            # L=0.5, C=0.5 -> w0 = 2.0, R=0.5
            Z = math.sqrt(0.25 + (0.5*w - 2.0/w)**2)
            return 1.0 / Z

        def to_p(w, I):
            return np.array([-2.0 + 4.0 * ((w - 0.5) / 3.5), -1.35 + 1.55 * I, 0.0])

        ws = np.linspace(0.6, 3.8, 120)
        i_curve = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(w, curr(w)) for w in ws])
        peak_line = DashedLine(to_p(2.0, 0), to_p(2.0, 2.05), color=GOLD, stroke_width=2.5)
        p_lbl = Text("ω₀ = 1/√(LC) = 2", font=SERIF, font_size=20, color=GOLD).next_to(peak_line, UP, buff=0.06)
        self.play(Create(i_curve), Create(peak_line), FadeIn(p_lbl), run_time=2.8)
        self.wait(1.5)

        n1 = Text("Tại ω = ω₀: Cảm kháng ωL triệt tiêu Dung kháng 1/(ωC) ⇒ I_max!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.sin(2*t), lambda t: 2.0*math.sin(2*t), lambda t: 0.5],
            ["Nguồn E₀ sin(ωt)", "Dòng cộng hưởng I(t)", "Tổng trở Z_min = R"],
            [CYAN, MINT, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
