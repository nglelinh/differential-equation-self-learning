import math
import numpy as np
from topo_studio import *

class DeAutonomousBifurcation(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1019))
        t_main = gradient_serif("Đường Pha & Rẽ Nhánh", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mô Hình Đánh Bắt: y' = y(4 - y) - h", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tăng mức đánh bắt h: 2 điểm cân bằng tiến lại gần và SỤP ĐỔ!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(y, dy):
            return np.array([-2.0 + 4.0 * (y / 4.2), 0.35 + 0.42 * dy, 0.0])

        axis_y = Line(to_p(-0.2, 0), to_p(4.4, 0), color=WHITE, stroke_width=2, stroke_opacity=0.5)
        self.play(Create(axis_y), run_time=0.8)

        h_tr = ValueTracker(0.0)
        ys = np.linspace(-0.1, 4.1, 100)
        def dyn_parab():
            h = h_tr.get_value()
            col = MINT if h < 3.8 else (GOLD if h <= 4.05 else CORAL)
            pts = [to_p(y, y * (4.0 - y) - h) for y in ys]
            g = VGroup(VMobject(color=col, stroke_width=5).set_points_smoothly(pts))
            disc = 4.0 - h
            if disc >= 0:
                y1 = 2.0 - math.sqrt(disc)
                y2 = 2.0 + math.sqrt(disc)
                g.add(Dot(to_p(y1, 0), radius=0.11, color=CORAL)) # unstable
                g.add(Dot(to_p(y2, 0), radius=0.11, color=MINT))  # stable
            return g

        def dyn_h_lbl():
            h = h_tr.get_value()
            if h < 3.9:
                msg, col = f"h = {h:.2f} < 4 : có 2 điểm cân bằng (ổn định & bất ổn)", MINT
            elif h <= 4.1:
                msg, col = f"h = {h:.2f} ≈ 4 : Ngưỡng tới hạn (Rẽ nhánh Yên-Nút!)", GOLD
            else:
                msg, col = f"h = {h:.2f} > 4 : MẤT cân bằng ⇒ Quần thể tuyệt chủng!", CORAL
            t = Text(msg, font=SERIF, font_size=20, color=col).move_to([0, -3.30, 0])
            if t.width > 8.0: t.scale_to_fit_width(8.0)
            return t

        par = always_redraw(dyn_parab)
        hl = always_redraw(dyn_h_lbl)
        self.add(par, hl)
        self.play(h_tr.animate.set_value(3.0), run_time=3.0, rate_func=smooth)
        self.wait(1.2)
        self.play(h_tr.animate.set_value(4.0), run_time=2.2, rate_func=smooth)
        self.wait(1.2)
        self.play(h_tr.animate.set_value(4.8), run_time=2.2, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 2.0 + math.sqrt(max(0, 4 - t*0.65)), lambda t: 2.0 - math.sqrt(max(0, 4 - t*0.65)), lambda t: t*0.8],
            ["Cân bằng ổn định", "Ngưỡng bất ổn", "Mức đánh bắt h"],
            [MINT, CORAL, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
