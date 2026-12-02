import math
import numpy as np
from topo_studio import *

class DeSeparableBlowup(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=1012))
        t_main = gradient_serif("Phương Trình Tách Biến", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("dy/dx = -2xy²  ⇒  Nghiệm Toàn Cục vs Bùng Nổ!", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Tách biến: y⁻² dy = -2x dx ⇒ y(x) = 1 / (x² + C)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        def to_p(x, y):
            return np.array([1.05 * x, 0.35 + 0.72 * y, 0.0])

        ax = VGroup(Line([-2.2, 0.35, 0], [2.2, 0.35, 0], color=WHITE, stroke_width=1.5, stroke_opacity=0.35),
                    Line([0, -1.8, 0], [0, 2.5, 0], color=WHITE, stroke_width=1.5, stroke_opacity=0.35))
        self.play(Create(ax), run_time=0.8)

        # Case 1: C = 2 (y(0) = 0.5) -> smooth everywhere!
        xs = np.linspace(-2.0, 2.0, 120)
        c_pos = VMobject(color=MINT, stroke_width=5).set_points_smoothly([to_p(x, 1.0 / (x**2 + 2.0)) for x in xs])
        d_pos = Dot(to_p(0, 0.5), radius=0.11, color=MINT)
        n1 = Text("y(0) = 1/2 (C = +2): xác định êm mượt trên toàn (-∞, +∞)", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(d_pos), Create(c_pos), FadeIn(n1), run_time=2.8)
        self.wait(2.2)

        # Case 2: C = -1 (y(0) = -1) -> blow up at x = +-1!
        v2 = view_caption("2. Bất ngờ! Với y(0) = -1 (C = -1): nghiệm BÙNG NỔ tại x = ±1!", color=CORAL, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(n1), run_time=0.7)
        v_cap = v2

        xs_mid = np.linspace(-0.76, 0.76, 80)
        c_neg = VMobject(color=CORAL, stroke_width=5).set_points_smoothly([to_p(x, 1.0 / (x**2 - 1.0)) for x in xs_mid])
        asymL = DashedLine(to_p(-1, -2.5), to_p(-1, 2.8), color=GOLD, stroke_width=3)
        asymR = DashedLine(to_p(1, -2.5), to_p(1, 2.8), color=GOLD, stroke_width=3)
        d_neg = Dot(to_p(0, -1.0), radius=0.11, color=CORAL)
        n2 = Text("Khoảng xác định bị thu hẹp còn (-1, 1) dù phương trình rất hiền!", font=SERIF, font_size=20, color=CORAL).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)
        self.play(Create(asymL), Create(asymR), FadeIn(d_neg), Create(c_neg), FadeIn(n2), run_time=3.0)
        self.wait(2.2)

        # Case 3: Equilibrium y = 0 lost when dividing!
        v3 = view_caption("3. Cảnh giác: chia cho y² dễ làm mất nghiệm cân bằng y ≡ 0!", color=CYAN, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), FadeOut(n2), run_time=0.7)
        eq_0 = Line([-2.0, 0.35, 0], [2.0, 0.35, 0], color=CYAN, stroke_width=5)
        n3 = Text("Luôn kiểm tra g(y) = 0 trước khi tách biến!", font=SERIF, font_size=21, color=CYAN).move_to([0, -3.30, 0])
        self.play(Create(eq_0), FadeIn(n3), run_time=1.8)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.0 / (((t-3.14)*0.6)**2 + 1.0), lambda t: min(2.5, 1.0 / max(0.2, abs(((t-3.14)*0.4)**2 - 1.0))), lambda t: 0.0],
            ["Nghiệm mượt C>0", "Bùng nổ C<0", "Cân bằng y ≡ 0"],
            [MINT, CORAL, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.5)
