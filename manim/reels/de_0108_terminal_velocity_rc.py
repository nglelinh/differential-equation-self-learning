import math
import numpy as np
from topo_studio import *

class DeTerminalVelocityRc(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1018))
        t_main = gradient_serif("Vận Tốc Giới Hạn & Mạch RC", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("mv' = mg - kv  ⇔  R·q' + q/C = E₀", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Vật rơi có cản: khi lực cản kv bằng trọng lực mg, gia tốc = 0!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(t, v):
            return np.array([-2.1 + 4.2 * (t / 6.0), -1.35 + 3.2 * v, 0.0])

        vT_line = DashedLine(to_p(0, 1.0), to_p(6, 1.0), color=GOLD, stroke_width=3)
        v90_line = DashedLine(to_p(0, 0.9), to_p(6, 0.9), color=PINK, stroke_width=2)
        lT = Text("v_giới_hạn = mg/k", font=SERIF, font_size=19, color=GOLD).next_to(vT_line, UP, buff=0.06)
        self.play(Create(vT_line), Create(v90_line), FadeIn(lT), run_time=1.2)

        t_tr = ValueTracker(0.05)
        ts = np.linspace(0, 6.0, 100)
        def dyn_v():
            tv = t_tr.get_value()
            sub = [t for t in ts if t <= tv]
            if len(sub) < 2: sub = [0.0, tv]
            pts = [to_p(t, 1.0 - math.exp(-0.8 * t)) for t in sub]
            return VMobject(color=CYAN, stroke_width=5.5).set_points_smoothly(pts)

        def dyn_lbl():
            tv = t_tr.get_value()
            vv = 1.0 - math.exp(-0.8 * tv)
            return Text(f"t = {tv:.2f}s : v(t) = {vv*100:.1f}% v_T", font=SERIF, font_size=22, color=CYAN).move_to([0, -3.30, 0])

        vc = always_redraw(dyn_v)
        vl = always_redraw(dyn_lbl)
        self.add(vc, vl)
        self.play(t_tr.animate.set_value(5.8), run_time=5.5, rate_func=smooth)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 1.0 - math.exp(-0.8*t), lambda t: math.exp(-0.8*t), lambda t: 1.0],
            ["v(t) & Điện tích q(t)", "Gia tốc a(t) & Dòng I(t)", "Tiệm cận v_T = mg/k"],
            [CYAN, CORAL, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
