"""03. Maxwell's Equations — 2D TMz FDTD Yee solver with oscillating charge & absorbing boundary."""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from common import (
    BG_PAPER, CMAP_DIV, COBALT, CRIMSON, FONT_MONO, FONT_SANS,
    HAIRLINE, INK, INK_MUTED, FPS,
    FFmpegPipe, create_editorial_figure, style_companion_ax,
)


def render(out_path: str, duration: float = 7.0) -> None:
    n_frames = int(round(duration * FPS))
    N = 220
    cx = cy = N // 2
    # Courant number S = c dt / dx = 0.5 (stable for 2D FDTD since S <= 1/sqrt(2))
    S = 0.5
    steps_per_frame = 2

    # Smooth quadratic absorbing sponge boundary (margin = 28 cells)
    margin = 28
    idx = np.arange(N)
    dist_edge = np.minimum(idx, N - 1 - idx)
    sigma_1d = np.where(dist_edge < margin, ((margin - dist_edge) / margin) ** 2, 0.0)
    sigma_2d = np.maximum(sigma_1d[:, None], sigma_1d[None, :])
    damp = np.exp(-0.22 * sigma_2d)

    Ez = np.zeros((N, N), dtype=np.float64)
    Hx = np.zeros((N, N), dtype=np.float64)
    Hy = np.zeros((N, N), dtype=np.float64)

    # Smooth Gaussian source footprint for clean circular wavefronts
    Y, X = np.mgrid[0:N, 0:N]
    src_mask = np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (2 * 2.2 ** 2))

    # Subsample grid for magnetic field B=(Hx, Hy) arrows
    q_step = 18
    q_slice = slice(margin + 6, N - margin - 6, q_step)
    QX, QY = X[q_slice, q_slice], Y[q_slice, q_slice]
    r_q = np.hypot(QX - cx, QY - cy)
    q_valid = r_q > 12.0

    # Radial slice for bottom companion plot
    r_idx = np.arange(0, cx - margin)
    r_norm = r_idx / float(len(r_idx) - 1)

    fig = create_editorial_figure(
        kicker="PARTIAL DIFFERENTIAL EQUATIONS  ·  03 / 07",
        title="Maxwell's Equations",
        subtitle="Coupled electric and magnetic curls radiate light outward",
        equation=r"$\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}, \quad \nabla \times \mathbf{B} = \mu_0 \varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}$",
        eq_fontsize=12.8,
    )

    ax = fig.add_axes([0.08, 0.275, 0.84, 0.472])
    ax.set_facecolor(BG_PAPER)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_color(HAIRLINE)
        sp.set_linewidth(1.1)

    # Crop out outer absorbing sponge so frame shows clean radiating region
    crop = slice(margin, N - margin)
    im = ax.imshow(
        Ez[crop, crop], origin="lower",
        extent=[margin, N - margin, margin, N - margin],
        cmap=CMAP_DIV, vmin=-0.55, vmax=0.55, interpolation="bilinear",
    )

    # Magnetic field arrows (circulating B around E_z)
    quiv = ax.quiver(
        QX[q_valid], QY[q_valid],
        np.zeros_like(QX[q_valid], dtype=float),
        np.zeros_like(QY[q_valid], dtype=float),
        color=INK, alpha=0.45, scale=4.2, width=0.0038, headwidth=3.6, headlength=4.2,
    )

    # Central oscillating positive charge marker
    charge_ring = plt.Circle((cx, cy), 6.2, facecolor=CRIMSON, edgecolor="#F7F4EC", linewidth=1.6, zorder=10)
    ax.add_patch(charge_ring)
    ax.text(cx, cy - 0.3, "+", ha="center", va="center", color="#F7F4EC",
            fontsize=11.5, fontweight="bold", fontfamily=FONT_SANS, zorder=11)

    # Colorbar
    cax = fig.add_axes([0.16, 0.244, 0.68, 0.013])
    cb = fig.colorbar(im, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor(HAIRLINE)
    cb.outline.set_linewidth(0.8)
    cb.set_ticks([-0.55, 0.0, 0.55])
    cb.set_ticklabels(["-E_z", "0", "+E_z"])
    cb.ax.tick_params(labelsize=7.5, colors=INK_MUTED, length=2, pad=2)

    # Companion plot: Radial electric field profile E_z(r, t)
    ax2 = fig.add_axes([0.12, 0.075, 0.80, 0.122])
    style_companion_ax(ax2, title="Radial wave profile  E_z(r, t)", ylabel="E_z")
    ax2.set_xlim(0.0, 1.0)
    ax2.set_ylim(-0.75, 0.75)
    ax2.set_xlabel("normalized radius r / R", fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED, labelpad=2)
    ax2.axhline(0.0, color=HAIRLINE, linewidth=0.9)
    line_r, = ax2.plot(r_norm, np.zeros_like(r_norm), color=CRIMSON, linewidth=1.9)
    fill_pos = [None]
    fill_neg = [None]

    readout = fig.text(
        0.92, 0.205, "", ha="right", va="bottom",
        fontsize=8.2, fontfamily=FONT_MONO, color=INK,
    )

    step = 0
    omega = 2.0 * np.pi / 26.0
    with FFmpegPipe(out_path) as pipe:
        for i in range(n_frames):
            for _ in range(steps_per_frame):
                # Update H (magnetic field) from curl of E
                Hx[:-1, :] -= S * (Ez[1:, :] - Ez[:-1, :])
                Hy[:, :-1] += S * (Ez[:, 1:] - Ez[:, :-1])
                Hx *= damp
                Hy *= damp

                # Update E (electric field) from curl of H
                Ez[1:, 1:] += S * ((Hy[1:, 1:] - Hy[1:, :-1]) - (Hx[1:, 1:] - Hx[:-1, 1:]))
                # Smooth ramp-up harmonic source
                env = min(1.0, step / 18.0)
                Ez += 0.36 * env * np.sin(omega * step) * src_mask
                Ez *= damp
                step += 1

            im.set_data(Ez[crop, crop])
            # Update quiver
            u_b = Hx[q_slice, q_slice][q_valid]
            v_b = Hy[q_slice, q_slice][q_valid]
            quiv.set_UVC(u_b, v_b)

            # Subtle pulse on central charge
            pulse = 1.0 + 0.14 * np.sin(omega * step)
            charge_ring.set_radius(6.0 * pulse)

            prof = Ez[cy, cx:cx + len(r_idx)]
            line_r.set_ydata(prof)
            if fill_pos[0] is not None:
                fill_pos[0].remove()
                fill_neg[0].remove()
            fill_pos[0] = ax2.fill_between(r_norm, 0, np.maximum(prof, 0), color=CRIMSON, alpha=0.18)
            fill_neg[0] = ax2.fill_between(r_norm, 0, np.minimum(prof, 0), color=COBALT, alpha=0.18)

            energy = float(np.mean(Ez[crop, crop] ** 2 + Hx[crop, crop] ** 2 + Hy[crop, crop] ** 2))
            readout.set_text(f"ct/dx = {step * S:5.1f}   <u_EM> = {energy:.3f}")
            pipe.write_figure(fig)

    plt.close(fig)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "maxwell-equations.mp4")
