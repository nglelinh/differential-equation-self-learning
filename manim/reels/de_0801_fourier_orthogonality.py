# -*- coding: utf-8 -*-
"""Reel 1: Trực giao của sin, cos qua tích vô hướng hàm số.
Adapted from Prof. Gilbert Strang, Differential Equations & Linear Algebra 8.1.
"""
import numpy as np
from manim import *
from fourier_theme import (
    GOLD, CYAN, MINT, ROSE, LAVENDER, CREAM, MUTED, DIM_LINE, CARD_BG,
    add_navy_bg, make_top_header, set_caption, body_text, title_text,
    panel_card, glow_dot, glow_polyline, make_redraw, area_polygons_between, setup_vo, math_text
)


class FourierOrthogonalityReel(Scene):
    def construct(self):
        add_navy_bg(self)
        mark, end_vo, save_tl = setup_vo(self)

        header, cap = make_top_header(
            "CHUỖI FOURIER · PHẦN 1/3",
            "Trực Giao Của Sin & Cos",
            "Hai sóng dao động mạnh — tích phân lại bằng 0?",
        )
        self.add(header, cap)

        # ==============================================================
        # BEAT 1: HOOK — cos(7x), cos(12x), and product flashing to 0.00
        # ==============================================================
        t0 = mark("s01_hook")
        ax_top = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-1.4, 1.4, 1.0],
            x_length=7.4,
            y_length=2.2,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.6},
        ).move_to([0, 3.2, 0])
        ax_bot = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-1.2, 1.2, 1.0],
            x_length=7.4,
            y_length=2.1,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.6},
        ).move_to([0, 0.25, 0])

        lbl_top = VGroup(
            body_text("cos(7x)", size=20, color=GOLD, weight=BOLD),
            body_text("·", size=22, color=MUTED),
            body_text("cos(12x)", size=20, color=CYAN, weight=BOLD),
        ).arrange(RIGHT, buff=0.18).next_to(ax_top, UP, buff=0.12)

        lbl_prod = body_text("Tích: cos(7x) · cos(12x)", size=20, color=CREAM).next_to(ax_bot, UP, buff=0.10)

        hook_badge = panel_card(7.2, 1.25, stroke=GOLD).move_to([0, -2.1, 0])
        hook_math = math_text("∫<sub>−π</sub><sup>π</sup> cos(7<i>x</i>) cos(12<i>x</i>) d<i>x</i> = 0", size=31, color=GOLD).move_to(hook_badge)

        xs_hook = np.linspace(-np.pi, np.pi, 360)
        phase_tr = ValueTracker(0.0)

        def build_hook_waves():
            ph = phase_tr.get_value()
            y1 = np.cos(7 * xs_hook + ph)
            y2 = np.cos(12 * xs_hook - 1.3 * ph)
            yp = y1 * y2
            p1 = [ax_top.c2p(x, y) for x, y in zip(xs_hook, y1)]
            p2 = [ax_top.c2p(x, y) for x, y in zip(xs_hook, y2)]
            pp = [ax_bot.c2p(x, y) for x, y in zip(xs_hook, yp)]
            areas = area_polygons_between(ax_bot, xs_hook[::2], yp[::2], CYAN, ROSE, opacity=0.35)
            return VGroup(
                glow_polyline(p1, GOLD, stroke_width=2.6, opacity=0.92),
                glow_polyline(p2, CYAN, stroke_width=2.3, opacity=0.82),
                areas,
                glow_polyline(pp, CREAM, stroke_width=2.2, opacity=0.9),
            )

        hook_waves = make_redraw(build_hook_waves)
        hook_group = VGroup(ax_top, ax_bot, lbl_top, lbl_prod, hook_waves, hook_badge, hook_math)
        self.play(FadeIn(ax_top, ax_bot, lbl_top, lbl_prod, hook_waves), run_time=0.9)
        self.play(
            phase_tr.animate.set_value(2.4),
            FadeIn(hook_badge, hook_math, shift=UP * 0.2),
            run_time=3.8,
            rate_func=linear,
        )
        self.play(phase_tr.animate.set_value(3.8), run_time=2.2, rate_func=linear)
        hook_waves.clear_updaters()
        end_vo("s01_hook", t0)

        # ==============================================================
        # BEAT 2: 2D Perpendicular vectors u . v = 0
        # ==============================================================
        t0 = mark("s02_vec")
        cap = set_caption(self, cap, "Trực giao = vuông góc: tích vô hướng bằng 0")
        plane = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            x_length=5.8,
            y_length=5.8,
            background_line_style={"stroke_color": DIM_LINE, "stroke_width": 1.2, "stroke_opacity": 0.45},
            axis_config={"color": MUTED, "stroke_width": 1.8},
        ).move_to([0, 1.35, 0])

        ang_tr = ValueTracker(0.42)  # starts acute, rotates to pi/2

        def build_vec_scene():
            ang = ang_tr.get_value()
            o = plane.c2p(0, 0)
            u_end = plane.c2p(2.2, 0.0)
            vx, vy = 2.2 * np.cos(ang), 2.2 * np.sin(ang)
            v_end = plane.c2p(vx, vy)
            dot_val = 2.2 * vx
            u_arr = Arrow(o, u_end, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.15)
            v_arr = Arrow(o, v_end, buff=0, color=CYAN, stroke_width=5, max_tip_length_to_length_ratio=0.15)
            u_lbl = math_text("<b>u</b>", size=30, color=GOLD).next_to(u_end, DOWN, buff=0.15)
            v_lbl = math_text("<b>v</b>", size=30, color=CYAN).next_to(v_end, RIGHT if vx >= 0 else LEFT, buff=0.15)
            # Angle indicator
            is_right = abs(ang - np.pi / 2) < 0.04
            if is_right:
                sq = Square(side_length=0.38, color=MINT, stroke_width=2.5).move_to(
                    plane.c2p(0.19, 0.19)
                )
                ang_mark = VGroup(sq, body_text("90°", size=22, color=MINT, weight=BOLD).move_to(plane.c2p(0.65, 0.55)))
            else:
                arc = Arc(radius=0.55, start_angle=0, angle=ang, arc_center=o, color=CREAM, stroke_width=2.2)
                ang_mark = VGroup(arc)
            # Live readout
            col = MINT if is_right else GOLD
            readout = body_text(f"u · v = {dot_val:+.2f}", size=30, color=col, weight=BOLD).move_to([0, -2.5, 0])
            return VGroup(u_arr, v_arr, glow_dot(u_end, GOLD, 0.07), glow_dot(v_end, CYAN, 0.07), u_lbl, v_lbl, ang_mark, readout)

        vec_dyn = make_redraw(build_vec_scene)
        vec_card = panel_card(5.4, 1.05, stroke=MINT).move_to([0, -2.5, 0])

        self.play(
            FadeOut(hook_group, run_time=0.6),
            FadeIn(plane, vec_card, vec_dyn, run_time=0.8),
        )
        self.play(ang_tr.animate.set_value(np.pi / 2), run_time=3.2, rate_func=smooth)
        vec_dyn.clear_updaters()
        end_vo("s02_vec", t0)

        # ==============================================================
        # BEAT 3: Morph discrete sum -> continuous integral inner product
        # ==============================================================
        t0 = mark("s03_morph")
        cap = set_caption(self, cap, "Từ tổng rời rạc sang tích phân liên tục")
        ax_m = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-1.3, 1.3, 1.0],
            x_length=7.2,
            y_length=3.3,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.7},
        ).move_to([0, 1.6, 0])

        n_tr = ValueTracker(6.0)

        def build_riemann_morph():
            n = int(round(n_tr.get_value()))
            xs = np.linspace(-np.pi, np.pi, n, endpoint=False)
            dx = (2 * np.pi) / n
            grp = VGroup()
            for x in xs:
                xc = x + dx * 0.5
                val = np.cos(2 * xc) * np.cos(3 * xc)
                p0 = ax_m.c2p(x + dx * 0.08, 0)
                p1 = ax_m.c2p(x + dx * 0.92, 0)
                p2 = ax_m.c2p(x + dx * 0.92, val)
                p3 = ax_m.c2p(x + dx * 0.08, val)
                col = CYAN if val >= 0 else ROSE
                grp.add(Polygon(p0, p1, p2, p3, fill_color=col, fill_opacity=0.45, stroke_color=col, stroke_width=1.0))
            return grp

        riemann_dyn = make_redraw(build_riemann_morph)
        eq_card = panel_card(7.6, 1.8, stroke=CYAN).move_to([0, -2.0, 0])
        eq_vec = math_text("<b>u</b> · <b>v</b> = ∑<sub><i>i</i>=1</sub><sup><i>n</i></sup> <i>u</i><sub><i>i</i></sub> <i>v</i><sub><i>i</i></sub>", size=30, color=GOLD).move_to([0, -1.65, 0])
        eq_int = math_text("⟨<i>f</i>, <i>g</i>⟩ = ∫<sub>−π</sub><sup>π</sup> <i>f</i>(<i>x</i>) <i>g</i>(<i>x</i>) d<i>x</i>", size=30, color=CYAN).move_to([0, -2.35, 0])

        self.play(
            FadeOut(plane, vec_card, vec_dyn, run_time=0.6),
            FadeIn(ax_m, riemann_dyn, eq_card, eq_vec, run_time=0.8),
        )
        self.play(n_tr.animate.set_value(48.0), FadeIn(eq_int, shift=UP * 0.2), run_time=3.0, rate_func=smooth)
        riemann_dyn.clear_updaters()
        end_vo("s03_morph", t0)

        # ==============================================================
        # BEAT 4: Pure harmonics cos(7x) & cos(12x) drawn by glow pens
        # ==============================================================
        t0 = mark("s04_freq")
        cap = set_caption(self, cap, "Hai tần số thuần khiết trên đoạn [−π, π]")
        ax7 = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-1.3, 1.3, 1.0],
            x_length=7.4,
            y_length=2.2,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.5},
        ).move_to([0, 3.05, 0])
        ax12 = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-1.3, 1.3, 1.0],
            x_length=7.4,
            y_length=2.2,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.5},
        ).move_to([0, -0.35, 0])

        l7 = body_text("cos(7x) — 7 chu kỳ trên [−π, π]", size=21, color=GOLD, weight=BOLD).next_to(ax7, UP, buff=0.12)
        l12 = body_text("cos(12x) — 12 chu kỳ trên [−π, π]", size=21, color=CYAN, weight=BOLD).next_to(ax12, UP, buff=0.12)
        pi_lbls = VGroup(
            math_text("−π", size=22, color=MUTED).next_to(ax12.c2p(-np.pi, 0), DOWN, buff=0.18),
            math_text("0", size=22, color=MUTED).next_to(ax12.c2p(0, 0), DOWN, buff=0.18),
            math_text("π", size=22, color=MUTED).next_to(ax12.c2p(np.pi, 0), DOWN, buff=0.18),
        )

        pen_tr = ValueTracker(-np.pi + 0.05)

        def build_dual_pens():
            xm = pen_tr.get_value()
            xs = np.linspace(-np.pi, xm, max(12, int(60 * (xm + np.pi))))
            p7 = [ax7.c2p(x, np.cos(7 * x)) for x in xs]
            p12 = [ax12.c2p(x, np.cos(12 * x)) for x in xs]
            return VGroup(
                glow_polyline(p7, GOLD, 2.8),
                glow_dot(p7[-1], GOLD, 0.085),
                glow_polyline(p12, CYAN, 2.6),
                glow_dot(p12[-1], CYAN, 0.085),
            )

        dual_pens = make_redraw(build_dual_pens)
        self.play(
            FadeOut(ax_m, riemann_dyn, eq_card, eq_vec, eq_int, run_time=0.6),
            FadeIn(ax7, ax12, l7, l12, pi_lbls, dual_pens, run_time=0.7),
        )
        self.play(pen_tr.animate.set_value(np.pi), run_time=4.8, rate_func=linear)
        dual_pens.clear_updaters()
        end_vo("s04_freq", t0)

        # ==============================================================
        # BEAT 5: Product curve cos(7x)*cos(12x) shading + vs -
        # ==============================================================
        t0 = mark("s05_prod")
        cap = set_caption(self, cap, "Tích cos(7x)·cos(12x): phần dương & âm xen kẽ")
        ax_p = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-1.3, 1.3, 1.0],
            x_length=7.5,
            y_length=3.6,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.8},
        ).move_to([0, 1.7, 0])
        ax_p_lbls = VGroup(
            math_text("−π", size=22, color=MUTED).next_to(ax_p.c2p(-np.pi, 0), DOWN, buff=0.2),
            math_text("0", size=22, color=MUTED).next_to(ax_p.c2p(0, 0), DOWN, buff=0.2),
            math_text("π", size=22, color=MUTED).next_to(ax_p.c2p(np.pi, 0), DOWN, buff=0.2),
        )
        xs_full = np.linspace(-np.pi, np.pi, 600)
        ys_prod = np.cos(7 * xs_full) * np.cos(12 * xs_full)
        prod_curve = glow_polyline([ax_p.c2p(x, y) for x, y in zip(xs_full, ys_prod)], CREAM, 2.5)
        prod_areas = area_polygons_between(ax_p, xs_full, ys_prod, CYAN, ROSE, opacity=0.42)

        legend = VGroup(
            Dot(color=CYAN, radius=0.09), body_text("Diện tích dương (+)", size=20, color=CYAN),
            Dot(color=ROSE, radius=0.09), body_text("Diện tích âm (−)", size=20, color=ROSE),
        ).arrange(RIGHT, buff=0.22).move_to([0, -0.65, 0])

        self.play(
            FadeOut(ax7, ax12, l7, l12, pi_lbls, dual_pens, run_time=0.6),
            FadeIn(ax_p, ax_p_lbls, prod_curve, run_time=0.8),
        )
        self.play(FadeIn(prod_areas, legend), run_time=1.4)
        end_vo("s05_prod", t0)

        # ==============================================================
        # BEAT 6: Sweeping vertical bar accumulating integral live -> 0.000
        # ==============================================================
        t0 = mark("s06_sweep")
        cap = set_caption(self, cap, "Quét từ −π đến π: tổng diện tích triệt tiêu về 0")

        gauge_card = panel_card(7.5, 1.85, stroke=GOLD).move_to([0, -2.25, 0])
        sweep_tr = ValueTracker(-np.pi + 0.02)

        def build_sweep_diff():
            t = sweep_tr.get_value()
            mask = xs_full <= t
            xs_sub = xs_full[mask]
            ys_sub = ys_prod[mask]
            # Exact antiderivative of cos(7x)cos(12x) = 0.5*(cos(5x) + cos(19x))
            # integral from -pi to t is 0.5*(sin(5t)/5 + sin(19t)/19)
            val = 0.5 * (np.sin(5 * t) / 5.0 + np.sin(19 * t) / 19.0)
            areas = area_polygons_between(ax_p, xs_sub, ys_sub, CYAN, ROSE, opacity=0.52)
            bar_top = ax_p.c2p(t, 1.25)
            bar_bot = ax_p.c2p(t, -1.25)
            bar = Line(bar_bot, bar_top, color=GOLD, stroke_width=3.2)
            cur_pt = ax_p.c2p(t, np.cos(7 * t) * np.cos(12 * t))
            col = MINT if abs(t - np.pi) < 0.08 else (CYAN if val >= 0 else ROSE)
            txt = body_text(f"Tích phân tích lũy = {val:+.3f}", size=28, color=col, weight=BOLD).move_to([0, -1.85, 0])
            # Mini balance bar
            bar_bg = Line([-2.8, -2.65, 0], [2.8, -2.65, 0], color=DIM_LINE, stroke_width=10)
            zero_tick = Line([0, -2.85, 0], [0, -2.45, 0], color=CREAM, stroke_width=2.5)
            fill_x = np.clip(val * 12.0, -2.8, 2.8)
            bar_val = Line([0, -2.65, 0], [fill_x, -2.65, 0], color=col, stroke_width=10)
            return VGroup(areas, bar, glow_dot(cur_pt, GOLD, 0.08), txt, bar_bg, bar_val, zero_tick)

        sweep_dyn = make_redraw(build_sweep_diff)
        self.play(FadeOut(prod_areas, run_time=0.4), FadeIn(gauge_card, sweep_dyn, run_time=0.5))
        self.play(sweep_tr.animate.set_value(np.pi), run_time=5.4, rate_func=linear)
        sweep_dyn.clear_updaters()
        end_vo("s06_sweep", t0)

        # ==============================================================
        # BEAT 7: Contrast with cos^2(7x) -> integral climbs to pi = 3.142
        # ==============================================================
        t0 = mark("s07_same")
        cap = set_caption(self, cap, "Trùng tần số: cos²(7x) ≥ 0, diện tích cộng dồn lên π!")
        ys_sq = np.cos(7 * xs_full) ** 2
        sq_curve = glow_polyline([ax_p.c2p(x, y) for x, y in zip(xs_full, ys_sq)], GOLD, 2.8)
        sq_tr = ValueTracker(-np.pi + 0.02)

        def build_sweep_same():
            t = sq_tr.get_value()
            mask = xs_full <= t
            xs_sub = xs_full[mask]
            ys_sub = ys_sq[mask]
            # Exact integral of cos^2(7x) = 0.5*(1 + cos(14x)) from -pi to t
            val = 0.5 * (t + np.pi) + np.sin(14 * t) / 28.0
            areas = area_polygons_between(ax_p, xs_sub, ys_sub, GOLD, ROSE, opacity=0.48)
            bar = Line(ax_p.c2p(t, -0.1), ax_p.c2p(t, 1.25), color=CYAN, stroke_width=3.2)
            cur_pt = ax_p.c2p(t, np.cos(7 * t) ** 2)
            lbl_extra = "  = π!" if abs(t - np.pi) < 0.08 else ""
            txt = body_text(f"Tích phân cos²(7x) = {val:.3f}{lbl_extra}", size=27, color=GOLD, weight=BOLD).move_to([0, -1.85, 0])
            bar_bg = Line([-2.8, -2.65, 0], [2.8, -2.65, 0], color=DIM_LINE, stroke_width=10)
            frac = np.clip(val / np.pi, 0.0, 1.0)
            bar_val = Line([-2.8, -2.65, 0], [-2.8 + 5.6 * frac, -2.65, 0], color=GOLD, stroke_width=10)
            return VGroup(areas, bar, glow_dot(cur_pt, GOLD, 0.08), txt, bar_bg, bar_val)

        same_dyn = make_redraw(build_sweep_same)
        self.play(
            FadeOut(sweep_dyn, prod_curve, legend, run_time=0.5),
            FadeIn(sq_curve, same_dyn, run_time=0.6),
        )
        self.play(sq_tr.animate.set_value(np.pi), run_time=5.0, rate_func=linear)
        same_dyn.clear_updaters()
        end_vo("s07_same", t0)

        # ==============================================================
        # BEAT 8: Summary card
        # ==============================================================
        t0 = mark("s08_summary")
        cap = set_caption(self, cap, "Quy tắc trực giao của hệ lượng giác")
        sum_card = panel_card(7.8, 3.8, stroke=GOLD).move_to([0, 0.6, 0])
        sum_title = title_text("Tính Trực Giao Trên [−π, π]", size=28, color=GOLD).move_to([0, 1.95, 0])
        f1 = math_text("∫<sub>−π</sub><sup>π</sup> cos(<i>mx</i>) cos(<i>nx</i>) d<i>x</i> = 0   (<i>m</i> ≠ <i>n</i>)", size=25, color=CYAN).move_to([0, 0.95, 0])
        f2 = math_text("∫<sub>−π</sub><sup>π</sup> sin(<i>mx</i>) cos(<i>nx</i>) d<i>x</i> = 0   (∀ <i>m</i>, <i>n</i>)", size=25, color=ROSE).move_to([0, 0.0, 0])
        f3 = math_text("∫<sub>−π</sub><sup>π</sup> cos<sup>2</sup>(<i>nx</i>) d<i>x</i> = ∫<sub>−π</sub><sup>π</sup> sin<sup>2</sup>(<i>nx</i>) d<i>x</i> = π", size=24, color=MINT).move_to([0, -0.95, 0])

        self.play(
            FadeOut(ax_p, ax_p_lbls, sq_curve, same_dyn, gauge_card, run_time=0.6),
            FadeIn(sum_card, sum_title, run_time=0.6),
        )
        self.play(FadeIn(f1, shift=RIGHT * 0.2), run_time=1.0)
        self.play(FadeIn(f2, shift=RIGHT * 0.2), run_time=1.0)
        self.play(FadeIn(f3, shift=RIGHT * 0.2), run_time=1.2)
        end_vo("s08_summary", t0)

        # ==============================================================
        # BEAT 9: Closing puzzle inviting comments
        # ==============================================================
        t0 = mark("s09_puzzle")
        cap = set_caption(self, cap, "Thử thách nhanh cho bạn!", color=GOLD)
        puz_card = panel_card(7.8, 4.4, stroke=CYAN).move_to([0, 0.5, 0])
        puz_tag = body_text("CÂU ĐỐ", size=24, color=GOLD, weight=BOLD).move_to([0, 2.15, 0])
        puz_eq = math_text("∫<sub>−π</sub><sup>π</sup> sin(3<i>x</i>) cos(3<i>x</i>) d<i>x</i> = ?", size=32, color=CREAM).move_to([0, 0.95, 0])

        # Mini wave preview inside puzzle card
        ax_q = Axes(
            x_range=[-np.pi, np.pi, np.pi],
            y_range=[-1.1, 1.1, 1],
            x_length=6.4,
            y_length=1.4,
            tips=False,
            axis_config={"color": DIM_LINE, "stroke_width": 1.4},
        ).move_to([0, -0.35, 0])
        xq = np.linspace(-np.pi, np.pi, 240)
        yq = np.sin(3 * xq) * np.cos(3 * xq)
        q_areas = area_polygons_between(ax_q, xq, yq, CYAN, ROSE, opacity=0.45)
        q_curve = glow_polyline([ax_q.c2p(x, y) for x, y in zip(xq, yq)], GOLD, 2.2)
        puz_cta = body_text("Bình luận đáp án của bạn bên dưới nhé!", size=23, color=MINT, weight=BOLD).move_to([0, -1.35, 0])

        self.play(
            FadeOut(sum_card, sum_title, f1, f2, f3, run_time=0.5),
            FadeIn(puz_card, puz_tag, puz_eq, ax_q, q_areas, q_curve, puz_cta, run_time=0.8),
        )
        self.play(Indicate(puz_eq, color=GOLD, scale_factor=1.05), run_time=1.2)
        end_vo("s09_puzzle", t0)
        save_tl()
