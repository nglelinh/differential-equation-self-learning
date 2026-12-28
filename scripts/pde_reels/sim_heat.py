"""01. Fourier's Heat Equation — 2D exact DCT numerical diffusion of two hot spots."""
from __future__ import annotations

import numpy as np
from scipy.fft import dctn, idctn
import matplotlib.pyplot as plt

from common import (
    BG_CARD, BG_PAPER, CMAP_HEAT, CRIMSON, FONT_MONO, FONT_SANS,
    HAIRLINE, INK, INK_MUTED, FPS,
    FFmpegPipe, create_editorial_figure, style_companion_ax,
)


def render(out_path: str, duration: float = 7.0) -> None:
    n_frames = int(round(duration * FPS))
    N = 180
    x = np.linspace(0.0, 1.0, N)
    y = np.linspace(0.0, 1.0, N)
    X, Y = np.meshgrid(x, y)

    # Initial condition: two distinct circular hot spots
    u0 = (
        1.00 * np.exp(-((X - 0.34) ** 2 + (Y - 0.58) ** 2) / (2 * 0.072 ** 2))
        + 0.85 * np.exp(-((X - 0.68) ** 2 + (Y - 0.38) ** 2) / (2 * 0.062 ** 2))
    )
    u_mean = float(np.mean(u0))

    # 2D DCT-II spectral eigenvalues for Neumann (insulated) BCs on [0, 1]^2
    u0_hat = dctn(u0, type=2, norm="ortho")
    k = np.arange(N) * np.pi
    KX, KY = np.meshgrid(k, k)
    lam = KX ** 2 + KY ** 2
    alpha = 0.012

    # Smooth nonlinear time mapping so early sharp diffusion and late merging both read clearly
    t_vals = np.linspace(0.0, 1.0, n_frames) ** 1.35 * 1.45

    # Precompute peak temperature trajectory
    max_curve = np.empty(n_frames)
    fields = []
    for i, t in enumerate(t_vals):
        u_t = idctn(u0_hat * np.exp(-alpha * lam * t), type=2, norm="ortho")
        fields.append(u_t)
        max_curve[i] = float(np.max(u_t))

    fig = create_editorial_figure(
        kicker="PARTIAL DIFFERENTIAL EQUATIONS  ·  01 / 07",
        title="Fourier's Heat Equation",
        subtitle="Local curvature drives heat from hot peaks toward equilibrium",
        equation=r"$\frac{\partial u}{\partial t} = \alpha \nabla^2 u$",
        eq_fontsize=16.0,
    )

    # Main square 2D thermal canvas (centered in y = 0.25..0.77)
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
        cmap=CMAP_HEAT, vmin=0.0, vmax=1.0, interpolation="bilinear",
    )

    # Subtle colorbar inside right margin of main frame or below main frame
    cax = fig.add_axes([0.16, 0.244, 0.68, 0.013])
    cb = fig.colorbar(im, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor(HAIRLINE)
    cb.outline.set_linewidth(0.8)
    cb.set_ticks([0.0, 0.5, 1.0])
    cb.set_ticklabels(["0.0 (cool)", "0.5", "1.0 (hot)"])
    cb.ax.tick_params(labelsize=7.5, colors=INK_MUTED, length=2, pad=2)

    # Companion plot: Peak temperature decay
    ax2 = fig.add_axes([0.12, 0.075, 0.80, 0.122])
    style_companion_ax(ax2, title="Peak temperature decay", ylabel="max u(t)")
    ax2.set_xlim(0.0, t_vals[-1])
    ax2.set_ylim(0.0, 1.08)
    ax2.set_xlabel("time t", fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED, labelpad=2)
    ax2.axhline(u_mean, color=INK_MUTED, linestyle="--", linewidth=0.9, alpha=0.7)
    ax2.text(t_vals[-1] * 0.98, u_mean + 0.05, f"equilibrium mean = {u_mean:.2f}",
             ha="right", va="bottom", fontsize=7.2, fontfamily=FONT_MONO, color=INK_MUTED)
    ax2.plot(t_vals, max_curve, color=HAIRLINE, linewidth=1.2)
    line_prog, = ax2.plot([], [], color=CRIMSON, linewidth=2.0)
    dot_prog, = ax2.plot([], [], "o", color=CRIMSON, markersize=5.5, zorder=5)

    readout = fig.text(
        0.92, 0.205, "", ha="right", va="bottom",
        fontsize=8.2, fontfamily=FONT_MONO, color=INK,
    )

    contours = []
    with FFmpegPipe(out_path) as pipe:
        for i in range(n_frames):
            u = fields[i]
            im.set_data(u)

            for c in contours:
                c.remove()
            contours.clear()

            levels = [0.12, 0.24, 0.40, 0.60, 0.80]
            active_levels = [lv for lv in levels if lv < max_curve[i] - 0.02]
            if active_levels:
                cs = ax.contour(
                    X, Y, u, levels=active_levels,
                    colors="#181A20", linewidths=0.75, alpha=0.45,
                )
                contours.append(cs)

            line_prog.set_data(t_vals[:i + 1], max_curve[:i + 1])
            dot_prog.set_data([t_vals[i]], [max_curve[i]])
            readout.set_text(f"t = {t_vals[i]:4.2f}   max u = {max_curve[i]:.2f}")
            pipe.write_figure(fig)

    plt.close(fig)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "fourier-heat.mp4")
