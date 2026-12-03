import math
import numpy as np
from topo_studio import *

class DeHelmholtzMultiplier(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=222))
        t_main = gradient_serif("Bộ Nhân Fourier & Ký Hiệu p(ξ)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Toán Tử Helmholtz (1 - Δ)⁻¹  ⇔  Nhân Với 1/(1 + |ξ|²) Trong Miền Tần Số", size=23, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Nghịch đảo toán tử vi phân chính là bộ lọc làm mượt suy giảm 1/(1+|ξ|²)!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        t_tr = ValueTracker(0.0)
        mode = "symbol_decay"
        xs = np.linspace(-2.0, 2.0, 120)

        def dyn_ch14():
            tv = t_tr.get_value()
            if mode == "symbol_decay":
                k = 0.6 + 0.4*math.sin(tv)
                pts = [np.array([x, -1.0 + 2.4/(1.0 + (2.2*k*x)**2), 0]) for x in xs]
                return VMobject(color=MINT, stroke_width=5).set_points_smoothly(pts)
            elif mode == "symbol_growth":
                pts_pos = [np.array([x, -1.1 + 0.55*abs(x)*1.4, 0]) for x in xs]
                pts_neg = [np.array([x, -1.1 + 2.2/(1.0 + (1.8*x)**2), 0]) for x in xs]
                return VGroup(
                    VMobject(color=CORAL, stroke_width=4.5).set_points_smoothly(pts_pos),
                    VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts_neg),
                )
            elif mode == "manifold_torus":
                ts = np.linspace(0, 2*math.pi, 140, endpoint=False)
                pts3d = np.array([[(1.55+0.55*math.cos(4*t))*math.cos(3*t), (1.55+0.55*math.cos(4*t))*math.sin(3*t), 0.55*math.sin(4*t)] for t in ts])
                return depth_sorted_glow_tube(pts3d, rot_matrix(0.65, 0.4 + tv*0.6), center_y=0.35, scale=0.85, core_color="#e0f2fe", glow_color=LAVENDER, core_w=8.5)
            else:
                pts = [np.array([x, 0.35 + 1.15*math.exp(-x**2*0.6)*math.cos(4*x - 1.5*tv), 0]) for x in xs]
                return VMobject(color=CYAN, stroke_width=5).set_points_smoothly(pts)

        mob = always_redraw(dyn_ch14)
        self.add(mob)
        self.play(t_tr.animate.set_value(2.6), run_time=6.2, rate_func=linear)

        v2 = view_caption("2. Phân tích hành vi ký hiệu p(x, ξ) khi tần số |ξ| → ∞!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.play(t_tr.animate.set_value(5.2), run_time=6.2, rate_func=linear)

        n1 = Text("Tần số cao |ξ| lớn bị dập tắt nhanh, giúp nghiệm trơn hơn nguồn f!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 1.0/(1+(t-3.14)**2), lambda t: abs(t-3.14)*0.3, lambda t: math.cos(3*t)*math.exp(-0.2*(t-3.14)**2)],
            ["Làm mượt S⁻²", "Vi phân S¹", "Gói sóng pha"],
            [MINT, CORAL, CYAN], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)
