import math
import numpy as np
from topo_studio import *

class DeWaveHuygens2d3d(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=7053))
        t_main = gradient_serif("Sóng 2D vs 3D (Nguyên Lý Huygens)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tại Sao Âm Thanh Trong 3D Sắc Nét Còn Sóng Nước 2D Để Lại Đuôi?", size=24, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Sóng 3D truyền mặt đầu sắc nét; sóng 2D kéo theo đuôi dư âm!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        xs = np.linspace(-2.0, 2.0, 140)
        t_tr = ValueTracker(0.0)
        mode = "huygens"

        def dyn_wave():
            tv = t_tr.get_value()
            if mode == "dalembert":
                y1 = [np.array([x, 0.35 + 1.1*math.exp(-((x - 0.8*tv)**2)*6), 0]) for x in xs]
                y2 = [np.array([x, 0.35 + 1.1*math.exp(-((x + 0.8*tv)**2)*6), 0]) for x in xs]
                yt = [np.array([x, 0.35 + 0.75*(math.exp(-((x - 0.8*tv)**2)*6) + math.exp(-((x + 0.8*tv)**2)*6)), 0]) for x in xs]
                return VGroup(
                    VMobject(color=CYAN, stroke_width=3, stroke_opacity=0.65).set_points_smoothly(y1),
                    VMobject(color=PINK, stroke_width=3, stroke_opacity=0.65).set_points_smoothly(y2),
                    VMobject(color=GOLD, stroke_width=5).set_points_smoothly(yt),
                )
            elif mode == "reflection":
                # Pulse hitting right wall x=2 and flipping upside down!
                x_c = 1.8 - abs(1.8 - 1.2*tv)
                sgn = 1.0 if 1.2*tv < 1.8 else -1.0
                pts = [np.array([x, 0.35 + 1.35*sgn*math.exp(-((x - (x_c if sgn>0 else 1.8-(1.2*tv-1.8)))**2)*7), 0]) for x in xs]
                wall = Line([2.0, -1.5, 0], [2.0, 2.2, 0], color=CORAL, stroke_width=4)
                return VGroup(wall, VMobject(color=CYAN if sgn>0 else CORAL, stroke_width=5).set_points_smoothly(pts))
            elif mode == "huygens":
                r1 = 0.25 + 0.55*tv
                r2 = max(0.05, r1 - 0.45)
                return VGroup(
                    Circle(radius=min(2.1, r1), color=CYAN, stroke_width=4.5).move_to([0, 0.35, 0]),
                    Circle(radius=min(1.8, r2), color=PINK, stroke_width=2.5, stroke_opacity=0.6).move_to([0, 0.35, 0]),
                )
            elif mode == "dispersion":
                pts = [np.array([x, 0.35 + 1.1*math.exp(-((x - 0.4*tv)**2)/(0.15 + 0.25*tv))*math.cos(4*x - 2*tv), 0]) for x in xs]
                return VMobject(color=MINT, stroke_width=4.5).set_points_smoothly(pts)
            else:
                pts1 = [np.array([x, 0.35 + 1.25*math.sin(math.pi*(x+2)/4.0)*math.cos(2.5*tv), 0]) for x in xs]
                pts2 = [np.array([x, 0.35 + 0.65*math.sin(2*math.pi*(x+2)/4.0)*math.cos(5.0*tv), 0]) for x in xs]
                return VGroup(
                    VMobject(color=CYAN, stroke_width=5).set_points_smoothly(pts1),
                    VMobject(color=PINK, stroke_width=3.5, stroke_opacity=0.75).set_points_smoothly(pts2),
                )

        wv = always_redraw(dyn_wave)
        self.add(wv)
        self.play(t_tr.animate.set_value(2.6), run_time=6.5, rate_func=linear)

        v2 = view_caption("2. Quan sát sự biến thiên năng lượng & pha sóng theo thời gian!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.play(t_tr.animate.set_value(5.2), run_time=6.5, rate_func=linear)

        n1 = Text("Định lý Huygens chỉ đúng ở không gian chiều lẻ n ≥ 3 (như 3D của chúng ta)!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(2*t), lambda t: math.sin(2*t), lambda t: math.cos(2*t)**2 + math.sin(2*t)**2],
            ["Động năng u_t", "Thế năng c·u_x", "Tổng năng lượng E"],
            [CYAN, PINK, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)
