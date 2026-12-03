import math
import numpy as np
from topo_studio import *

class DeBesselDrumhead(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=605))
        t_main = gradient_serif("Hàm Bessel Jₙ(x) & Mặt Trống", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("x²y'' + xy' + (x² - n²)y = 0  (Dao Động Trụ & Sóng Tròn)", size=26, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("J₀(x), J₁(x), J₂(x): dao động tắt dần như sin/cos trên mặt trống tròn!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y): return np.array([-2.1 + 4.2*(x/10.0), 0.35 + 1.8*y, 0.0])
        xs = np.linspace(0.05, 10.0, 140)
        # Clean Bessel approximations
        j0 = [to_p(x, math.cos(x - math.pi/4)*math.sqrt(2/(math.pi*(x+0.6))) if x > 1 else 1 - 0.25*x**2) for x in xs]
        j1 = [to_p(x, math.cos(x - 3*math.pi/4)*math.sqrt(2/(math.pi*(x+0.8))) if x > 1.2 else 0.5*x*(1-0.125*x**2)) for x in xs]
        self.play(Create(VMobject(color=CYAN, stroke_width=5).set_points_smoothly(j0)),
                  Create(VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(j1)), run_time=3.2)
        n1 = Text("Các không điểm của Jₙ(x) chính là các vòng nút đứng yên trên mặt trống!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.cos(2*t)*math.exp(-0.15*t), lambda t: math.sin(2*t)*math.exp(-0.15*t), lambda t: 1.0/math.sqrt(1+t)],
            ["J₀(x) (tâm dao động)", "J₁(x) (bằng 0 tại tâm)", "Biên độ ~ 1/√x"],
            [CYAN, GOLD, PINK], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
