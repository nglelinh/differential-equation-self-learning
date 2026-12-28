"""06. Cauchy's Elasticity Equation — 3D cantilever beam modal elastodynamics colored by bending stress."""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.cm import ScalarMappable
from matplotlib.colors import Normalize

from common import (
    BG_PAPER, CMAP_DIV, COBALT, CRIMSON, FONT_MONO, FONT_SANS,
    HAIRLINE, INK, INK_MUTED, FPS,
    FFmpegPipe, create_editorial_figure, style_companion_ax,
)


def _cantilever_mode(x: np.ndarray, beta: float) -> tuple[np.ndarray, np.ndarray]:
    """Return normalized mode shape phi(x) and second derivative phi''(x) on [0, 1]."""
    bx = beta * x
    sigma = (np.sinh(beta) - np.sin(beta)) / (np.cosh(beta) + np.cos(beta))
    phi = (np.cosh(bx) - np.cos(bx)) - sigma * (np.sinh(bx) - np.sin(bx))
    # Second derivative d2phi/dx2 = beta^2 * [(cosh+cos) - sigma*(sinh+sin)]
    d2phi = (beta ** 2) * ((np.cosh(bx) + np.cos(bx)) - sigma * (np.sinh(bx) + np.sin(bx)))
    # Normalize so phi(1) = 2.0 -> divide by phi(-1)
    scale = float(phi[-1])
    return phi / scale, d2phi / scale


def render(out_path: str, duration: float = 7.0) -> None:
    n_frames = int(round(duration * FPS))
    Nx = 60
    x = np.linspace(0.0, 1.0, Nx)

    # First 3 exact clamped-free cantilever eigenvalues (beta_n * L)
    betas = np.array([1.87510407, 4.69409113, 7.85475744])
    modes = []
    d2modes = []
    for b in betas:
        phi, d2phi = _cantilever_mode(x, b)
        modes.append(phi)
        d2modes.append(d2phi)
    modes = np.array(modes)      # (3, Nx)
    d2modes = np.array(d2modes)  # (3, Nx)

    # Natural frequencies omega_n proportional to beta_n^2
    omega1 = 2.0 * np.pi * 1.18  # ~1.18 Hz fundamental ring-down
    omegas = omega1 * (betas / betas[0]) ** 2
    zetas = np.array([0.045, 0.08, 0.14])

    # Integrate modal ODEs with RK4: load ramps smoothly downward for 1.35s then releases sharply
    t_release = 1.35
    dt = 0.002
    n_steps = int(round(duration / dt))
    sample_steps = np.linspace(0, n_steps, n_frames, dtype=int)

    def tip_force(t: float) -> float:
        if t < 0.95:
            s = t / 0.95
            return -1.0 * (3 * s * s - 2 * s * s * s)
        elif t < t_release:
            return -1.0
        elif t < t_release + 0.04:
            s = (t - t_release) / 0.04
            return -1.0 * (1.0 - s)
        return 0.0

    # Modal generalized force: since phi_n(1) = 1.0, static modal stiffness k_n = omega_n^2
    # Scale force so static tip deflection is -0.34
    q = np.zeros(3)
    qd = np.zeros(3)
    F_scale = 0.31 * (omega1 ** 2)

    def rhs(t: float, q_v: np.ndarray, qd_v: np.ndarray):
        f_tip = tip_force(t) * F_scale
        # Modal mass M_n = int_0^1 phi_n^2 dx (approx 0.25 for phi(1)=1)
        # Since all modes have same M_n = 0.25, force per unit modal mass is identical
        qdd = f_tip - 2.0 * zetas * omegas * qd_v - (omegas ** 2) * q_v
        return qd_v, qdd

    w_hist = np.zeros((n_frames, Nx))
    curv_hist = np.zeros((n_frames, Nx))
    force_hist = np.zeros(n_frames)
    t_vals = np.zeros(n_frames)

    snap_idx = 0
    for step in range(n_steps + 1):
        t = step * dt
        while snap_idx < n_frames and sample_steps[snap_idx] == step:
            w_hist[snap_idx] = q @ modes
            curv_hist[snap_idx] = q @ d2modes
            force_hist[snap_idx] = tip_force(t)
            t_vals[snap_idx] = t
            snap_idx += 1
        if step < n_steps:
            k1_q, k1_v = rhs(t, q, qd)
            k2_q, k2_v = rhs(t + 0.5 * dt, q + 0.5 * dt * k1_q, qd + 0.5 * dt * k1_v)
            k3_q, k3_v = rhs(t + 0.5 * dt, q + 0.5 * dt * k2_q, qd + 0.5 * dt * k2_v)
            k4_q, k4_v = rhs(t + dt, q + dt * k3_q, qd + dt * k3_v)
            q += (dt / 6.0) * (k1_q + 2 * k2_q + 2 * k3_q + k4_q)
            qd += (dt / 6.0) * (k1_v + 2 * k2_v + 2 * k3_v + k4_v)

    max_curv = float(np.max(np.abs(curv_hist))) + 1e-9

    fig = create_editorial_figure(
        kicker="PARTIAL DIFFERENTIAL EQUATIONS  ·  06 / 07",
        title="Cauchy's Elasticity Equation",
        subtitle="Internal bending stress pulls a deflected beam back into oscillation",
        equation=r"$\rho \frac{\partial^2 \mathbf{u}}{\partial t^2} = \nabla \cdot \boldsymbol{\sigma}$",
        eq_fontsize=16.0,
    )

    ax3d = fig.add_axes([0.02, 0.30, 0.96, 0.47], projection="3d")
    ax3d.set_facecolor(BG_PAPER)
    ax3d.view_init(elev=17, azim=-68)
    ax3d.set_xlim(-0.08, 1.10)
    ax3d.set_ylim(-0.24, 0.24)
    ax3d.set_zlim(-0.46, 0.46)
    ax3d.set_box_aspect((1.75, 0.60, 1.05))
    ax3d.axis("off")

    # Clamped left wall block
    wall_verts = [
        [(-0.06, -0.18, -0.32), (0.0, -0.18, -0.32), (0.0, -0.18, 0.32), (-0.06, -0.18, 0.32)],
        [(0.0, -0.18, -0.32), (0.0, 0.18, -0.32), (0.0, 0.18, 0.32), (0.0, -0.18, 0.32)],
        [(-0.06, -0.18, 0.32), (0.0, -0.18, 0.32), (0.0, 0.18, 0.32), (-0.06, 0.18, 0.32)],
    ]
    ax3d.add_collection3d(Poly3DCollection(wall_verts, facecolors="#3A3F4B", edgecolors=INK, linewidths=0.7, alpha=0.92))
    # Neutral equilibrium centerline
    ax3d.plot([0.0, 1.02], [0.0, 0.0], [0.0, 0.0], color=HAIRLINE, linestyle="--", linewidth=1.0)

    half_w = 0.095
    half_h = 0.048

    def build_beam_mesh(w: np.ndarray, curv: np.ndarray):
        verts = []
        colors = []
        # Bending stress sigma_xx = -E * z_local * w''(x)
        # Top surface (z_local = +half_h): when bent down (w'' < 0), top is in tension (+, red)
        # Bottom surface (z_local = -half_h): compression (-, blue)
        # Front face split into upper half (tension/top) and lower half (compression/bottom)
        for j in range(Nx - 1):
            x0, x1 = x[j], x[j + 1]
            z0, z1 = w[j], w[j + 1]
            c_mid = 0.5 * (curv[j] + curv[j + 1]) / max_curv
            s_top = np.clip(0.5 - 0.5 * c_mid, 0.0, 1.0)
            s_bot = np.clip(0.5 + 0.5 * c_mid, 0.0, 1.0)
            col_top = CMAP_DIV(s_top)
            col_bot = CMAP_DIV(s_bot)

            # Top face
            verts.append([
                (x0, -half_w, z0 + half_h), (x1, -half_w, z1 + half_h),
                (x1, half_w, z1 + half_h), (x0, half_w, z0 + half_h),
            ])
            colors.append(col_top)

            # Front upper half
            verts.append([
                (x0, -half_w, z0), (x1, -half_w, z1),
                (x1, -half_w, z1 + half_h), (x0, -half_w, z0 + half_h),
            ])
            colors.append(col_top)

            # Front lower half
            verts.append([
                (x0, -half_w, z0 - half_h), (x1, -half_w, z1 - half_h),
                (x1, -half_w, z1), (x0, -half_w, z0),
            ])
            colors.append(col_bot)

        # Tip end cap
        zt = w[-1]
        verts.append([
            (1.0, -half_w, zt - half_h), (1.0, half_w, zt - half_h),
            (1.0, half_w, zt + half_h), (1.0, -half_w, zt + half_h),
        ])
        colors.append("#E8E3D8")
        return verts, colors

    v0, c0 = build_beam_mesh(w_hist[0], curv_hist[0])
    beam_poly = Poly3DCollection(v0, facecolors=c0, edgecolors="#181A20", linewidths=0.18, alpha=0.96)
    ax3d.add_collection3d(beam_poly)

    # Load arrow at tip (visible while load is applied)
    arrow_shaft, = ax3d.plot([], [], [], color=CRIMSON, linewidth=2.8, zorder=12)
    arrow_head, = ax3d.plot([], [], [], "v", color=CRIMSON, markersize=9, zorder=12)
    load_label = ax3d.text(1.0, 0.0, 0.28, "", ha="center", va="bottom",
                           fontsize=8.5, fontweight="bold", fontfamily=FONT_SANS, color=CRIMSON)

    # Stress legend colorbar
    cax = fig.add_axes([0.16, 0.282, 0.68, 0.013])
    sm = ScalarMappable(norm=Normalize(vmin=-1.0, vmax=1.0), cmap=CMAP_DIV)
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor(HAIRLINE)
    cb.outline.set_linewidth(0.8)
    cb.set_ticks([-1.0, 0.0, 1.0])
    cb.set_ticklabels(["compression (-σ)", "neutral axis", "tension (+σ)"])
    cb.ax.tick_params(labelsize=7.3, colors=INK_MUTED, length=2, pad=2)

    # Companion plot: Tip deflection w(L, t)
    ax2 = fig.add_axes([0.12, 0.075, 0.80, 0.145])
    style_companion_ax(ax2, title="Free-tip deflection  w(L, t)", ylabel="w(L, t)")
    ax2.set_xlim(0.0, duration)
    ax2.set_ylim(-0.42, 0.42)
    ax2.set_xlabel("time (s)", fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED, labelpad=2)
    ax2.axhline(0.0, color=HAIRLINE, linewidth=0.9)
    ax2.axvline(t_release, color=INK_MUTED, linestyle=":", linewidth=0.95, alpha=0.8)
    ax2.text(t_release + 0.08, 0.31, "release", fontsize=7.2, fontfamily=FONT_MONO, color=INK_MUTED)
    tip_w = w_hist[:, -1]
    ax2.plot(t_vals, tip_w, color=HAIRLINE, linewidth=1.1)
    line_tip, = ax2.plot([], [], color=COBALT, linewidth=2.0)
    dot_tip, = ax2.plot([], [], "o", color=COBALT, markersize=5.2, zorder=5)

    readout = fig.text(
        0.92, 0.230, "", ha="right", va="bottom",
        fontsize=8.2, fontfamily=FONT_MONO, color=INK,
    )

    with FFmpegPipe(out_path) as pipe:
        for i in range(n_frames):
            verts, cols = build_beam_mesh(w_hist[i], curv_hist[i])
            beam_poly.set_verts(verts)
            beam_poly.set_facecolor(cols)

            f_mag = abs(force_hist[i])
            if f_mag > 0.05:
                zt = w_hist[i, -1]
                z_top = zt + half_h + 0.04 + 0.20 * f_mag
                z_bot = zt + half_h + 0.03
                arrow_shaft.set_data_3d([0.99, 0.99], [0.0, 0.0], [z_top, z_bot])
                arrow_head.set_data_3d([0.99], [0.0], [z_bot])
                load_label.set_position((0.99, 0.0))
                load_label.set_3d_properties(z_top + 0.03, "z")
                load_label.set_text("Load F")
            else:
                arrow_shaft.set_data_3d([], [], [])
                arrow_head.set_data_3d([], [], [])
                load_label.set_text("")

            line_tip.set_data(t_vals[:i + 1], tip_w[:i + 1])
            dot_tip.set_data([t_vals[i]], [tip_w[i]])
            phase = "loading" if f_mag > 0.05 else "oscillating"
            readout.set_text(f"t = {t_vals[i]:4.2f}s   w(L) = {tip_w[i]:+.2f}   [{phase}]")
            pipe.write_figure(fig)

    plt.close(fig)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "cauchy-elasticity.mp4")
