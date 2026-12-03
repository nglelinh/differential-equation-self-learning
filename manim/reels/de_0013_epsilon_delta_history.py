import math
import numpy as np
from topo_studio import *

class De0013EpsilonDeltaHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=413))
        t_main = gradient_serif("Lịch Sử Nền Tảng: Cauchy, Weierstrass & Hilbert", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Ngôn Ngữ ε–δ Và Hội Tụ Đều Cứu Vãn Phép Lấy Đạo Hàm Dưới Dấu Giới Hạn", size=22, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Thế kỷ 18 dùng vô cùng bé mơ hồ gây nghịch lý chuỗi hàm không liên tục!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        t_tr = ValueTracker(0.0)
        xs = np.linspace(-2.1, 2.1, 120)

        def dyn_scene():
            tv = t_tr.get_value()
            mode = "history_waves"
            if mode == "cauchy_newton":
                # Newton sequence x_{n+1} = 0.5*(x_n + 2/x_n) converging to sqrt(2)
                vals = [2.0, 1.5, 1.4167, 1.414215, 1.4142135]
                idx = min(4, int(tv * 0.9))
                line_r2 = DashedLine([-2.0, 0.35 + (1.4142 - 1.5)*2.0, 0], [2.0, 0.35 + (1.4142 - 1.5)*2.0, 0], color=GOLD, stroke_width=2.5)
                pts = [Dot([-1.5 + i*0.75, 0.35 + (vals[i] - 1.5)*2.0, 0], radius=0.11, color=CYAN if i <= idx else BLUE_E) for i in range(5)]
                conn = VMobject(color=PINK, stroke_width=3).set_points_as_corners([p.get_center() for p in pts[:idx+1]]) if idx >= 1 else VMobject()
                return VGroup(line_r2, conn, *pts)
            elif mode == "uniform_cont":
                p1 = [np.array([x, -1.2 + 0.55*(x+2.1)/2.0, 0]) for x in np.linspace(-1.8, 1.8, 60)]
                p2 = [np.array([x, -0.8 + 0.95 / max(0.38, x + 2.0), 0]) for x in np.linspace(-1.6, 1.8, 80)]
                cx = 1.3 - 2.6 * (0.5 - 0.5 * math.cos(tv * 0.6))
                box = Rectangle(width=max(0.28, 0.7*(cx + 2.0)/3.5), height=1.2, color=GOLD, stroke_width=3).move_to([cx, 0.35, 0])
                return VGroup(VMobject(color=MINT, stroke_width=4.5).set_points_smoothly(p1),
                              VMobject(color=CORAL, stroke_width=4.5).set_points_smoothly(p2), box)
            elif mode == "grad_field":
                c1 = Circle(radius=0.7, color=BLUE_C, stroke_width=2.5).move_to([0, 0.35, 0])
                c2 = Circle(radius=1.3, color=BLUE_B, stroke_width=2.5).move_to([0, 0.35, 0])
                c3 = Circle(radius=1.9, color=TEAL, stroke_width=2.5).move_to([0, 0.35, 0])
                ang = tv * 0.9
                pos = np.array([1.3 * math.cos(ang), 0.35 + 1.3 * math.sin(ang), 0])
                grad = Arrow(pos, pos + 0.85 * np.array([math.cos(ang), math.sin(ang), 0]), buff=0, color=GOLD, stroke_width=5)
                return VGroup(c1, c2, c3, Dot(pos, radius=0.11, color=PINK), grad)
            elif mode == "eigen_stretch":
                ang = tv * 0.7
                s = 1.0 + 0.65 * math.sin(tv * 0.8)
                v1 = Arrow([0, 0.35, 0], [1.4*s, 0.35 + 0.7*s, 0], buff=0, color=CYAN, stroke_width=6)
                v2 = Arrow([0, 0.35, 0], [-0.9/s, 0.35 + 1.2/s, 0], buff=0, color=PINK, stroke_width=6)
                sq = Polygon([-1, -0.65, 0], [1, -0.65, 0], [1, 1.35, 0], [-1, 1.35, 0], color=GOLD, stroke_width=2.5)
                return VGroup(sq, v1, v2)
            elif mode == "euler_spiral":
                circ = Circle(radius=1.55, color=BLUE_C, stroke_width=3).move_to([0, 0.35, 0])
                ang = tv * 1.15
                pt = np.array([1.55 * math.cos(ang), 0.35 + 1.55 * math.sin(ang), 0])
                rad = Line([0, 0.35, 0], pt, color=GOLD, stroke_width=4.5)
                arc = Arc(radius=0.5, start_angle=0, angle=ang % (2*PI), arc_center=[0, 0.35, 0], color=PINK, stroke_width=4)
                return VGroup(circ, rad, arc, Dot(pt, radius=0.12, color=CYAN))
            elif mode == "metric_funcs":
                p1 = [np.array([x, -0.6 + 1.9 * ((x + 2.1) / 4.2), 0]) for x in xs]
                p2 = [np.array([x, -0.6 + 1.9 * ((x + 2.1) / 4.2)**2, 0]) for x in xs]
                cx = -1.8 + 3.6 * (0.5 - 0.5 * math.cos(tv * 0.65))
                t0 = (cx + 2.1) / 4.2
                gap = Line([cx, -0.6 + 1.9*t0, 0], [cx, -0.6 + 1.9*t0**2, 0], color=GOLD, stroke_width=6)
                return VGroup(VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(p1),
                              VMobject(color=PINK, stroke_width=4.5).set_points_smoothly(p2), gap)
            elif mode == "norm_balls":
                p = 1.0 + 3.5 * (0.5 - 0.5 * math.cos(tv * 0.6))
                ts = np.linspace(0, 2*PI, 160)
                r = 1.65
                pts = [np.array([r * np.sign(math.cos(t)) * (abs(math.cos(t))**(2.0/p)),
                                 0.35 + r * np.sign(math.sin(t)) * (abs(math.sin(t))**(2.0/p)), 0]) for t in ts]
                ball = VMobject(color=CYAN, stroke_width=5, fill_color=CYAN, fill_opacity=0.18).set_points_smoothly(pts)
                return ball
            elif mode == "gram_schmidt":
                p0 = [np.array([x, 0.35 + 0.5, 0]) for x in xs]
                p1 = [np.array([x, 0.35 + 0.55*x, 0]) for x in xs]
                p2 = [np.array([x, 0.35 + 0.5*(1.5*(x/2.1)**2 - 0.5)*1.4, 0]) for x in xs]
                phase = min(1.0, tv / 3.0)
                return VGroup(
                    VMobject(color=CYAN, stroke_width=4).set_points_smoothly(p0),
                    VMobject(color=GOLD, stroke_width=4).set_points_smoothly(p1),
                    VMobject(color=MINT, stroke_width=5).set_points_smoothly(p2).set_opacity(phase),
                )
            elif mode == "leibniz_area":
                t_val = -1.2 + 2.6 * (0.5 - 0.5 * math.cos(tv * 0.55))
                cur_xs = np.linspace(-1.9, t_val, 50)
                pts = [np.array([x, -0.8 + 1.6 * math.exp(-0.3*x**2), 0]) for x in cur_xs]
                edge = Line([t_val, -0.8, 0], [t_val, -0.8 + 1.6 * math.exp(-0.3*t_val**2), 0], color=GOLD, stroke_width=6)
                full = [np.array([x, -0.8 + 1.6 * math.exp(-0.3*x**2), 0]) for x in xs]
                return VGroup(VMobject(color=TEAL, stroke_width=3).set_points_smoothly(full),
                              VMobject(color=PINK, stroke_width=5).set_points_smoothly(pts), edge)
            elif mode == "gauss_flux":
                r = 0.7 + 0.9 * (0.5 - 0.5 * math.cos(tv * 0.65))
                circ = Circle(radius=r, color=CYAN, stroke_width=4.5, fill_color=CYAN, fill_opacity=0.14).move_to([0, 0.35, 0])
                arrows = VGroup(*[
                    Arrow([r*math.cos(a), 0.35 + r*math.sin(a), 0],
                          [(r+0.65)*math.cos(a), 0.35 + (r+0.65)*math.sin(a), 0],
                          buff=0, color=GOLD, stroke_width=4)
                    for a in np.linspace(0, 2*PI, 8, endpoint=False)
                ])
                return VGroup(circ, arrows)
            elif mode == "gamma_bessel":
                g_xs = np.linspace(0.35, 3.6, 80)
                g_pts = [np.array([-1.9 + x, -0.9 + 0.38 * math.gamma(x), 0]) for x in g_xs if math.gamma(x) < 6.0]
                b_pts = [np.array([x, 0.35 + 1.2 * math.cos(2.6*x - tv*0.9) / math.sqrt(1.0 + 0.9*abs(x)), 0]) for x in xs]
                return VGroup(VMobject(color=PINK, stroke_width=4.5).set_points_smoothly(g_pts),
                              VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(b_pts))
            elif mode == "balls_compare":
                r = 1.6
                l1 = Polygon([0, 0.35+r, 0], [r, 0.35, 0], [0, 0.35-r, 0], [-r, 0.35, 0], color=MINT, stroke_width=4)
                l2 = Circle(radius=r, color=CYAN, stroke_width=4.5).move_to([0, 0.35, 0])
                linf = Square(side_length=2*r, color=PINK, stroke_width=4).move_to([0, 0.35, 0])
                pt = Dot([0.6*r, 0.35 + 0.8*r, 0], radius=0.13, color=GOLD)
                return VGroup(linf, l2, l1, pt)
            elif mode == "history_waves":
                ts = np.linspace(0, 2*math.pi, 140, endpoint=False)
                pts3d = np.array([[(1.5 + 0.5*math.cos(3*t))*math.cos(2*t), (1.5 + 0.5*math.cos(3*t))*math.sin(2*t), 0.55*math.sin(3*t)] for t in ts])
                return depth_sorted_glow_tube(pts3d, rot_matrix(0.65, 0.4 + tv*0.6), center_y=0.35, scale=0.85, core_color="#e0f2fe", glow_color=GOLD, core_w=8.5)
            else:  # pinn_fit
                exact = [np.array([x, -1.0 + 0.35 * math.exp(0.65*(x + 1.5)), 0]) for x in np.linspace(-1.8, 1.8, 70)]
                w = min(1.0, tv / 4.2)
                nn = [np.array([x, -1.0 + 0.35 * (w*math.exp(0.65*(x + 1.5)) + (1-w)*(1.0 + 0.65*(x+1.5))), 0]) for x in np.linspace(-1.8, 1.8, 70)]
                return VGroup(VMobject(color=GOLD, stroke_width=4).set_points_smoothly(exact),
                              VMobject(color=CYAN, stroke_width=5).set_points_smoothly(nn))

        mob = always_redraw(dyn_scene)
        self.add(mob)
        self.play(t_tr.animate.set_value(2.6), run_time=6.2, rate_func=linear)

        v2 = view_caption("2. Cauchy & Weierstrass chuẩn hóa ε–δ, dọn đường cho không gian Hilbert!", color=GOLD, size=20, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.play(t_tr.animate.set_value(5.2), run_time=6.2, rate_func=linear)

        n1 = Text("Sự chặt chẽ của giải tích thế kỷ 19 là bệ phóng cho lý thuyết PDE hiện đại!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0:
            n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.4*(t-3.14)**2), lambda t: math.sin(2*t)*math.exp(-0.15*(t-3.14)**2), lambda t: math.cos(3*t)*0.7],
            ['1821: Cauchy', '1872: Weierstrass ε–δ', '1900: Hilbert'],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)
