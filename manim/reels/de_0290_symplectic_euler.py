import math
import numpy as np
from topo_studio import *

class DeSymplecticEuler(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=2090))
        t_main = gradient_serif("Symplectic Euler & Bảo Toàn", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tại Sao Euler Cổ Điển Làm Năng Lượng Trôi Dạt?", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Mặt phẳng pha (q, p) của dao động điều hòa q'' + q = 0", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.3)

        # Standard Euler spirals outward!
        dt = 0.22
        q, p = 1.0, 0.0
        pts_std = [np.array([q, 0.35 + p, 0.0])]
        for _ in range(36):
            qn = q + dt * p
            pn = p - dt * q
            q, p = qn, pn
            if abs(q) < 2.3 and abs(p) < 2.3:
                pts_std.append(np.array([q, 0.35 + p, 0.0]))
        std_curve = VMobject(color=CORAL, stroke_width=4).set_points_smoothly(pts_std)
        n1 = Text("1. Euler cổ điển: xoắn ốc văng ra ngoài (năng lượng E tăng giả tạo!)", font=SERIF, font_size=20, color=CORAL).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(std_curve), FadeIn(n1), run_time=3.2)
        self.wait(1.8)

        # Symplectic Euler stays bounded on closed orbit!
        v2 = view_caption("2. Symplectic Euler (cập nhật p trước q): giữ quỹ đạo ĐÓNG KÍN!", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(n1), run_time=0.7)
        qs, ps = 1.0, 0.0
        pts_sym = [np.array([qs, 0.35 + ps, 0.0])]
        for _ in range(36):
            ps = ps - dt * qs
            qs = qs + dt * ps
            pts_sym.append(np.array([qs, 0.35 + ps, 0.0]))
        sym_curve = VMobject(color=MINT, stroke_width=5).set_points_smoothly(pts_sym)
        n2 = Text("Bảo toàn cấu trúc Symplectic ⇒ Lý tưởng cho Hamiltonian Neural ODE!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)
        self.play(Create(sym_curve), FadeIn(n2), run_time=3.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(0.25*t), lambda t: 1.0 + 0.06*math.sin(2*t), lambda t: math.cos(t)],
            ["E(t) Euler (trôi tăng)", "E(t) Symplectic (ổn định)", "Quỹ đạo pha (q, p)"],
            [CORAL, MINT, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.3)
        self.wait(2.2)
