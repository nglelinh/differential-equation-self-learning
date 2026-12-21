# -*- coding: utf-8 -*-
"""Reel 2: Chiếu hàm lên từng tần số — Tìm a_k, b_k, a_0 và c_k.
Adapted from Prof. Gilbert Strang, Differential Equations & Linear Algebra 8.1.
"""
import numpy as np
from manim import *
from fourier_theme import (
    GOLD, CYAN, MINT, ROSE, LAVENDER, CREAM, MUTED, DIM_LINE, CARD_BG,
    add_navy_bg, make_top_header, set_caption, body_text, title_text,
    panel_card, glow_dot, glow_polyline, make_redraw, area_polygons_between, setup_vo, math_text
)

# Concrete periodic function with clean exact Fourier coefficients on [-pi, pi]:
# f(x) = 0.60 + 0.90 cos(x) + 0.45 cos(2x) + 0.85 cos(3x) + 0.50 sin(2x)
A0_TRUE = 0.60
A1_TRUE, A2_TRUE, A3_TRUE = 0.90, 0.45, 0.85
B2_TRUE = 0.50


def f_signal(x):
    return (
        A0_TRUE
        + A1_TRUE * np.cos(x)
        + A2_TRUE * np.cos(2 * x)
        + A3_TRUE * np.cos(3 * x)
        + B2_TRUE * np.sin(2 * x)
    )


class FourierProjectionReel(Scene):
    def construct(self):
        add_navy_bg(self)
        mark, end_vo, save_tl = setup_vo(self)

        header, cap = make_top_header(
            "CHUỖI FOURIER · PHẦN 2/3",
            "Chiếu Hàm Lên Từng Tần Số",
            "Tách sóng phức tạp mà không giải hệ vô hạn",
        )
        self.add(header, cap)

        xs = np.linspace(-np.pi, np.pi, 420)
        ys_f = f_signal(xs)

        # ==============================================================
        # BEAT 1: HOOK — Composite wave f(x) splitting into pure harmonics
        # ==============================================================
        t0 = mark("s01_hook")
        ax_f = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-2.6, 3.2, 1.0],
            x_length=7.4,
            y_length=2.4,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.6},
        ).move_to([0, 3.3, 0])
        lbl_f = body_text("Sóng tổng hợp f(x)", size=21, color=GOLD, weight=BOLD).next_to(ax_f, UP, buff=0.1)
        f_curve = glow_polyline([ax_f.c2p(x, y) for x, y in zip(xs, ys_f)], GOLD, 3.0)

        split_tr = ValueTracker(0.0)

        def build_split_waves():
            s = split_tr.get_value()
            specs = [
                (A1_TRUE * np.cos(xs), CYAN, "a₁ cos(x)", 0.85),
                (A2_TRUE * np.cos(2 * xs), MINT, "a₂ cos(2x)", -0.35),
                (A3_TRUE * np.cos(3 * xs), LAVENDER, "a₃ cos(3x)", -1.55),
                (B2_TRUE * np.sin(2 * xs), ROSE, "b₂ sin(2x)", -2.75),
            ]
            grp = VGroup()
            for ycomp, col, tag, y_target in specs:
                y_cur = 3.3 * (1.0 - s) + y_target * s
                pts = [np.array([x * (3.5 / np.pi), y_cur + y * 0.42, 0.0]) for x, y in zip(xs[::2], ycomp[::2])]
                grp.add(glow_polyline(pts, col, 2.3, opacity=0.35 + 0.65 * s))
                if s > 0.35:
                    lbl = body_text(tag, size=18, color=col, weight=BOLD).move_to([-3.0, y_cur + 0.45, 0])
                    lbl.set_opacity(min(1.0, (s - 0.35) / 0.45))
                    grp.add(lbl)
            return grp

        split_dyn = make_redraw(build_split_waves)
        split_dyn.suspend_updating()
        self.play(FadeIn(ax_f, lbl_f, f_curve, split_dyn), run_time=0.8)
        split_dyn.resume_updating()
        self.play(split_tr.animate.set_value(1.0), run_time=3.6, rate_func=smooth)
        split_dyn.clear_updaters()
        end_vo("s01_hook", t0)

        # ==============================================================
        # BEAT 2: Goal — Fourier series expansion & coefficients
        # ==============================================================
        t0 = mark("s02_goal")
        cap = set_caption(self, cap, "Tìm hệ số a₀, aₙ, bₙ của từng sóng cơ sở")
        goal_card = panel_card(7.8, 2.3, stroke=GOLD).move_to([0, -0.75, 0])
        goal_eq = math_text("<i>f</i>(<i>x</i>) = <i>a</i><sub>0</sub> + ∑<sub><i>n</i>=1</sub><sup>∞</sup> (<i>a</i><sub><i>n</i></sub> cos <i>nx</i> + <i>b</i><sub><i>n</i></sub> sin <i>nx</i>)", size=26, color=CREAM).move_to([0, -0.35, 0])
        goal_sub = body_text("Mỗi hệ số đo mức đóng góp của tần số n", size=21, color=CYAN).move_to([0, -1.35, 0])

        self.play(
            FadeOut(split_dyn, run_time=0.6),
            FadeIn(goal_card, goal_eq, goal_sub, run_time=0.8),
        )
        self.play(Indicate(goal_eq, color=GOLD, scale_factor=1.04), run_time=1.8)
        end_vo("s02_goal", t0)

        # ==============================================================
        # BEAT 3: Multiply f(x) by test probe cos(kx)
        # ==============================================================
        t0 = mark("s03_probe")
        cap = set_caption(self, cap, "Nhân f(x) với sóng dò cos(kx) rồi lấy tích phân")

        ax_prod = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-2.8, 3.2, 1.5],
            x_length=7.4,
            y_length=2.7,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.6},
        ).move_to([0, -0.15, 0])
        lbl_prod = body_text("Tích f(x) · cos(kx)", size=20, color=CREAM).next_to(ax_prod, UP, buff=0.1)

        k_tr = ValueTracker(1.0)
        read_card = panel_card(7.6, 1.95, stroke=CYAN).move_to([0, -2.75, 0])

        def build_probe_system():
            k = k_tr.get_value()
            probe = np.cos(k * xs)
            prod = ys_f * probe
            # Exact numerical integral over [-pi, pi]
            integ = float(np.trapezoid(prod, xs))
            p_probe = [ax_f.c2p(x, y * 1.4) for x, y in zip(xs, probe)]
            p_prod = [ax_prod.c2p(x, y) for x, y in zip(xs, prod)]
            areas = area_polygons_between(ax_prod, xs[::2], prod[::2], CYAN, ROSE, opacity=0.45)

            is_hit = abs(k - 3.0) < 0.08 or abs(k - 1.0) < 0.08 or abs(k - 2.0) < 0.08
            col = GOLD if abs(k - 3.0) < 0.08 else (MINT if is_hit else ROSE)
            k_txt = body_text(f"Tần số dò:  k = {k:.2f}", size=22, color=CYAN, weight=BOLD).move_to([0, -2.18, 0])
            i_txt = body_text(f"∫ f(x) cos(kx) dx = {integ:+.2f}", size=23, color=col, weight=BOLD).move_to([0, -2.68, 0])
            # Live horizontal bar gauge
            bar_bg = Line([-3.1, -3.28, 0], [3.1, -3.28, 0], color=DIM_LINE, stroke_width=10)
            zero_m = Line([0, -3.46, 0], [0, -3.10, 0], color=CREAM, stroke_width=2.2)
            bar_x = np.clip(integ * 0.95, -3.1, 3.1)
            bar_v = Line([0, -3.28, 0], [bar_x, -3.28, 0], color=col, stroke_width=10)
            return VGroup(
                glow_polyline(p_probe, CYAN, 2.2, opacity=0.85),
                areas,
                glow_polyline(p_prod, CREAM, 2.3),
                k_txt, i_txt, bar_bg, bar_v, zero_m,
            )

        probe_dyn = make_redraw(build_probe_system)
        self.play(
            FadeOut(goal_card, goal_eq, goal_sub, run_time=0.5),
            FadeIn(ax_prod, lbl_prod, read_card, run_time=0.8),
        )
        self.add(probe_dyn)
        end_vo("s03_probe", t0)

        # ==============================================================
        # BEAT 4: Sweep k across mismatched frequencies -> drops to 0
        # ==============================================================
        t0 = mark("s04_filter")
        cap = set_caption(self, cap, "Mọi tần số lệch pha và mọi sóng sin đều triệt tiêu!")
        self.play(k_tr.animate.set_value(1.55), run_time=1.8, rate_func=smooth)
        self.play(k_tr.animate.set_value(2.48), run_time=2.2, rate_func=smooth)
        self.play(k_tr.animate.set_value(3.55), run_time=1.4, rate_func=smooth)
        end_vo("s04_filter", t0)

        # ==============================================================
        # BEAT 5: Lock onto k = 3 -> resonance spikes to pi * a_3!
        # ==============================================================
        t0 = mark("s05_resonate")
        cap = set_caption(self, cap, "Trùng k = 3: cộng hưởng bật vọt lên π · a₃!", color=GOLD)
        self.play(k_tr.animate.set_value(3.0), run_time=1.8, rate_func=smooth)
        res_badge = body_text("= π · a₃ ≈ +2.67", size=24, color=GOLD, weight=BOLD).move_to([0, -4.15, 0])
        self.play(FadeIn(res_badge, shift=UP * 0.15), run_time=0.6)
        probe_dyn.clear_updaters()
        end_vo("s05_resonate", t0)

        # ==============================================================
        # BEAT 6: Formulas for a_k and b_k + spectrum bars
        # ==============================================================
        t0 = mark("s06_ak_bk")
        cap = set_caption(self, cap, "Chia cho π: công thức tìm mọi aₖ và bₖ")
        # Mini bar chart of extracted coefficients
        bars_grp = VGroup()
        coeffs = [("a₁", A1_TRUE, CYAN), ("a₂", A2_TRUE, MINT), ("a₃", A3_TRUE, GOLD), ("b₂", B2_TRUE, ROSE)]
        base_y = 1.65
        for idx, (nm, val, col) in enumerate(coeffs):
            bx = -2.4 + idx * 1.6
            h = val * 2.2
            rect = Rectangle(width=0.95, height=h, fill_color=col, fill_opacity=0.78, stroke_color=CREAM, stroke_width=1.4)
            rect.move_to([bx, base_y + h / 2, 0])
            lb = body_text(nm, size=22, color=col, weight=BOLD).move_to([bx, base_y - 0.32, 0])
            vl = body_text(f"{val:.2f}", size=19, color=CREAM).next_to(rect, UP, buff=0.08)
            bars_grp.add(VGroup(rect, lb, vl))
        baseline = Line([-3.4, base_y, 0], [3.4, base_y, 0], color=MUTED, stroke_width=1.8)

        ab_card = panel_card(7.8, 2.75, stroke=GOLD).move_to([0, -1.25, 0])
        eq_ak = math_text("<i>a</i><sub><i>k</i></sub> = (1/π) ∫<sub>−π</sub><sup>π</sup> <i>f</i>(<i>x</i>) cos(<i>kx</i>) d<i>x</i>", size=28, color=GOLD).move_to([0, -0.65, 0])
        eq_bk = math_text("<i>b</i><sub><i>k</i></sub> = (1/π) ∫<sub>−π</sub><sup>π</sup> <i>f</i>(<i>x</i>) sin(<i>kx</i>) d<i>x</i>", size=28, color=CYAN).move_to([0, -1.85, 0])

        self.play(
            FadeOut(ax_f, lbl_f, f_curve, ax_prod, lbl_prod, read_card, probe_dyn, res_badge, run_time=0.6),
            FadeIn(baseline, bars_grp, ab_card, eq_ak, eq_bk, run_time=0.9),
        )
        end_vo("s06_ak_bk", t0)

        # ==============================================================
        # BEAT 7: a_0 = horizontal mean/balance line of f(x)
        # ==============================================================
        t0 = mark("s07_a0")
        cap = set_caption(self, cap, "a₀ chính là mức trung bình cân bằng của f(x)", color=MINT)
        ax_m = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-2.4, 3.2, 1.0],
            x_length=7.4,
            y_length=4.0,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.6},
        ).move_to([0, 1.55, 0])
        f_m = glow_polyline([ax_m.c2p(x, y) for x, y in zip(xs, ys_f)], GOLD, 2.8)

        lvl_tr = ValueTracker(2.4)

        def build_mean_balance():
            lvl = lvl_tr.get_value()
            y_rel = ys_f - lvl
            # Shade above/below lvl
            grp = VGroup()
            for i in range(0, len(xs) - 2, 2):
                x0, x1 = xs[i], xs[i + 2]
                y0, y1 = ys_f[i], ys_f[i + 2]
                col = CYAN if (y0 + y1) * 0.5 >= lvl else ROSE
                p0 = ax_m.c2p(x0, lvl)
                p1 = ax_m.c2p(x1, lvl)
                p2 = ax_m.c2p(x1, y1)
                p3 = ax_m.c2p(x0, y0)
                grp.add(Polygon(p0, p1, p2, p3, stroke_width=0, fill_color=col, fill_opacity=0.35))
            line = DashedLine(ax_m.c2p(-np.pi, lvl), ax_m.c2p(np.pi, lvl), color=MINT, stroke_width=3.5)
            tag = body_text(f"y = {lvl:.2f}", size=22, color=MINT, weight=BOLD).next_to(line, RIGHT, buff=0.1)
            return VGroup(grp, line, tag)

        mean_dyn = make_redraw(build_mean_balance)
        a0_card = panel_card(7.6, 1.65, stroke=MINT).move_to([0, -1.85, 0])
        eq_a0 = math_text("<i>a</i><sub>0</sub> = (1/2π) ∫<sub>−π</sub><sup>π</sup> <i>f</i>(<i>x</i>) d<i>x</i> = 0.60", size=28, color=MINT).move_to(a0_card)

        self.play(
            FadeOut(baseline, bars_grp, ab_card, eq_ak, eq_bk, run_time=0.5),
            FadeIn(ax_m, f_m, a0_card, eq_a0, run_time=0.8),
        )
        self.add(mean_dyn)
        self.play(lvl_tr.animate.set_value(A0_TRUE), run_time=3.4, rate_func=smooth)
        mean_dyn.clear_updaters()
        end_vo("s07_a0", t0)

        # ==============================================================
        # BEAT 8: Complex form c_k with rotating phasor e^{-ikx}
        # ==============================================================
        t0 = mark("s08_complex")
        cap = set_caption(self, cap, "Dạng phức: một công thức duy nhất cho cₖ", color=LAVENDER)
        circ_c = np.array([0.0, 2.0, 0.0])
        unit_c = Circle(radius=1.85, color=MUTED, stroke_width=2.0).move_to(circ_c)
        c_ax_h = Line(circ_c + LEFT * 2.2, circ_c + RIGHT * 2.2, color=DIM_LINE, stroke_width=1.4)
        c_ax_v = Line(circ_c + DOWN * 2.2, circ_c + UP * 2.2, color=DIM_LINE, stroke_width=1.4)
        re_lbl = body_text("Re", size=18, color=MUTED).move_to(circ_c + RIGHT * 2.45)
        im_lbl = body_text("Im", size=18, color=MUTED).move_to(circ_c + UP * 2.4)

        th_tr = ValueTracker(0.0)

        def build_phasor():
            th = th_tr.get_value()
            tip = circ_c + 1.85 * np.array([np.cos(-th), np.sin(-th), 0.0])
            arr = Arrow(circ_c, tip, buff=0, color=LAVENDER, stroke_width=4.5, max_tip_length_to_length_ratio=0.14)
            # Trailing arc
            ts = np.linspace(max(0.0, th - 1.5), th, 40)
            pts = [circ_c + 1.85 * np.array([np.cos(-t), np.sin(-t), 0.0]) for t in ts]
            return VGroup(glow_polyline(pts, GOLD, 3.0), arr, glow_dot(tip, GOLD, 0.09))

        phasor_dyn = make_redraw(build_phasor)
        ck_card = panel_card(7.8, 2.15, stroke=LAVENDER).move_to([0, -1.65, 0])
        eq_euler = math_text("<i>e</i><sup>−<i>ikx</i></sup> = cos(<i>kx</i>) − <i>i</i> sin(<i>kx</i>)", size=26, color=CYAN).move_to([0, -1.15, 0])
        eq_ck = math_text("<i>c</i><sub><i>k</i></sub> = (1/2π) ∫<sub>−π</sub><sup>π</sup> <i>f</i>(<i>x</i>) <i>e</i><sup>−<i>ikx</i></sup> d<i>x</i>", size=29, color=GOLD).move_to([0, -2.05, 0])

        self.play(
            FadeOut(ax_m, f_m, mean_dyn, a0_card, eq_a0, run_time=0.5),
            FadeIn(unit_c, c_ax_h, c_ax_v, re_lbl, im_lbl, ck_card, eq_euler, eq_ck, run_time=0.8),
        )
        self.add(phasor_dyn)
        self.play(th_tr.animate.set_value(2 * np.pi), run_time=4.2, rate_func=linear)
        phasor_dyn.clear_updaters()
        end_vo("s08_complex", t0)

        # ==============================================================
        # BEAT 9: Closing puzzle — shifting f(x) up by +2
        # ==============================================================
        t0 = mark("s09_puzzle")
        cap = set_caption(self, cap, "Thử thách nhanh cho bạn!", color=GOLD)
        ax_q = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-2.0, 4.8, 1.0],
            x_length=7.0,
            y_length=3.1,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.6},
        ).move_to([0, 2.1, 0])
        c_old = glow_polyline([ax_q.c2p(x, y) for x, y in zip(xs, ys_f)], MUTED, 2.0, opacity=0.55)
        c_new = glow_polyline([ax_q.c2p(x, y) for x, y in zip(xs, ys_f)], GOLD, 2.8)
        up_arr = Arrow(ax_q.c2p(0, 1.2), ax_q.c2p(0, 3.2), buff=0.05, color=MINT, stroke_width=5)
        up_lbl = body_text("+2", size=26, color=MINT, weight=BOLD).next_to(up_arr, RIGHT, buff=0.12)

        puz_card = panel_card(7.8, 2.7, stroke=CYAN).move_to([0, -1.65, 0])
        p1 = body_text("CÂU ĐỐ", size=23, color=GOLD, weight=BOLD).move_to([0, -0.75, 0])
        p2 = body_text("Dịch f(x) lên thêm +2 đơn vị:", size=24, color=CREAM).move_to([0, -1.4, 0])
        p3 = body_text("Hệ số Fourier nào thay đổi? Bao nhiêu?", size=23, color=MINT, weight=BOLD).move_to([0, -2.15, 0])

        self.play(
            FadeOut(unit_c, c_ax_h, c_ax_v, re_lbl, im_lbl, phasor_dyn, ck_card, eq_euler, eq_ck, run_time=0.5),
            FadeIn(ax_q, c_old, c_new, puz_card, p1, p2, p3, run_time=0.8),
        )
        shift_vec = ax_q.c2p(0, 2.0) - ax_q.c2p(0, 0.0)
        self.play(c_new.animate.shift(shift_vec), GrowArrow(up_arr), FadeIn(up_lbl), run_time=1.8)
        end_vo("s09_puzzle", t0)
        save_tl()
