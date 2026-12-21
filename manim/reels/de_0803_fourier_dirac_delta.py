# -*- coding: utf-8 -*-
"""Reel 3: Hàm xung Dirac delta(x) — Chứa mọi tần số ngang nhau.
Adapted from Prof. Gilbert Strang, Differential Equations & Linear Algebra 8.1.
"""
import numpy as np
from manim import *
from fourier_theme import (
    GOLD, CYAN, MINT, ROSE, LAVENDER, CREAM, MUTED, DIM_LINE, CARD_BG,
    add_navy_bg, make_top_header, set_caption, body_text, title_text,
    panel_card, glow_dot, glow_polyline, make_redraw, area_polygons_between, setup_vo, math_text
)


def dirichlet_sn(x, n_float):
    """Smooth Dirichlet kernel S_N(x) = 1/(2pi) + (1/pi) sum_{k=1}^N cos(kx)."""
    # Exact formula: sin((N + 0.5) x) / (2 pi sin(x/2)), handle x -> 0 safely
    half_x = 0.5 * x
    denom = 2.0 * np.pi * np.sin(half_x)
    num = np.sin((n_float + 0.5) * x)
    out = np.where(np.abs(half_x) < 1e-6, (2.0 * n_float + 1.0) / (2.0 * np.pi), num / np.where(np.abs(half_x) < 1e-6, 1.0, denom))
    return out


class FourierDiracDeltaReel(Scene):
    def construct(self):
        add_navy_bg(self)
        mark, end_vo, save_tl = setup_vo(self)

        header, cap = make_top_header(
            "CHUỖI FOURIER · PHẦN 3/3",
            "Hàm Xung Dirac δ(x)",
            "Một mũi xung vô hạn chứa những tần số nào?",
        )
        self.add(header, cap)

        xs = np.linspace(-np.pi, np.pi, 500)

        # ==============================================================
        # BEAT 1: HOOK — Glowing Dirac spike at x = 0 with shimmering cosines
        # ==============================================================
        t0 = mark("s01_hook")
        ax_d = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-0.4, 4.5, 1.0],
            x_length=7.4,
            y_length=4.5,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.7},
        ).move_to([0, 1.65, 0])
        pi_lbls = VGroup(
            math_text("−π", size=22, color=MUTED).next_to(ax_d.c2p(-np.pi, 0), DOWN, buff=0.18),
            math_text("0", size=22, color=GOLD).next_to(ax_d.c2p(0, 0), DOWN, buff=0.18),
            math_text("π", size=22, color=MUTED).next_to(ax_d.c2p(np.pi, 0), DOWN, buff=0.18),
        )

        sig_tr = ValueTracker(0.55)

        def build_pulse():
            sig = sig_tr.get_value()
            ys = np.exp(-0.5 * (xs / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
            ys_clip = np.clip(ys, 0, 4.4)
            pts = [ax_d.c2p(x, y) for x, y in zip(xs, ys_clip)]
            areas = area_polygons_between(ax_d, xs[::2], ys_clip[::2], CYAN, ROSE, opacity=0.38)
            peak_pt = ax_d.c2p(0.0, min(4.35, 1.0 / (sig * np.sqrt(2 * np.pi))))
            return VGroup(areas, glow_polyline(pts, GOLD, 3.0), glow_dot(peak_pt, GOLD, 0.1))

        pulse_dyn = make_redraw(build_pulse)
        hook_card = panel_card(7.2, 1.25, stroke=GOLD).move_to([0, -1.9, 0])
        hook_txt = math_text("δ(<i>x</i>) = ? cos(<i>nx</i>) + ? sin(<i>nx</i>)", size=29, color=GOLD).move_to(hook_card)

        pulse_dyn.suspend_updating()
        self.play(FadeIn(ax_d, pi_lbls, pulse_dyn, hook_card, hook_txt), run_time=0.9)
        pulse_dyn.resume_updating()
        self.play(sig_tr.animate.set_value(0.11), run_time=3.6, rate_func=smooth)
        end_vo("s01_hook", t0)

        # ==============================================================
        # BEAT 2: Narrowing pulse keeping total area = 1.000
        # ==============================================================
        t0 = mark("s02_delta")
        cap = set_caption(self, cap, "Thu hẹp bề rộng → 0, nhưng diện tích luôn bằng 1")
        area_txt = body_text("Diện tích ∫ δ(x) dx = 1.000", size=27, color=MINT, weight=BOLD).move_to(hook_card)
        self.play(ReplacementTransform(hook_txt, area_txt), run_time=0.6)
        self.play(sig_tr.animate.set_value(0.42), run_time=1.4, rate_func=smooth)
        self.play(sig_tr.animate.set_value(0.065), run_time=3.4, rate_func=smooth)
        pulse_dyn.clear_updaters()
        end_vo("s02_delta", t0)

        # ==============================================================
        # BEAT 3: Even symmetry -> strike out all b_n sin(nx) terms
        # ==============================================================
        t0 = mark("s03_even")
        cap = set_caption(self, cap, "δ(x) là hàm chẵn → mọi hệ số sin đều bằng 0!", color=ROSE)
        sym_line = DashedLine(ax_d.c2p(0, -0.3), ax_d.c2p(0, 4.4), color=GOLD, stroke_width=2.6)
        even_tag = math_text("δ(−<i>x</i>) = δ(<i>x</i>)", size=26, color=GOLD).move_to([2.1, 3.6, 0])

        # Overlay an odd sine wave showing opposite signs on left vs right
        ys_sin = 1.15 * np.sin(2 * xs)
        sin_areas = area_polygons_between(ax_d, xs[::2], ys_sin[::2], CYAN, ROSE, opacity=0.32)
        sin_curve = glow_polyline([ax_d.c2p(x, y) for x, y in zip(xs, ys_sin)], ROSE, 2.2, opacity=0.85)

        strike_card = panel_card(7.6, 1.55, stroke=ROSE).move_to([0, -1.9, 0])
        eq_left = math_text("δ(<i>x</i>) = <i>a</i><sub>0</sub> + ∑ <i>a</i><sub><i>n</i></sub> cos(<i>nx</i>) +", size=24, color=CREAM)
        eq_right = math_text("∑ <i>b</i><sub><i>n</i></sub> sin(<i>nx</i>)", size=24, color=ROSE)
        eq_full = VGroup(eq_left, eq_right).arrange(RIGHT, buff=0.14).move_to([0, -1.6, 0])
        bn_zero = body_text("Tất cả bₙ = 0 (chỉ còn cos!)", size=23, color=ROSE, weight=BOLD).move_to([0, -2.3, 0])

        self.play(
            FadeOut(hook_card, area_txt, run_time=0.4),
            FadeIn(sym_line, even_tag, sin_areas, sin_curve, strike_card, eq_full, run_time=0.9),
        )
        strike_line = Line(
            eq_full[1].get_left() + LEFT * 0.08 + DOWN * 0.1,
            eq_full[1].get_right() + RIGHT * 0.08 + UP * 0.1,
            color=ROSE,
            stroke_width=4.5,
        )
        self.play(Create(strike_line), FadeIn(bn_zero), run_time=1.0)
        self.play(eq_full[1].animate.set_opacity(0.32), FadeOut(sin_areas, sin_curve), run_time=1.0)
        end_vo("s03_even", t0)

        # ==============================================================
        # BEAT 4: Evaluate a_0 = 1/(2pi)
        # ==============================================================
        t0 = mark("s04_a0")
        cap = set_caption(self, cap, "Tính a₀: trung bình của δ(x) trên đoạn 2π", color=CYAN)
        a0_box = panel_card(7.6, 1.7, stroke=CYAN).move_to([0, -1.9, 0])
        eq_a0 = math_text("<i>a</i><sub>0</sub> = (1/2π) ∫<sub>−π</sub><sup>π</sup> δ(<i>x</i>) · 1 d<i>x</i> = 1/(2π)", size=26, color=CYAN).move_to(a0_box)

        self.play(
            FadeOut(strike_card, eq_full, strike_line, bn_zero, run_time=0.5),
            FadeIn(a0_box, eq_a0, run_time=0.7),
        )
        self.play(Indicate(eq_a0, color=GOLD, scale_factor=1.04), run_time=1.2)
        end_vo("s04_a0", t0)

        # ==============================================================
        # BEAT 5: Evaluate a_k = 1/pi — every cos(kx) hits 1 at x = 0!
        # ==============================================================
        t0 = mark("s05_ak")
        cap = set_caption(self, cap, "Tại x = 0, mọi sóng cos(kx) đều đi qua giá trị 1!")
        k_sw = ValueTracker(1.0)

        def build_cos_probe():
            k = int(round(k_sw.get_value()))
            yc = 1.6 * np.cos(k * xs)  # scaled for clear view; label says cos(0) = 1
            pts = [ax_d.c2p(x, y) for x, y in zip(xs, yc)]
            pt0 = ax_d.c2p(0, 1.6)
            lbl = body_text(f"cos({k}·0) = 1", size=22, color=CYAN, weight=BOLD).move_to([2.2, 2.35, 0])
            return VGroup(glow_polyline(pts, CYAN, 2.4, opacity=0.88), glow_dot(pt0, MINT, 0.11), lbl)

        cos_probe = make_redraw(build_cos_probe)
        eq_ak = math_text("<i>a</i><sub><i>k</i></sub> = (1/π) ∫ δ(<i>x</i>) cos(<i>kx</i>) d<i>x</i> = cos(0)/π = 1/π", size=24, color=GOLD).move_to(a0_box)

        cos_probe.suspend_updating()
        self.play(FadeIn(cos_probe), ReplacementTransform(eq_a0, eq_ak), run_time=0.8)
        cos_probe.resume_updating()
        self.play(k_sw.animate.set_value(5.0), run_time=4.2, rate_func=linear)
        cos_probe.clear_updaters()
        end_vo("s05_ak", t0)

        # ==============================================================
        # BEAT 6: Equal-height spectrum bar chart!
        # ==============================================================
        t0 = mark("s06_spectrum")
        cap = set_caption(self, cap, "Phổ Fourier phẳng lì: mọi tần số đều bằng 1/π!", color=GOLD)

        base_y = -0.35
        sp_axis = Line([-3.65, base_y, 0], [3.65, base_y, 0], color=MUTED, stroke_width=2.0)
        bars = VGroup()
        bar_h_a0 = 1.55
        bar_h_ak = 3.10  # exactly 2x a_0!
        # k = 0 bar
        b0 = Rectangle(width=0.38, height=bar_h_a0, fill_color=CYAN, fill_opacity=0.85, stroke_color=CREAM, stroke_width=1.2)
        b0.move_to([-3.3, base_y + bar_h_a0 / 2, 0])
        l0 = body_text("0", size=17, color=CYAN).move_to([-3.3, base_y - 0.28, 0])
        bars.add(VGroup(b0, l0))

        for k in range(1, 13):
            bx = -3.3 + k * 0.55
            bk = Rectangle(width=0.36, height=bar_h_ak, fill_color=GOLD, fill_opacity=0.82, stroke_color=CREAM, stroke_width=1.0)
            bk.move_to([bx, base_y + bar_h_ak / 2, 0])
            lk = body_text(str(k), size=16, color=CREAM).move_to([bx, base_y - 0.28, 0])
            bars.add(VGroup(bk, lk))

        flat_line = DashedLine([-2.95, base_y + bar_h_ak, 0], [3.6, base_y + bar_h_ak, 0], color=MINT, stroke_width=2.6)
        flat_lbl = math_text("<i>a</i><sub><i>k</i></sub> = 1/π   (∀ <i>k</i> ≥ 1)", size=26, color=MINT).move_to([0.6, base_y + bar_h_ak + 0.48, 0])
        a0_lbl = math_text("<i>a</i><sub>0</sub> = 1/(2π)", size=21, color=CYAN).move_to([-2.6, base_y + bar_h_a0 + 0.35, 0])

        series_card = panel_card(7.7, 1.45, stroke=GOLD).move_to([0, -2.1, 0])
        series_eq = math_text("δ(<i>x</i>) = 1/(2π) + (1/π) ∑<sub><i>n</i>=1</sub><sup>∞</sup> cos(<i>nx</i>)", size=28, color=GOLD).move_to(series_card)

        self.play(
            FadeOut(ax_d, pi_lbls, pulse_dyn, sym_line, even_tag, cos_probe, a0_box, eq_ak, run_time=0.6),
            FadeIn(sp_axis, series_card, series_eq, run_time=0.6),
        )
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.08), run_time=2.8)
        self.play(Create(flat_line), FadeIn(flat_lbl, a0_lbl), run_time=0.9)
        end_vo("s06_spectrum", t0)

        # ==============================================================
        # BEAT 7: Partial sum S_N(x) live for N = 1 -> 3
        # ==============================================================
        t0 = mark("s07_sum_low")
        cap = set_caption(self, cap, "Cộng ngược các sóng cos(nx): N = 1 → 3")

        ax_s = Axes(
            x_range=[-np.pi, np.pi, np.pi / 2],
            y_range=[-1.2, 6.5, 2.0],
            x_length=7.5,
            y_length=4.7,
            tips=False,
            axis_config={"color": MUTED, "stroke_width": 1.7},
        ).move_to([0, 1.5, 0])
        s_lbls = VGroup(
            math_text("−π", size=22, color=MUTED).next_to(ax_s.c2p(-np.pi, 0), DOWN, buff=0.18),
            math_text("0", size=22, color=GOLD).next_to(ax_s.c2p(0, 0), DOWN, buff=0.18),
            math_text("π", size=22, color=MUTED).next_to(ax_s.c2p(np.pi, 0), DOWN, buff=0.18),
        )

        xs_fine = np.linspace(-np.pi, np.pi, 720)
        n_tr = ValueTracker(1.0)
        s_card = panel_card(7.5, 1.35, stroke=CYAN).move_to([0, -2.05, 0])

        def build_partial_sum():
            nf = n_tr.get_value()
            n_int = max(1, int(round(nf)))
            ys_raw = dirichlet_sn(xs_fine, nf)
            # Adaptive y-scaling when N > 15 so towering spike fits frame dramatically
            peak_true = (2.0 * nf + 1.0) / (2.0 * np.pi)
            scale = 1.0 if peak_true <= 5.8 else (5.8 / peak_true)
            ys_disp = np.clip(ys_raw * scale, -1.1, 6.2)
            pts = [ax_s.c2p(x, y) for x, y in zip(xs_fine, ys_disp)]
            pk = ax_s.c2p(0.0, min(6.15, peak_true * scale))
            txt = body_text(
                f"Số sóng N = {n_int:2d}  |  Đỉnh Sₙ(0) = {peak_true:.2f}",
                size=22,
                color=GOLD if n_int >= 10 else CYAN,
                weight=BOLD,
            ).move_to(s_card)
            return VGroup(glow_polyline(pts, GOLD, 2.7), glow_dot(pk, GOLD, 0.095), txt)

        sum_dyn = make_redraw(build_partial_sum)
        self.play(
            FadeOut(sp_axis, bars, flat_line, flat_lbl, a0_lbl, series_card, series_eq, run_time=0.5),
            FadeIn(ax_s, s_lbls, s_card, run_time=0.8),
        )
        self.add(sum_dyn)
        self.play(n_tr.animate.set_value(3.0), run_time=3.2, rate_func=smooth)
        end_vo("s07_sum_low", t0)

        # ==============================================================
        # BEAT 8: N = 3 -> 10 -> 30 -> 80! Constructive spike at 0, cancels elsewhere
        # ==============================================================
        t0 = mark("s08_sum_high")
        cap = set_caption(self, cap, "N → 80: cộng hưởng dựng đứng ở 0, triệt tiêu hai bên!", color=GOLD)
        self.play(n_tr.animate.set_value(10.0), run_time=1.8, rate_func=smooth)
        self.play(n_tr.animate.set_value(30.0), run_time=2.2, rate_func=smooth)
        self.play(n_tr.animate.set_value(80.0), run_time=2.6, rate_func=smooth)
        sum_dyn.clear_updaters()
        end_vo("s08_sum_high", t0)

        # ==============================================================
        # BEAT 9: Closing puzzle — shifting delta(x) to delta(x - 1)
        # ==============================================================
        t0 = mark("s09_puzzle")
        cap = set_caption(self, cap, "Thử thách nhanh cho bạn!", color=GOLD)
        shift_tr = ValueTracker(0.0)

        def build_shifted_spike():
            x0 = shift_tr.get_value()
            ys_sh = 5.5 * np.exp(-0.5 * ((xs_fine - x0) / 0.055) ** 2)
            pts = [ax_s.c2p(x, y) for x, y in zip(xs_fine, ys_sh)]
            pk = ax_s.c2p(x0, 5.5)
            lbl = math_text("δ(<i>x</i> − 1)" if x0 > 0.5 else "δ(<i>x</i>)", size=26, color=GOLD).next_to(pk, RIGHT, buff=0.18)
            return VGroup(glow_polyline(pts, GOLD, 2.8), glow_dot(pk, GOLD, 0.1), lbl)

        sh_dyn = make_redraw(build_shifted_spike)
        puz_card = panel_card(7.8, 2.55, stroke=CYAN).move_to([0, -2.0, 0])
        p1 = body_text("CÂU ĐỐ", size=23, color=GOLD, weight=BOLD).move_to([0, -1.15, 0])
        p2 = body_text("Nếu dịch xung sang δ(x − 1):", size=24, color=CREAM).move_to([0, -1.8, 0])
        p3 = body_text("Chuỗi Fourier còn thuần túy chỉ có cos không?", size=22, color=MINT, weight=BOLD).move_to([0, -2.5, 0])

        self.play(
            FadeOut(sum_dyn, s_card, run_time=0.45),
            FadeIn(puz_card, p1, p2, p3, run_time=0.65),
        )
        self.add(sh_dyn)
        self.play(shift_tr.animate.set_value(1.0), run_time=2.2, rate_func=smooth)
        sh_dyn.clear_updaters()
        end_vo("s09_puzzle", t0)
        save_tl()
