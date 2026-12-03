import math
import numpy as np
from topo_studio import *

class DeDiffSolversAi(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=9711))
        t_main = gradient_serif("Bộ Giải Khả Vi (Differentiable Solvers)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Truyền Ngược Gradient Qua RK4 / Adjoint Để Huấn Luyện Mô Hình Vật Lý", size=24, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Tối ưu trực tiếp tham số vật lý bằng Gradient Descent xuyên qua bộ giải ODE!", color=TEAL, size=20, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.4)

        t_tr = ValueTracker(0.0)
        mode = "rk4_fit"
        xs = np.linspace(-1.9, 1.9, 100)

        def dyn_ch13():
            tv = t_tr.get_value()
            if mode == "stiff_blowup":
                pts_good = [np.array([x, -0.5 + 1.2*math.exp(-0.6*(x+1.9)), 0]) for x in xs]
                amp = 0.2 + 0.18*tv
                pts_bad = [np.array([-1.9 + i*0.28, max(-1.8, min(2.3, 0.35 + amp*((-1.15)**i)*0.5)), 0]) for i in range(14)]
                return VGroup(
                    VMobject(color=MINT, stroke_width=4.5).set_points_smoothly(pts_good),
                    VMobject(color=CORAL, stroke_width=3.5).set_points_as_corners(pts_bad),
                )
            elif mode == "sde_paths":
                rng = np.random.default_rng(1308)
                g = VGroup()
                n_show = max(5, min(40, int(5 + tv*7)))
                for col in [CYAN, GOLD, PINK]:
                    y = 0.35
                    pts = []
                    for i in range(n_show):
                        pts.append(np.array([-1.9 + 3.8*(i/39.0), y, 0]))
                        y += rng.normal(0.015, 0.14)
                    g.add(VMobject(color=col, stroke_width=3.5).set_points_as_corners(pts))
                return g
            elif mode == "fem_hats":
                g = VGroup()
                nodes = [-1.8, -0.9, 0.0, 0.9, 1.8]
                for idx, cx in enumerate(nodes[1:-1], 1):
                    h = 0.8 + 0.5*math.sin(tv + idx)
                    g.add(VMobject(color=[CYAN, GOLD, PINK][idx-1], stroke_width=4).set_points_as_corners([[nodes[idx-1], -0.8, 0], [cx, -0.8+h, 0], [nodes[idx+1], -0.8, 0]]))
                return g
            elif mode == "stencil_5":
                r = 0.18 + 0.05*math.sin(tv*2)
                pts = [(0,0.35,GOLD), (-1.1,0.35,CYAN), (1.1,0.35,CYAN), (0,1.45,CYAN), (0,-0.75,CYAN)]
                g = VGroup(Line([-1.1,0.35,0],[1.1,0.35,0],color=TEAL,stroke_width=3), Line([0,-0.75,0],[0,1.45,0],color=TEAL,stroke_width=3))
                for x, y, col in pts: g.add(Dot([x,y,0], radius=r, color=col))
                return g
            elif mode == "order_slopes":
                g = VGroup()
                for sl, col in [(0.45, CORAL), (0.9, GOLD), (1.6, MINT)]:
                    pts = [np.array([x, 1.6 - sl*(x+1.9)*0.45, 0]) for x in xs]
                    g.add(VMobject(color=col, stroke_width=4.5).set_points_smoothly(pts))
                return g
            else:
                exact = VMobject(color=MINT, stroke_width=4.5).set_points_smoothly([np.array([x, -1.0 + 0.55*math.exp(0.45*(x+1.9)), 0]) for x in xs])
                n_steps = max(2, int(2 + tv*2.2))
                dx = 3.8 / n_steps
                e_pts = [np.array([-1.9, -1.0 + 0.55, 0])]
                for k in range(n_steps):
                    xk = -1.9 + k*dx
                    e_pts.append(np.array([xk + dx, -1.0 + 0.55*math.exp(0.45*(xk+1.9)) - 0.35/n_steps, 0]))
                eul = VMobject(color=GOLD, stroke_width=4).set_points_as_corners(e_pts)
                return VGroup(exact, eul)

        mob = always_redraw(dyn_ch13)
        self.add(mob)
        self.play(t_tr.animate.set_value(2.6), run_time=6.2, rate_func=linear)

        v2 = view_caption("2. Cân bằng giữa độ chính xác, bước nhảy h và độ ổn định số!", color=GOLD, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.7)
        self.play(t_tr.animate.set_value(5.2), run_time=6.2, rate_func=linear)

        n1 = Text("Trái tim của thư viện torchdiffeq và diffrax trong AI khoa học!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.2*t), lambda t: math.exp(-0.8*t), lambda t: math.sin(t)],
            ["Sai số O(h)", "Sai số O(h⁴)", "Ổn định số"],
            [CORAL, MINT, GOLD], phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)
