import math
import numpy as np
from topo_studio import *

class DeWeierstrassHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=6780))
        t_main = gradient_serif("Lỗ Hổng Weierstrass & Nguyên Lý Dirichlet", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tối Thiểu Hóa Năng Lượng D(u) = ½∫|∇u|² Có Luôn Đạt Cực Tiểu?", size=24, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Weierstrass (1870) chỉ ra hàm liên tục thiếu tính đầy đủ; Hilbert vá bằng H¹!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        t_tr = ValueTracker(0.0)
        mode = "bowl_coercive"
        xs = np.linspace(-1.9, 1.9, 110)

        def dyn_ch12():
            tv = t_tr.get_value()
            if mode == "lp_ball":
                p = 1.0 + 3.0*(0.5 - 0.5*math.cos(tv))
                pts = []
                for k in range(101):
                    th = 2*math.pi*k/100
                    c, s = math.cos(th), math.sin(th)
                    d = (abs(c)**p + abs(s)**p)**(1.0/p)
                    pts.append(np.array([1.55*c/d, 0.35 + 1.55*s/d, 0]))
                return Polygon(*pts, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=4.5)
            elif mode == "weak_abs":
                eps = max(0.04, 0.55 - 0.1*tv)
                pts_u = [np.array([x, -0.4 + math.sqrt(x**2 + eps**2)*0.95, 0]) for x in xs]
                pts_d = [np.array([x, -0.4 + 0.85*(x/math.sqrt(x**2 + eps**2)), 0]) for x in xs]
                return VGroup(
                    VMobject(color=CYAN, stroke_width=5).set_points_smoothly(pts_u),
                    VMobject(color=GOLD, stroke_width=4).set_points_smoothly(pts_d),
                )
            elif mode == "step_blowup":
                eps = max(0.06, 0.7 - 0.12*tv)
                pts = [np.array([x, 0.35 + 1.1*math.tanh(x/eps), 0]) for x in xs]
                return VMobject(color=CORAL, stroke_width=5).set_points_smoothly(pts)
            elif mode == "dirac_seq":
                sig = max(0.10, 0.85 - 0.14*tv)
                pts = [np.array([x, -1.1 + min(3.2, 0.75/sig)*math.exp(-0.5*(x/sig)**2), 0]) for x in xs]
                return VMobject(color=GOLD, stroke_width=5).set_points_smoothly(pts)
            elif mode == "bowl_coercive":
                pts = [np.array([x, -1.0 + 0.65*x**2, 0]) for x in xs]
                bx = 1.6*math.cos(tv*1.1)*math.exp(-0.2*tv)
                by = -1.0 + 0.65*bx**2
                return VGroup(VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts), Dot([bx, by, 0], radius=0.14, color=MINT))
            else:
                # smooth_lift / modes_sweep
                pts = [np.array([x, 0.35 + 1.15*math.sin(1.6*x)*math.cos(tv), 0]) for x in xs]
                return VMobject(color=MINT, stroke_width=5).set_points_smoothly(pts)

        mob = always_redraw(dyn_ch12)
        self.add(mob)
        self.play(t_tr.animate.set_value(2.6), run_time=6.2, rate_func=linear)

        v2 = view_caption("2. Ước lượng chuẩn Sobolev & tính ổn định của nghiệm yếu!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.play(t_tr.animate.set_value(5.2), run_time=6.2, rate_func=linear)

        n1 = Text("Sự ra đời của Không gian Hilbert & Sobolev giải cứu nguyên lý biến phân!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.cos(t), lambda t: math.exp(-0.3*t)],
            ["Hàm u ∈ H¹", "Đạo hàm yếu ∇u", "Năng lượng ||u||_{H¹}"],
            [CYAN, GOLD, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)
