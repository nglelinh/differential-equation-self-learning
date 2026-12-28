"""05. Navier-Stokes Equations — 2D D2Q9 Lattice Boltzmann around a tilted NACA airfoil."""
from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

from common import (
    BG_PAPER, CMAP_VORT, COBALT, CRIMSON, FONT_MONO, FONT_SANS,
    HAIRLINE, INK, INK_MUTED, FPS,
    FFmpegPipe, create_editorial_figure, style_companion_ax,
)


def _naca0015_polygon(cx: float, cy: float, chord: float, aoa_deg: float, n_pts: int = 80) -> np.ndarray:
    t = 0.16
    beta = np.linspace(0.0, np.pi, n_pts)
    xc = 0.5 * (1.0 - np.cos(beta))
    yt = 5.0 * t * (
        0.2969 * np.sqrt(np.maximum(xc, 0.0))
        - 0.1260 * xc
        - 0.3516 * xc ** 2
        + 0.2843 * xc ** 3
        - 0.1036 * xc ** 4
    )
    xu = (xc - 0.35) * chord
    zu = yt * chord
    xl = (xc[::-1] - 0.35) * chord
    zl = -yt[::-1] * chord
    px = np.concatenate([xu, xl])
    py = np.concatenate([zu, zl])
    # Rotate by -aoa_deg (leading edge up, trailing edge down)
    rad = np.deg2rad(-aoa_deg)
    rx = px * np.cos(rad) - py * np.sin(rad) + cx
    ry = px * np.sin(rad) + py * np.cos(rad) + cy
    return np.column_stack([rx, ry])


def _mask_from_airfoil(Nx: int, Ny: int, cx: float, cy: float, chord: float, aoa_deg: float) -> np.ndarray:
    Y, X = np.mgrid[0:Ny, 0:Nx]
    dx = X - cx
    dy = Y - cy
    rad = np.deg2rad(aoa_deg)
    lx = (dx * np.cos(rad) - dy * np.sin(rad)) / chord + 0.35
    ly = (dx * np.sin(rad) + dy * np.cos(rad)) / chord
    inside_x = (lx >= 0.0) & (lx <= 1.0)
    lx_safe = np.clip(lx, 0.0, 1.0)
    t = 0.16
    yt = 5.0 * t * (
        0.2969 * np.sqrt(lx_safe)
        - 0.1260 * lx_safe
        - 0.3516 * lx_safe ** 2
        + 0.2843 * lx_safe ** 3
        - 0.1036 * lx_safe ** 4
    )
    return inside_x & (np.abs(ly) <= yt)


def render(out_path: str, duration: float = 7.0) -> None:
    n_frames = int(round(duration * FPS))
    Nx, Ny = 300, 160
    u0 = 0.085
    Re = 150.0
    chord = 46.0
    aoa_deg = 22.0
    cx, cy = 74.0, Ny * 0.5
    L_char = 24.0
    nu = u0 * L_char / Re
    tau = 3.0 * nu + 0.5
    omega_bgk = 1.0 / tau

    # D2Q9 lattice constants
    ex = np.array([0, 1, 0, -1, 0, 1, -1, -1, 1], dtype=np.int32)
    ey = np.array([0, 0, 1, 0, -1, 1, 1, -1, -1], dtype=np.int32)
    w = np.array([4/9, 1/9, 1/9, 1/9, 1/9, 1/36, 1/36, 1/36, 1/36], dtype=np.float64)
    opp = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6], dtype=np.int32)

    obstacle = _mask_from_airfoil(Nx, Ny, cx, cy, chord, aoa_deg)
    airfoil_poly = _naca0015_polygon(cx, cy, chord, aoa_deg)

    def feq(rho: np.ndarray, ux: np.ndarray, uy: np.ndarray) -> np.ndarray:
        u2 = ux * ux + uy * uy
        out = np.empty((9, Ny, Nx), dtype=np.float64)
        for q in range(9):
            eu = ex[q] * ux + ey[q] * uy
            out[q] = w[q] * rho * (1.0 + 3.0 * eu + 4.5 * eu * eu - 1.5 * u2)
        return out

    # Initialize uniform flow with tiny asymmetric seed to trigger vortex street quickly
    rho = np.ones((Ny, Nx), dtype=np.float64)
    ux = np.full((Ny, Nx), u0, dtype=np.float64)
    uy = 0.002 * np.sin(2.0 * np.pi * np.arange(Ny)[:, None] / Ny) * np.ones((Ny, Nx))
    ux[obstacle] = 0.0
    uy[obstacle] = 0.0
    f = feq(rho, ux, uy)

    inlet_feq = feq(
        np.ones((Ny, 1)),
        np.full((Ny, 1), u0),
        np.zeros((Ny, 1)),
    )[:, :, 0]

    def lbm_step():
        nonlocal f, rho, ux, uy
        # Stream
        for q in range(1, 9):
            f[q] = np.roll(f[q], shift=(ey[q], ex[q]), axis=(0, 1))
        # Outflow right (zero gradient)
        f[:, :, -1] = f[:, :, -2]
        # Top/bottom free-slip / periodic-safe inlet clamp
        f[:, :, 0] = inlet_feq

        # Bounce-back on obstacle
        f_obs = f[:, obstacle]
        f[:, obstacle] = f_obs[opp]

        # Macroscopic fields
        rho = np.sum(f, axis=0)
        ux = (f[1] - f[3] + f[5] - f[6] - f[7] + f[8]) / rho
        uy = (f[2] - f[4] + f[5] + f[6] - f[7] - f[8]) / rho
        ux[obstacle] = 0.0
        uy[obstacle] = 0.0

        # BGK collision
        f += omega_bgk * (feq(rho, ux, uy) - f)

    # Warm up so von Karman vortex street is fully active from frame 0
    for _ in range(3600):
        lbm_step()

    # Initialize tracer particles released from upstream rake
    rng = np.random.default_rng(42)
    n_particles = 280
    px = rng.uniform(15.0, Nx - 10.0, size=n_particles)
    py = rng.uniform(cy - 34.0, cy + 34.0, size=n_particles)

    def advect_particles(n_sub: int = 12):
        nonlocal px, py
        for _ in range(n_sub):
            ix = np.clip(px.astype(np.int32), 0, Nx - 1)
            iy = np.clip(py.astype(np.int32), 0, Ny - 1)
            px += ux[iy, ix] * 1.15
            py += uy[iy, ix] * 1.15
            respawn = (px >= Nx - 3) | (px < 2) | (py < 4) | (py >= Ny - 4) | obstacle[np.clip(py.astype(np.int32), 0, Ny - 1), np.clip(px.astype(np.int32), 0, Nx - 1)]
            if np.any(respawn):
                k = int(np.sum(respawn))
                px[respawn] = rng.uniform(8.0, 26.0, size=k)
                py[respawn] = rng.uniform(cy - 26.0, cy + 26.0, size=k)

    # Pre-advect tracers a bit so they align with wake
    advect_particles(40)

    # Probe downstream of airfoil for Strouhal oscillation plot
    probe_x, probe_y = 175, int(cy)
    probe_uy = np.zeros(n_frames)
    t_vals = np.arange(n_frames) / float(FPS)

    fig = create_editorial_figure(
        kicker="PARTIAL DIFFERENTIAL EQUATIONS  ·  05 / 07",
        title="Navier–Stokes Equations",
        subtitle="Alternating vortices shed into a von Kármán wake behind a wing",
        equation=r"$\frac{\partial \mathbf{u}}{\partial t} + (\mathbf{u} \cdot \nabla)\mathbf{u} = -\frac{1}{\rho}\nabla p + \nu \nabla^2 \mathbf{u}$",
        eq_fontsize=13.2,
    )

    # Main flow domain (wide rectangular aspect matching 300x160)
    ax = fig.add_axes([0.055, 0.36, 0.89, 0.37])
    ax.set_facecolor(BG_PAPER)
    ax.set_xlim(0, Nx - 1)
    ax.set_ylim(0, Ny - 1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_color(HAIRLINE)
        sp.set_linewidth(1.1)

    vort0 = np.zeros((Ny, Nx))
    im = ax.imshow(
        vort0, origin="lower", extent=[0, Nx - 1, 0, Ny - 1],
        cmap=CMAP_VORT, vmin=-0.022, vmax=0.022, interpolation="bilinear",
    )
    scat = ax.scatter(px, py, s=5.5, c="#181A20", alpha=0.50, edgecolors="none", zorder=5)
    wing_patch = Polygon(airfoil_poly, closed=True, facecolor=INK, edgecolor="#F7F4EC", linewidth=1.1, zorder=8)
    ax.add_patch(wing_patch)
    # Wake probe marker
    ax.plot([probe_x], [probe_y], "+", color=INK, markersize=7, markeredgewidth=1.3, zorder=9)
    ax.text(probe_x + 4, probe_y + 7, "probe", fontsize=7.2, fontfamily=FONT_MONO, color=INK_MUTED, zorder=9)

    # Colorbar below flow domain
    cax = fig.add_axes([0.16, 0.322, 0.68, 0.013])
    cb = fig.colorbar(im, cax=cax, orientation="horizontal")
    cb.outline.set_edgecolor(HAIRLINE)
    cb.outline.set_linewidth(0.8)
    cb.set_ticks([-0.022, 0.0, 0.022])
    cb.set_ticklabels(["clockwise ω < 0", "0", "counter-clockwise ω > 0"])
    cb.ax.tick_params(labelsize=7.2, colors=INK_MUTED, length=2, pad=2)

    # Companion plot: Wake vertical velocity oscillation
    ax2 = fig.add_axes([0.12, 0.085, 0.80, 0.165])
    style_companion_ax(ax2, title="Wake probe vertical velocity  u_y(t) / U₀", ylabel="u_y / U₀")
    ax2.set_xlim(0.0, duration)
    ax2.set_ylim(-0.65, 0.65)
    ax2.set_xlabel("time (s)", fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED, labelpad=2)
    ax2.axhline(0.0, color=HAIRLINE, linewidth=0.9)
    line_uy, = ax2.plot([], [], color=CRIMSON, linewidth=1.9)
    dot_uy, = ax2.plot([], [], "o", color=CRIMSON, markersize=5.0, zorder=5)

    readout = fig.text(
        0.92, 0.262, "", ha="right", va="bottom",
        fontsize=8.2, fontfamily=FONT_MONO, color=INK,
    )

    steps_per_frame = 14
    with FFmpegPipe(out_path) as pipe:
        for i in range(n_frames):
            for _ in range(steps_per_frame):
                lbm_step()
            advect_particles(steps_per_frame)

            # Vorticity curl: du_y/dx - du_x/dy
            vort = (
                (np.roll(uy, -1, axis=1) - np.roll(uy, 1, axis=1))
                - (np.roll(ux, -1, axis=0) - np.roll(ux, 1, axis=0))
            ) * 0.5
            vort[obstacle] = 0.0
            im.set_data(vort)
            scat.set_offsets(np.column_stack([px, py]))

            probe_uy[i] = uy[probe_y, probe_x] / u0
            line_uy.set_data(t_vals[:i + 1], probe_uy[:i + 1])
            dot_uy.set_data([t_vals[i]], [probe_uy[i]])
            readout.set_text(f"Re = {Re:.0f}   u_y/U₀ = {probe_uy[i]:+.2f}")
            pipe.write_figure(fig)

    plt.close(fig)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "navier-stokes.mp4")
