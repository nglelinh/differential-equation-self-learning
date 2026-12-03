import math
import numpy as np
from topo_studio import *

class DeFnoSpectralConv(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=890))
        t_main = gradient_serif("Fourier Neural Operator (FNO)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tích Chập Phổ O(N log N) Giải PDE Nhanh Gấp 1000×", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("FFT → Nhân trọng số trên các mode tần số thấp → iFFT!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Pipeline blocks: Input -> FFT -> Filter k_max -> iFFT -> Output
        b1 = RoundedRectangle(width=1.4, height=1.2, corner_radius=0.15, color=CYAN, fill_color=CYAN, fill_opacity=0.22).move_to([-1.55, 0.35, 0])
        b2 = RoundedRectangle(width=1.4, height=1.2, corner_radius=0.15, color=GOLD, fill_color=GOLD, fill_opacity=0.22).move_to([0.0, 0.35, 0])
        b3 = RoundedRectangle(width=1.4, height=1.2, corner_radius=0.15, color=MINT, fill_color=MINT, fill_opacity=0.22).move_to([1.55, 0.35, 0])
        l1 = Text("FFT", font=SERIF, font_size=24, color=CYAN).move_to(b1)
        l2 = Text("R·F(u)", font=SERIF, font_size=24, color=GOLD).move_to(b2)
        l3 = Text("iFFT", font=SERIF, font_size=24, color=MINT).move_to(b3)
        a1 = Arrow([-0.85, 0.35, 0], [-0.70, 0.35, 0], buff=0, color=WHITE)
        a2 = Arrow([0.70, 0.35, 0], [0.85, 0.35, 0], buff=0, color=WHITE)
        self.play(FadeIn(b1), FadeIn(l1), FadeIn(b2), FadeIn(l2), FadeIn(b3), FadeIn(l3), Create(a1), Create(a2), run_time=2.5)
        n1 = Text("Học trực tiếp trên phổ tần số nên bất biến độ phân giải lưới (Zero-shot)!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t)+0.4*math.cos(2*t), lambda t: 1.0 if t < 2.8 else 0.1, lambda t: math.sin(t)],
            ["Trường đầu vào", "Cắt mode k ≤ k_max", "Nghiệm PDE đầu ra"],
            [CYAN, GOLD, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
