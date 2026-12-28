"""02. d'Alembert's Wave Equation — 1D leapfrog FD solver with 3D wave ribbon + spacetime diagram."""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from common import (
    BG_PAPER, CMAP_DIV, COBALT, CRIMSON, FONT_MONO, FONT_SANS,
    HAIRLINE, INK, INK_MUTED, FPS,
    FFmpegPipe, create_editorial_figure, style_companion_ax,
)


def render(out_path: str, duration: float = 7.0) -> None:
    n_frames = int(round(duration * FPS))
    Nx = 260
    x = np.linspace(0.0, 1.0, Nx)
    dx = x[1] - x[0]
    c = 1.0
    cfl = 0.5
    dt = cfl * dx / c

    # Run for T = 2.0 (one full period: split, reflect with inversion, collide inverted, reflect, reconstruct)
    T_total = 2.05
    n_steps = int(round(T_total / dt))
    sample_steps = np.linspace(0, n_steps, n_frames, dtype=int)

    # Initial Gaussian pluck at center, zero velocity
    sigma = 0.055
    u_prev = np.exp(-((x - 0.5) ** 2) / (2 * sigma ** 2))
    u_prev[0] = u_prev[-1] = 0.0
    # First step via Taylor expansion (u_t = 0)
    u_curr = u_prev.copy()
    u_curr[1:-1] = u_prev[1:-1] + 0.5 * (cfl ** 2) * (u_prev[2:] - 2 * u_prev[1:-1] + u_prev[:-2])
    u_curr[0] = u_curr[-1] = 0.0

    snapshots = np.zeros((n_frames, Nx))
    t_vals = np.zeros(n_frames)
    snap_idx = 0
    if sample_steps[0] == 0:
        snapshots[0] = u_prev
        t_vals[0] = 0.0
        snap_idx = 1

    for step in range(1, n_steps + 1):
        u_next = np.zeros_like(u_curr)
        u_next[1:-1] = (
            2.0 * u_curr[1:-1] - u_prev[1:-1]
            + (cfl ** 2) * (u_curr[2:] - 2.0 * u_curr[1:-1] + u_curr[:-2])
        )
        u_prev, u_curr = u_curr, u_next
        while snap_idx < n_frames and sample_steps[snap_idx] == step:
            snapshots[snap_idx] = u_curr
            t_vals[snap_idx] = step * dt
            snap_idx += 1

    fig = create_editorial_figure(
        kicker="PARTIAL DIFFERENTIAL EQUATIONS  ·  02 / 07",
        title="d'Alembert's Wave Equation",
        subtitle="A pluck splits into opposite waves that invert at fixed ends",
        equation=r"$\frac{\partial^2 u}{\partial t^2} = c^2 \frac{\partial^2 u}{\partial x^2}$",
        eq_fontsize=16.0,
    )

    # 3D perspective wave ribbon
    ax3d = fig.add_axes([0.02, 0.30, 0.96, 0.47], projection="3d")
    ax3d.set_facecolor(BG_PAPER)
    ax3d.view_init(elev=22, azim=-58)
    ax3d.set_xlim(0.0, 1.0)
    ax3d.set_ylim(-0.28, 0.28)
    ax3d.set_zlim(-1.15, 1.15)
    ax3d.set_box_aspect((1.75, 0.65, 1.05))
    ax3d.axis("off")

    # Subtle reference baseline and fixed end posts
    ax3d.plot([0, 1], [0, 0], [0, 0], color=HAIRLINE, linestyle="--", linewidth=1.0)
    for xe in (0.0, 1.0):
        ax3d.plot([xe, xe], [0, 0], [-0.85, 0.85], color=INK_MUTED, linewidth=1.4, alpha=0.6)
        ax3d.scatter([xe], [0], [0], color=INK, s=42, zorder=10)
    ax3d.text(0.0, 0.0, -1.04, "u(0,t)=0", ha="center", va="top",
              fontsize=8.0, fontfamily=FONT_MONO, color=INK_MUTED)
    ax3d.text(1.0, 0.0, -1.04, "u(L,t)=0", ha="center", va="top",
              fontsize=8.0, fontfamily=FONT_MONO, color=INK_MUTED)

    # Subsample x for crisp fast ribbon quads
    xs_idx = np.linspace(0, Nx - 1, 130, dtype=int)
    xs = x[xs_idx]
    ribbon_w = 0.14

    def build_ribbon(u_sub: np.ndarray):
        verts = []
        colors = []
        for j in range(len(xs) - 1):
            x0, x1 = xs[j], xs[j + 1]
            z0, z1 = u_sub[j], u_sub[j + 1]
            verts.append([
                (x0, -ribbon_w, z0),
                (x1, -ribbon_w, z1),
                (x1, ribbon_w, z1),
                (x0, ribbon_w, z0),
            ])
            val = 0.5 * (z0 + z1)
            norm_v = np.clip(0.5 + 0.5 * val, 0.0, 1.0)
            colors.append(CMAP_DIV(norm_v))
        return verts, colors

    verts0, colors0 = build_ribbon(snapshots[0, xs_idx])
    poly = Poly3DCollection(verts0, facecolors=colors0, edgecolors="none", alpha=0.92)
    ax3d.add_collection3d(poly)
    front_edge, = ax3d.plot(xs, np.full_like(xs, -ribbon_w), snapshots[0, xs_idx],
                            color=INK, linewidth=1.5, alpha=0.85)
    back_edge, = ax3d.plot(xs, np.full_like(xs, ribbon_w), snapshots[0, xs_idx],
                           color=INK, linewidth=0.8, alpha=0.45)

    # Companion plot: x-t spacetime diagram
    ax2 = fig.add_axes([0.12, 0.075, 0.80, 0.165])
    style_companion_ax(ax2, title="Spacetime characteristics  u(x, t)", ylabel="time t")
    ax2.set_xlabel("position x", fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED, labelpad=2)
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(0.0, T_total)

    st_buf = np.full((n_frames, Nx), np.nan)
    cmap_st = CMAP_DIV.copy()
    cmap_st.set_bad("#EFECE2")
    im_st = ax2.imshow(
        st_buf, origin="lower", aspect="auto",
        extent=[0.0, 1.0, 0.0, T_total],
        cmap=cmap_st, vmin=-1.0, vmax=1.0, interpolation="bilinear",
    )
    t_line = ax2.axhline(0.0, color=INK, linewidth=1.1, alpha=0.8)

    readout = fig.text(
        0.92, 0.252, "", ha="right", va="bottom",
        fontsize=8.2, fontfamily=FONT_MONO, color=INK,
    )

    with FFmpegPipe(out_path) as pipe:
        for i in range(n_frames):
            u_sub = snapshots[i, xs_idx]
            verts, colors = build_ribbon(u_sub)
            poly.set_verts(verts)
            poly.set_facecolor(colors)
            front_edge.set_data_3d(xs, np.full_like(xs, -ribbon_w), u_sub)
            back_edge.set_data_3d(xs, np.full_like(xs, ribbon_w), u_sub)

            st_buf[:i + 1] = snapshots[:i + 1]
            im_st.set_data(st_buf)
            t_line.set_ydata([t_vals[i], t_vals[i]])
            readout.set_text(f"t = {t_vals[i]:4.2f}   u(0.5,t) = {snapshots[i, Nx//2]:+.2f}")
            pipe.write_figure(fig)

    plt.close(fig)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "dalembert-wave.mp4")
