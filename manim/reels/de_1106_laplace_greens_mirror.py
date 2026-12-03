import math
import numpy as np
from topo_studio import *

class DeLaplaceGreensMirror(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=5651))
        t_main = gradient_serif("Hàm Green & Phương Pháp Ảnh Gương", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đặt Điện Tích Ảo -q Đối Xứng Qua Mặt Phẳng Nối Đất", size=24, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Cặp điện tích (+q, -q) tự động triệt tiêu thế năng bằng 0 trên mặt gương!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        t_tr = ValueTracker(0.0)
        mode = "mirror_charge"
        xs = np.linspace(-1.9, 1.9, 100)

        def dyn_lap():
            tv = t_tr.get_value()
            if mode == "polar_disk":
                ang = tv * 1.2
                c = Circle(radius=1.65, color=CYAN, stroke_width=4).move_to([0, 0.35, 0])
                p0 = Dot([0, 0.35, 0], radius=0.13, color=GOLD)
                px = Dot([1.65*math.cos(ang), 0.35 + 1.65*math.sin(ang), 0], radius=0.11, color=PINK)
                ray = Line([0, 0.35, 0], px.get_center(), color=GOLD, stroke_width=3)
                return VGroup(c, ray, p0, px)
            elif mode == "mirror_charge":
                d = 1.35 - 0.35*math.sin(tv)
                wall = Line([0, -1.6, 0], [0, 2.3, 0], color=GOLD, stroke_width=4)
                q1 = Dot([-d, 0.35, 0], radius=0.16, color=CORAL)
                q2 = Dot([d, 0.35, 0], radius=0.16, color=CYAN)
                return VGroup(wall, q1, q2, Circle(radius=0.75, color=CORAL, stroke_width=2, stroke_opacity=0.45).move_to(q1),
                              Circle(radius=0.75, color=CYAN, stroke_width=2, stroke_opacity=0.45).move_to(q2))
            elif mode == "grid_relax":
                g = VGroup()
                for ix in [-1.2, 0.0, 1.2]:
                    for iy in [-0.85, 0.35, 1.55]:
                        r = 0.22 + 0.06*math.sin(tv + ix + iy)
                        g.add(Dot([ix, iy, 0], radius=r, color=MINT if (ix==0 and iy==0.35) else CYAN))
                return g
            elif mode == "poisson_bump":
                h = 0.5 + 0.9*math.sin(tv*0.7)**2
                pts = [np.array([x, -0.8 + 2.0*h*math.exp(-x**2*1.2), 0]) for x in xs]
                return VMobject(color=GOLD, stroke_width=5).set_points_smoothly(pts)
            else:
                # Saddle / equipotential curves
                a = 0.4 + 0.5*math.sin(tv*0.8)
                pts1 = [np.array([x, 0.35 + a*0.35*x**2, 0]) for x in xs]
                pts2 = [np.array([x, 0.35 - a*0.35*x**2, 0]) for x in xs]
                return VGroup(
                    VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts1),
                    VMobject(color=PINK, stroke_width=4.5).set_points_smoothly(pts2),
                )

        lp = always_redraw(dyn_lap)
        self.add(lp)
        self.play(t_tr.animate.set_value(2.6), run_time=6.2, rate_func=linear)

        v2 = view_caption("2. Đối xứng điều hòa & nguyên lý cực trị trên miền đóng!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.play(t_tr.animate.set_value(5.2), run_time=6.2, rate_func=linear)

        n1 = Text("Giải nhanh bài toán thế tĩnh điện trên nửa không gian và hình cầu!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.sin(t), lambda t: 0.5],
            ["Đẳng thế φ(x,y)", "Đường dòng ψ(x,y)", "Δu = 0 (Cân bằng)"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)
