import math
import numpy as np
from topo_studio import *

class DeIntroSlopeField(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1011))
        t_main = gradient_serif("Trường Hướng & Nghiệm PTVP", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Định Luật Làm Nguội Newton: T'(t) = -0.2(T - 25)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Trường hướng: mỗi điểm (t, T) mang một mũi tên độ dốc T'(t)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        # Map t in [0, 12] -> x in [-2.1, 2.1], T in [0, 100] -> y in [-1.6, 2.3]
        def to_p(t, T):
            return np.array([-2.1 + 4.2 * (t / 12.0), -1.6 + 3.9 * (T / 100.0), 0.0])

        eq_line = DashedLine(to_p(0, 25), to_p(12, 25), color=GOLD, stroke_width=2.5)
        eq_lbl = Text("T_môi_trường = 25°C", font=SERIF, font_size=19, color=GOLD).next_to(eq_line, DOWN, buff=0.08)
        self.play(Create(eq_line), FadeIn(eq_lbl), run_time=1.0)

        segs = VGroup()
        for t in np.linspace(0.6, 11.4, 9):
            for T in np.linspace(10, 92, 7):
                slope_phys = -0.2 * (T - 25.0)
                # Convert physical slope dT/dt to screen dy/dx
                dx_scr = 4.2 / 12.0
                dy_scr = (3.9 / 100.0) * slope_phys
                v = np.array([dx_scr, dy_scr, 0.0])
                v = v / np.linalg.norm(v) * 0.16
                c = to_p(t, T)
                col = CORAL if T > 30 else (CYAN if T < 20 else GOLD)
                segs.add(Line(c - v, c + v, color=col, stroke_width=2.5, stroke_opacity=0.75))
        self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.02), run_time=3.2)
        self.wait(1.2)

        # Act 2: 3 different initial conditions flowing along the slope field
        v2 = view_caption("2. Thả 3 điều kiện đầu khác nhau: mọi đường đều tiến về 25°C!", color=MINT, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        v_cap = v2

        ts = np.linspace(0, 12, 100)
        curves = []
        for T0, col, lb in [(90, CORAL, "T(0)=90°"), (55, PINK, "T(0)=55°"), (5, CYAN, "T(0)=5°")]:
            pts = [to_p(t, 25 + (T0 - 25) * math.exp(-0.2 * t)) for t in ts]
            c = VMobject(color=col, stroke_width=5).set_points_smoothly(pts)
            d = Dot(pts[0], radius=0.11, color=col)
            curves.append((c, d, lb))

        for c, d, _ in curves:
            self.play(FadeIn(d), Create(c), run_time=2.2, rate_func=smooth)
        self.wait(1.5)

        # Act 3: Pin down unique solution + formula
        v3 = view_caption("3. Một điều kiện đầu T(0) = T₀ ghim DUY NHẤT một đường cong!", color=GOLD, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), run_time=0.7)
        n1 = Text("T(t) = 25 + (T₀ - 25)e⁻⁰·²ᵗ  — Quy luật tiến hóa + Trạng thái đầu", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 25 + 65*math.exp(-0.2*t*2), lambda t: 25 - 20*math.exp(-0.2*t*2), lambda t: math.exp(-0.4*t)],
            ["Làm nguội T₀=90°", "Làm ấm T₀=5°", "Tốc độ |T'(t)| → 0"],
            [CORAL, CYAN, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
