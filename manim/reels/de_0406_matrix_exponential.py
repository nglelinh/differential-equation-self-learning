import math
import numpy as np
from topo_studio import *

class DeMatrixExponential(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=406))
        t_main = gradient_serif("Ma Trận Mũ e^(At)", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Toán Tử Tiến Hóa Đẩy Trạng Thái x(t) = e^(At)·x₀", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Khối Jordan [[2, 3], [0, 2]]: e^(At) = e²ᵗ [[1, 3t], [0, 1]] (trượt ngang!)", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        t_tr = ValueTracker(0.0)
        def dyn_shear():
            tv = t_tr.get_value()
            sh = 1.1 * tv
            pts = [np.array([-1.0, -0.5, 0]), np.array([1.0, -0.5, 0]), np.array([1.0 + sh, 1.2, 0]), np.array([-1.0 + sh, 1.2, 0])]
            return Polygon(*pts, color=MINT, fill_color=MINT, fill_opacity=0.25, stroke_width=4)

        box = always_redraw(dyn_shear)
        self.add(box)
        n1 = Text("e^(At) = I + At + (At)²/2! + ... biến hình học không gian theo thời gian t!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), t_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(0.3*t), lambda t: t*0.4*math.exp(0.3*t), lambda t: 1.0],
            ["Thành phần e²ᵗ", "Khối trượt 3t·e²ᵗ", "x(t) = e^(At)x₀"],
            [CYAN, MINT, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
