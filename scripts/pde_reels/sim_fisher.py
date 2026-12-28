"""07. Fisher-KPP Reaction-Diffusion Equation — 2D RK2 solver of expanding & merging colonies."""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from common import (
    BG_PAPER, CMAP_FISHER, FONT_MONO, FONT_SANS, HAIRLINE,
    INK, INK_MUTED, TEAL, FPS,
    FFmpegPipe, create_editorial_figure, style_companion_ax,
)


def _laplacian_neumann(u: np.ndarray, dx: float) -> np.ndarray:
    u_pad = np.pad(u, 1, mode="edge")
    return (
        u_pad[:-2, 1:-1] + u_pad[2:, 1:-1]
        + u_pad[1:-1, :-2] + u_pad[1:-1, 2:]
        - 4.0 * u
    ) / (dx * dx)


def render(out_path: str, duration: float = 7.0) -> None:
    n_frames = int(round(duration * FPS))
    N = 180
    x = np.linspace(0.0, 1.0, N)
    y = np.linspace(0.0, 1.0, N)
    X, Y = np.meshgrid(x, y)
    dx = x[1] - x[0]

    # Fisher-KPP parameters: wave speed c* = 2 * sqrt(D * r)
    D = 0.00055
    r = 3.2
    dt = 0.16 * (dx * dx) / D  # well inside explicit stability limit
    T_total = 4.6
    n_steps = int(round(T_total / dt))
    sample_steps = np.linspace(0, n_steps, n_frames, dtype=int)

    # Initial condition: 4 small seed colonies
    seeds = [
        (0.28, 0.66, 0.024, 0.85),
        (0.70, 0.62, 0.020, 0.75),
        (0.42, 0.30, 0.022, 0.80),
        (0.78, 0.25, 0.018, 0.65),
    ]
    u = np.zeros((N, N), dtype=np.float64)
    for sx, sy, rad, amp in seeds:
        u = np.maximum(u, amp * np.exp(-((X - sx) ** 2 + (Y - sy) ** 2) / (2 * rad ** 2)))

    fields = []
    cov_curve = np.zeros(n_frames)
    t_vals = np.zeros(n_frames)

    snap_idx = 0
    for step in range(n_steps + 1):
        while snap_idx < n_frames and sample_steps[snap_idx] == step:
            fields.append(u.copy())
            cov_curve[snap_idx] = 100.0 * float(np.mean(u))
            t_vals[snap_idx] = step * dt
            snap_idx += 1
        if step < n_steps:
            # RK2 (Heun) step
            f1 = D * _laplacian_neumann(u, dx) + r * u * (1.0 - u)
            u_pred = np.clip(u + dt * f1, 0.0, 1.0)
            f2 = D * _laplacian_neumann(u_pred, dx) + r * u_pred * (1.0 - u_pred)
            u = np.clip(u + 0.5 * dt * (f1 + f2), 0.0, 1.0)

    fig = create_editorial_figure(
        kicker="PARTIAL DIFFERENTIAL EQUATIONS  ·  07 / 07",
        title="Fisher–KPP Equation",
        subtitle="Logistic growth and diffusion drive traveling invasion fronts",
        equation=r"$\frac{\partial u}{\partial t} = D \nabla^2 u + r\,u(1 - u)$",
        eq_fontsize=15.5,
    )

    ax = fig.add_axes([0.08, 0.275, 0.84, 0.472])
    ax.set_facecolor(BG_PAPER)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_color(HAIRLINE)
        sp.set_linewidth(1.1)

    im = ax.imshow(
        fields[0], origin="lower", extent=[0, 1, 0, 1],
        cmap=CMAP_FISHER, vmin=0.0, vmax=1.0, interpolation="bilinear",
    )

    cax = fig.add_axes([0.16, 0.244, 0.68, 0.013])
    cb = fig.colorbar(im, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor(HAIRLINE)
    cb.outline.set_linewidth(0.8)
    cb.set_ticks([0.0, 0.5, 1.0])
    cb.set_ticklabels(["u = 0 (empty)", "active front", "u = 1 (saturated)"])
    cb.ax.tick_params(labelsize=7.3, colors=INK_MUTED, length=2, pad=2)

    # Companion plot: Domain coverage %
    ax2 = fig.add_axes([0.12, 0.075, 0.80, 0.122])
    style_companion_ax(ax2, title=r"Domain saturation  $\bar{u}(t)$", ylabel="coverage %")
    ax2.set_xlim(0.0, t_vals[-1])
    ax2.set_ylim(0.0, 106.0)
    ax2.set_xlabel("time t", fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED, labelpad=2)
    ax2.axhline(100.0, color=INK_MUTED, linestyle="--", linewidth=0.9, alpha=0.65)
    ax2.plot(t_vals, cov_curve, color=HAIRLINE, linewidth=1.2)
    line_cov, = ax2.plot([], [], color=TEAL, linewidth=2.1)
    dot_cov, = ax2.plot([], [], "o", color=TEAL, markersize=5.2, zorder=5)

    readout = fig.text(
        0.92, 0.205, "", ha="right", va="bottom",
        fontsize=8.2, fontfamily=FONT_MONO, color=INK,
    )

    contours = []
    with FFmpegPipe(out_path) as pipe:
        for i in range(n_frames):
            u_i = fields[i]
            im.set_data(u_i)

            for c in contours:
                c.remove()
            contours.clear()
            if float(np.min(u_i)) < 0.5 < float(np.max(u_i)):
                cs = ax.contour(X, Y, u_i, levels=[0.5], colors="#181A20", linewidths=0.85, alpha=0.55)
                contours.append(cs)

            line_cov.set_data(t_vals[:i + 1], cov_curve[:i + 1])
            dot_cov.set_data([t_vals[i]], [cov_curve[i]])
            readout.set_text(f"t = {t_vals[i]:4.2f}   coverage = {cov_curve[i]:5.1f}%")
            pipe.write_figure(fig)

    plt.close(fig)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "fisher-reaction-diffusion.mp4")
