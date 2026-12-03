import math
import numpy as np
from topo_studio import *

class DeLiouvilleFundamental(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=402))
        t_main = gradient_serif("Ma Trận Cơ Bản & Liouville", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Giải IVP Bằng Φ(t)·Φ(0)⁻¹·x₀  &  Thể Tích Pha det Φ(t)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Định lý Liouville: det Φ(t) = det Φ(0) · exp(∫ tr(A) dt)", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        O = np.array([0, 0.35, 0])
        t_tr = ValueTracker(0.0)
        def dyn_vol():
            tv = t_tr.get_value()
            scale = math.exp(-0.22 * tv)
            v1 = np.array([1.5*scale*math.cos(tv), 1.5*scale*math.sin(tv), 0])
            v2 = np.array([-1.5*scale*math.sin(tv), 1.5*scale*math.cos(tv), 0])
            return VGroup(
                Polygon(O, O+v1, O+v1+v2, O+v2, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.5),
                Arrow(O, O+v1, buff=0, color=CYAN, stroke_width=4),
                Arrow(O, O+v2, buff=0, color=PINK, stroke_width=4),
            )
        vol = always_redraw(dyn_vol)
        self.add(vol)
        n1 = Text("tr(A) < 0: thể tích không gian pha co lại; tr(A) = 0: bảo toàn!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), t_tr.animate.set_value(3.2), run_time=4.8, rate_func=smooth)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.25*t), lambda t: 1.0, lambda t: math.exp(0.2*t)],
            ["tr(A) < 0 (Co lại)", "tr(A) = 0 (Bảo toàn)", "tr(A) > 0 (Giãn nở)"],
            [MINT, GOLD, CORAL], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
