import math
import numpy as np
from topo_studio import *

class DeTransferFeedback(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=308))
        t_main = gradient_serif("Hàm Truyền & Phản Hồi", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Cứu Hệ Bất Ổn H(s) = 1/(s - 2) Bằng Phản Hồi Âm K", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Khi K = 0: cực s = +2 > 0 (bên phải) → Kéo sang trái khi K > 2!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        im_axis = DashedLine([0, -1.9, 0], [0, 2.6, 0], color=WHITE, stroke_width=2.5, stroke_opacity=0.6)
        re_axis = Line([-2.2, 0.35, 0], [2.2, 0.35, 0], color=WHITE, stroke_width=1.5, stroke_opacity=0.4)
        self.play(Create(im_axis), Create(re_axis), run_time=0.8)

        k_tr = ValueTracker(0.0)
        def dyn_pole():
            K = k_tr.get_value()
            s = 2.0 - K
            px = max(-2.0, min(2.0, 0.55 * s))
            col = CORAL if s >= 0 else MINT
            return Dot([px, 0.35, 0], radius=0.16, color=col)

        def dyn_kl():
            K = k_tr.get_value()
            s = 2.0 - K
            col = CORAL if s >= 0 else MINT
            st = "BẤT ỔN (eˢᵗ → ∞)" if s >= 0 else "ỔN ĐỊNH (eˢᵗ → 0)"
            return Text(f"K = {K:.1f}  ⇒  Cực s = {s:+.1f}  ({st})", font=SERIF, font_size=21, color=col).move_to([0, -3.30, 0])

        dp = always_redraw(dyn_pole)
        kl = always_redraw(dyn_kl)
        self.add(dp, kl)
        self.play(k_tr.animate.set_value(4.5), run_time=5.0, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(0.35*t), lambda t: math.exp(-0.5*t), lambda t: 1.0 - math.exp(-0.5*t)],
            ["K=0: Bùng nổ", "K=4.5: Tắt dần", "Đáp ứng ổn định"],
            [CORAL, MINT, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
