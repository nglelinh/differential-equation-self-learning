"""04. Schrödinger Equation — 1D split-step Fourier solver with 3D complex helix + |psi|^2."""
from __future__ import annotations

import numpy as np
from scipy.fft import fft, ifft, fftfreq
import matplotlib.pyplot as plt

from common import (
    AMBER, BG_PAPER, FONT_MONO, FONT_SANS, GOLD, HAIRLINE,
    INDIGO, INK, INK_MUTED, VIOLET, FPS,
    FFmpegPipe, create_editorial_figure, style_companion_ax,
)


def render(out_path: str, duration: float = 7.0) -> None:
    n_frames = int(round(duration * FPS))
    N = 512
    L = 24.0
    x = np.linspace(-L / 2, L / 2, N, endpoint=False)
    dx = x[1] - x[0]

    # Free Gaussian wave packet: hbar = 1, m = 1
    x0 = -6.2
    sigma0 = 1.05
    k0 = 3.2
    psi0 = (1.0 / (np.pi * sigma0 ** 2) ** 0.25) * np.exp(
        -((x - x0) ** 2) / (2 * sigma0 ** 2) + 1j * k0 * (x - x0)
    )
    psi0 /= np.sqrt(np.sum(np.abs(psi0) ** 2) * dx)

    k = 2.0 * np.pi * fftfreq(N, d=dx)
    psi0_hat = fft(psi0)
    t_vals = np.linspace(0.0, 3.85, n_frames)

    psis = np.zeros((n_frames, N), dtype=np.complex128)
    for i, t in enumerate(t_vals):
        # Exact free-particle Fourier propagator exp(-i * k^2 * t / 2)
        psis[i] = ifft(psi0_hat * np.exp(-0.5j * (k ** 2) * t))

    prob0 = np.abs(psi0) ** 2
    max_amp = float(np.max(np.abs(psi0)))

    fig = create_editorial_figure(
        kicker="PARTIAL DIFFERENTIAL EQUATIONS  ·  04 / 07",
        title="Schrödinger's Equation",
        subtitle="A complex wave packet rotates in phase and spreads in space",
        equation=r"$i\hbar \frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m} \frac{\partial^2 \psi}{\partial x^2}$",
        eq_fontsize=15.5,
    )

    # 3D complex helical wave packet: (x, Re psi, Im psi)
    ax3d = fig.add_axes([0.01, 0.30, 0.98, 0.475], projection="3d")
    ax3d.set_facecolor(BG_PAPER)
    ax3d.view_init(elev=20, azim=-62)
    ax3d.set_xlim(-10.5, 10.5)
    ax3d.set_ylim(-max_amp * 1.15, max_amp * 1.15)
    ax3d.set_zlim(-max_amp * 1.15, max_amp * 1.15)
    ax3d.set_box_aspect((1.95, 0.85, 0.85))
    ax3d.axis("off")

    # Central x-axis wire + subtle Re/Im axis indicators
    ax3d.plot([-10.2, 10.2], [0, 0], [0, 0], color=HAIRLINE, linewidth=1.1, linestyle="--")
    ax3d.text(10.5, 0, 0, "x", fontsize=9, fontfamily=FONT_MONO, color=INK_MUTED)
    ax3d.plot([-10.2, -10.2], [0, max_amp * 0.9], [0, 0], color=INDIGO, linewidth=1.1, alpha=0.65)
    ax3d.plot([-10.2, -10.2], [0, 0], [0, max_amp * 0.9], color=AMBER, linewidth=1.1, alpha=0.65)
    ax3d.text(-10.2, max_amp * 1.05, 0, "Re ψ", fontsize=7.8, fontfamily=FONT_SANS, color=INDIGO, ha="center")
    ax3d.text(-10.2, 0, max_amp * 1.05, "Im ψ", fontsize=7.8, fontfamily=FONT_SANS, color=AMBER, ha="center")

    # Visible x mask
    vis = (x >= -10.2) & (x <= 10.2)
    xv = x[vis]
    helix_line, = ax3d.plot([], [], [], color=INDIGO, linewidth=2.2)
    proj_re, = ax3d.plot([], [], [], color=VIOLET, linewidth=0.9, alpha=0.30)
    proj_im, = ax3d.plot([], [], [], color=AMBER, linewidth=0.9, alpha=0.30)
    env_top, = ax3d.plot([], [], [], color=GOLD, linewidth=1.1, alpha=0.65, linestyle=":")
    env_bot, = ax3d.plot([], [], [], color=GOLD, linewidth=1.1, alpha=0.65, linestyle=":")

    # Gaussian envelope rings
    theta = np.linspace(0, 2 * np.pi, 40)
    cos_t, sin_t = np.cos(theta), np.sin(theta)
    n_rings = 9
    ring_lines = [
        ax3d.plot([], [], [], color=GOLD, linewidth=0.95, alpha=0.55)[0]
        for _ in range(n_rings)
    ]

    # Companion plot: Probability density |psi(x, t)|^2
    ax2 = fig.add_axes([0.12, 0.075, 0.80, 0.165])
    style_companion_ax(ax2, title=r"Probability density  $|\psi(x, t)|^2$", ylabel=r"$|\psi|^2$")
    ax2.set_xlim(-10.2, 10.2)
    ax2.set_ylim(0.0, float(np.max(prob0)) * 1.18)
    ax2.set_xlabel("position x", fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED, labelpad=2)
    ax2.plot(xv, prob0[vis], color=HAIRLINE, linestyle="--", linewidth=1.1, label="t = 0")
    prob_line, = ax2.plot(xv, prob0[vis], color=INDIGO, linewidth=2.0)
    prob_fill = [None]

    readout = fig.text(
        0.92, 0.250, "", ha="right", va="bottom",
        fontsize=8.6, color=INK,
    )

    with FFmpegPipe(out_path) as pipe:
        for i in range(n_frames):
            psi_v = psis[i, vis]
            re_v = np.real(psi_v)
            im_v = np.imag(psi_v)
            amp_v = np.abs(psi_v)
            prob_v = amp_v ** 2

            helix_line.set_data_3d(xv, re_v, im_v)
            proj_re.set_data_3d(xv, re_v, np.full_like(xv, -max_amp * 1.05))
            proj_im.set_data_3d(xv, np.full_like(xv, max_amp * 1.05), im_v)
            env_top.set_data_3d(xv, np.zeros_like(xv), amp_v)
            env_bot.set_data_3d(xv, np.zeros_like(xv), -amp_v)

            # Place envelope rings around current packet center
            x_mean = float(np.sum(x * (np.abs(psis[i]) ** 2)) * dx)
            sigma_t = float(np.sqrt(np.sum(((x - x_mean) ** 2) * (np.abs(psis[i]) ** 2)) * dx))
            ring_xs = np.linspace(x_mean - 2.0 * sigma_t, x_mean + 2.0 * sigma_t, n_rings)
            for r_line, rx in zip(ring_lines, ring_xs):
                if -10.0 <= rx <= 10.0:
                    amp_r = float(np.interp(rx, xv, amp_v))
                    r_line.set_data_3d(np.full_like(theta, rx), amp_r * cos_t, amp_r * sin_t)
                else:
                    r_line.set_data_3d([], [], [])

            prob_line.set_ydata(prob_v)
            if prob_fill[0] is not None:
                prob_fill[0].remove()
            prob_fill[0] = ax2.fill_between(xv, 0.0, prob_v, color=INDIGO, alpha=0.16)

            norm = float(np.sum(np.abs(psis[i]) ** 2) * dx)
            readout.set_text(rf"$t = {t_vals[i]:.2f},\ \ \sigma(t) = {sigma_t:.2f},\ \ \int|\psi|^2 dx = {norm:.3f}$")
            pipe.write_figure(fig)

    plt.close(fig)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "schrodinger-equation.mp4")
