import math
import numpy as np
from topo_studio import *

class DeParsevalsEnergy(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=806))
        t_main = gradient_serif("Định Lý Parseval & Năng Lượng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tổng Năng Lượng Miền Thời Gian = Tổng Năng Lượng Miền Tần Số", size=25, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("(1/π)∫|f(x)|² dx = a₀²/2 + ∑(aₙ² + bₙ²)  (Pythagoras Vô Hạn Chiều!)", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Energy spectrum bars
        heights = [1.85, 0.95, 0.55, 0.35, 0.22, 0.14]
        cols = [CYAN, TEAL, MINT, GOLD, PINK, LAVENDER]
        bars = VGroup()
        for k, (h, col) in enumerate(zip(heights, cols)):
            x = -1.6 + k * 0.64
            r = Rectangle(width=0.45, height=h, color=col, fill_color=col, fill_opacity=0.65, stroke_width=2).move_to([x, -1.1 + h/2.0, 0])
            bars.add(r)
        self.play(LaggedStart(*[FadeIn(b, shift=UP*0.2) for b in bars], lag_ratio=0.18), run_time=2.8)
        n1 = Text("Phổ năng lượng |cₙ|² giảm nhanh ⇒ Nén MP3/JPEG chỉ giữ vài hài đầu!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t)+0.5*math.sin(2*t), lambda t: math.exp(-0.5*t), lambda t: 1.0],
            ["Tín hiệu f(x)", "Phổ năng lượng |cₙ|²", "Bảo toàn L² (Parseval)"],
            [CYAN, GOLD, MINT], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
