import math
import numpy as np
from topo_studio import *

class DeRadiusConvergenceGallery(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=609))
        t_main = gradient_serif("Bán Kính Hội Tụ Trong Mặt Phẳng Phức", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tại Sao Chuỗi 1/(1 + x²) Lại Dừng Ở |x| = 1 Dù Trơn Trên ℝ?", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hai cực ẩn trên trục ảo z = ±i chặn đĩa hội tụ ở bán kính R = 1!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        disk = Circle(radius=1.35, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=4).move_to([0, 0.35, 0])
        p_top = Dot([0, 1.70, 0], radius=0.14, color=CORAL)
        p_bot = Dot([0, -1.00, 0], radius=0.14, color=CORAL)
        l1 = Text("+i (cực ẩn!)", font=SERIF, font_size=20, color=CORAL).next_to(p_top, UP, buff=0.10)
        l2 = Text("-i (cực ẩn!)", font=SERIF, font_size=20, color=CORAL).next_to(p_bot, DOWN, buff=0.10)
        self.play(Create(disk), FadeIn(p_top), FadeIn(p_bot), FadeIn(l1), FadeIn(l2), run_time=2.5)
        n1 = Text("Khoảng cách từ tâm khai triển x₀ tới điểm kỳ dị phức gần nhất = R!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.0/(1+((t-3.14)*0.3)**2), lambda t: 1.0, lambda t: math.cos(t)],
            ["1/(1+x²) trơn trên ℝ", "Đĩa hội tụ R = 1", "Kỳ dị phức z = ±i"],
            [CYAN, MINT, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
