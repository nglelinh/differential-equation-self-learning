import math
import numpy as np
from topo_studio import *

class De1512HormanderHistory(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=313))
        t_main = gradient_serif("Lịch Sử Phân Tích Vi Địa Phương", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Từ Mikio Sato (1969), Lars Hörmander (1971) Đến Duistermaat (1975)", size=22, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Sato (1969) khởi xướng siêu hàm; Hörmander (1971) đặt nền móng WF(u)!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        t_tr = ValueTracker(0.0)
        xs = np.linspace(-2.1, 2.1, 120)

        def dyn_scene():
            tv = t_tr.get_value()
            mode = "history_helix"
            if mode == "fourier_decay":
                p1 = [np.array([x, 0.95 + 0.95 * math.exp(-1.2 * (x + 0.1 * math.sin(tv))**2), 0]) for x in xs]
                p2 = [np.array([x, -1.25 + 1.15 / (1.0 + 1.6 * x**2), 0]) for x in xs]
                cx = -1.6 + 3.2 * (0.5 - 0.5 * math.cos(tv * 0.6))
                win = DashedVMobject(Rectangle(width=1.1, height=2.4, color=GOLD, stroke_width=2.5).move_to([cx, 0.35, 0]), num_dashes=14)
                return VGroup(VMobject(color=MINT, stroke_width=5).set_points_smoothly(p1),
                              VMobject(color=PINK, stroke_width=4.5).set_points_smoothly(p2), win)
            elif mode == "wave_front_edge":
                y0 = -1.7 + 3.4 * (0.5 - 0.5 * math.cos(tv * 0.65))
                edge = Line([0, -1.9, 0], [0, 2.6, 0], color=PINK, stroke_width=7)
                core = Line([0, -1.9, 0], [0, 2.6, 0], color=WHITE, stroke_width=2.5)
                dot = Dot([0, 0.35 + y0, 0], radius=0.11, color=GOLD)
                ar = Arrow([0, 0.35 + y0, 0], [1.6, 0.35 + y0, 0], buff=0.05, color=GOLD, stroke_width=5)
                al = Arrow([0, 0.35 + y0, 0], [-1.6, 0.35 + y0, 0], buff=0.05, color=GOLD, stroke_width=5)
                return VGroup(edge, core, dot, ar, al)
            elif mode == "bichar_cone":
                s = min(tv / 4.8, 1.0)
                r1 = Line([0, -1.5, 0], [2.0, 2.2, 0], color=CYAN, stroke_width=4.5)
                r2 = Line([0, -1.5, 0], [-2.0, 2.2, 0], color=PINK, stroke_width=4.5)
                y_cur = -1.5 + 3.7 * s
                x_cur = 2.0 * s
                d1 = Dot([x_cur, y_cur, 0], radius=0.13, color=GOLD)
                d2 = Dot([-x_cur, y_cur, 0], radius=0.13, color=GOLD)
                wv = VMobject(color=TEAL, stroke_width=3.5).set_points_smoothly([
                    np.array([x, y_cur + 0.35 * (math.exp(-16*(x-x_cur)**2) + math.exp(-16*(x+x_cur)**2)), 0]) for x in xs
                ])
                return VGroup(r1, r2, wv, d1, d2)
            elif mode == "stationary_phase":
                th = 1.5 + 2.0 * tv
                pts = [np.array([x, 0.35 + 1.3 * math.exp(-0.25*x**2) * math.cos(th * x**2), 0]) for x in xs]
                ring = Circle(radius=0.35 + 0.08*math.sin(3*tv), color=GOLD, stroke_width=3.5).move_to([0, 1.65, 0])
                return VGroup(VMobject(color=CYAN, stroke_width=4).set_points_smoothly(pts), ring)
            elif mode == "wkb_packet":
                h = max(0.12, 0.65 - 0.10 * tv)
                pts = [np.array([x, 0.35 + 1.45 * math.exp(-0.55*x**2) * math.cos(2.6 * x / h), 0]) for x in xs]
                env = [np.array([x, 0.35 + 1.45 * math.exp(-0.55*x**2), 0]) for x in xs]
                return VGroup(VMobject(color=GOLD, stroke_width=3).set_points_smoothly(env),
                              VMobject(color=CYAN, stroke_width=4).set_points_smoothly(pts))
            elif mode == "weyl_lattice":
                r = 0.6 + 0.62 * tv
                arc = Arc(radius=min(r, 3.6), start_angle=0, angle=PI/2, arc_center=[-1.9, -1.4, 0], color=GOLD, stroke_width=5)
                dots = VGroup(*[
                    Dot([-1.9 + 0.65*m, -1.4 + 0.65*n, 0], radius=0.07,
                        color=CYAN if (0.65*m)**2 + (0.65*n)**2 <= r**2 else BLUE_E)
                    for m in range(1, 6) for n in range(1, 6)
                ])
                return VGroup(dots, arc)
            elif mode == "ill_posed_blowup":
                k = 1.0 + 1.7 * tv
                amp = 0.05 * math.exp(0.32 * k)
                p_sm = [np.array([x, 0.35 + 1.2 * math.exp(-x**2), 0]) for x in xs]
                p_ns = [np.array([x, 0.35 + 1.2 * math.exp(-x**2) + min(amp, 1.1) * math.sin(k * x), 0]) for x in xs]
                return VGroup(VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(p_sm),
                              VMobject(color=PINK, stroke_width=3.5).set_points_smoothly(p_ns))
            elif mode == "heisenberg_swap":
                sg = 0.45 + 0.85 * (0.5 + 0.5 * math.cos(tv * 0.85))
                p_x = [np.array([x, 1.1 + (1.1/sg) * math.exp(-x**2 / (2*sg**2)), 0]) for x in xs]
                p_p = [np.array([x, -1.2 + 1.1 * sg * math.exp(-x**2 * sg**2 / 1.2), 0]) for x in xs]
                return VGroup(VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(p_x),
                              VMobject(color=PINK, stroke_width=4.5).set_points_smoothly(p_p))
            elif mode == "super_res":
                d = max(0.35, 1.6 - 0.24 * tv)
                p_bl = [np.array([x, -0.5 + 1.4*(math.exp(-1.6*(x-d/2)**2) + math.exp(-1.6*(x+d/2)**2)), 0]) for x in xs]
                l1 = Line([-d/2, -0.5, 0], [-d/2, 1.9, 0], color=CYAN, stroke_width=5)
                l2 = Line([d/2, -0.5, 0], [d/2, 1.9, 0], color=CYAN, stroke_width=5)
                return VGroup(VMobject(color=PINK, stroke_width=4.5).set_points_smoothly(p_bl), l1, l2)
            elif mode == "elliptic_cone":
                c1 = Line([-2.0, -1.65, 0], [2.0, 2.35, 0], color=GOLD, stroke_width=5)
                c2 = Line([-2.0, 2.35, 0], [2.0, -1.65, 0], color=GOLD, stroke_width=5)
                fade = max(0.08, 1.0 - tv / 4.2)
                outs = VGroup(*[Dot([px, 0.35 + py, 0], radius=0.12*fade + 0.04, color=PINK).set_opacity(fade)
                                for px, py in [(0.1, 1.3), (-1.2, 0.2), (1.3, -0.3), (-0.2, -1.4)]])
                ins = VGroup(*[Dot([s, 0.35 + s, 0], radius=0.12, color=CYAN) for s in [-1.3, -0.65, 0.65, 1.3]])
                return VGroup(c1, c2, outs, ins)
            elif mode == "dirac_spinor":
                ring = Circle(radius=1.7, color=BLUE_C, stroke_width=3.5).move_to([0, 0.35, 0])
                ang = tv * 1.2
                pos = np.array([1.7 * math.cos(ang), 0.35 + 1.7 * math.sin(ang), 0])
                sp = pos + 0.9 * np.array([math.cos(0.5*ang), math.sin(0.5*ang), 0])
                return VGroup(ring, Dot(pos, radius=0.12, color=PINK), Arrow(pos, sp, buff=0, color=GOLD, stroke_width=5))
            elif mode == "fbi_wavepacket":
                x0 = 1.3 * math.sin(tv * 0.75)
                xi0 = 1.1 * math.cos(tv * 0.65)
                pts = [np.array([x, 1.35 + 0.9 * math.exp(-2.2*(x-x0)**2) * math.cos(4.5*(1+abs(xi0))*(x-x0)), 0]) for x in xs]
                blob = VGroup(Circle(radius=0.45, color=PINK, fill_color=PINK, fill_opacity=0.25, stroke_width=3),
                              Dot(radius=0.1, color=GOLD)).move_to([x0, -0.8 + xi0*0.65, 0])
                return VGroup(VMobject(color=CYAN, stroke_width=4).set_points_smoothly(pts), blob)
            elif mode == "history_helix":
                ts = np.linspace(0, 2*math.pi, 140, endpoint=False)
                pts3d = np.array([[(1.5 + 0.5*math.cos(3*t))*math.cos(2*t), (1.5 + 0.5*math.cos(3*t))*math.sin(2*t), 0.55*math.sin(3*t)] for t in ts])
                return depth_sorted_glow_tube(pts3d, rot_matrix(0.65, 0.4 + tv*0.6), center_y=0.35, scale=0.85, core_color="#e0f2fe", glow_color=CYAN, core_w=8.5)
            else:  # ct_wedge_prior
                circ = Circle(radius=1.85, color=BLUE_C, stroke_width=3).move_to([0, 0.35, 0])
                s1 = Sector(radius=1.85, start_angle=-PI/5, angle=2*PI/5, color=CYAN, fill_opacity=0.22, stroke_width=0).move_to([0, 0.35, 0])
                s2 = Sector(radius=1.85, start_angle=PI-PI/5, angle=2*PI/5, color=CYAN, fill_opacity=0.22, stroke_width=0).move_to([0, 0.35, 0])
                ve = Line([0, -0.85, 0], [0, 1.55, 0], color=CYAN, stroke_width=6)
                op = min(1.0, max(0.15, tv / 4.5))
                he = Line([-1.2, 0.35, 0], [1.2, 0.35, 0], color=GOLD if tv > 2.5 else PINK, stroke_width=6).set_opacity(op)
                return VGroup(circ, s1, s2, ve, he)

        mob = always_redraw(dyn_scene)
        self.add(mob)
        self.play(t_tr.animate.set_value(2.6), run_time=6.2, rate_func=linear)

        v2 = view_caption("2. Duistermaat–Guillemin (1975) nối phổ Laplacian với quỹ đạo tuần hoàn!", color=GOLD, size=20, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.play(t_tr.animate.set_value(5.2), run_time=6.2, rate_func=linear)

        n1 = Text("Hình học Symplectic & giải tích vi địa phương thống nhất PDE hiện đại!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0:
            n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.4*(t-3.14)**2), lambda t: math.sin(2*t)*math.exp(-0.15*(t-3.14)**2), lambda t: math.cos(3*t)*0.7],
            ['1969: M. Sato', '1971: L. Hörmander', '1975: Duistermaat'],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)
