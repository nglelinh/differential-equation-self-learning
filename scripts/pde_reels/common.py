"""Shared editorial textbook styling, layout, colormaps, and FFmpeg streaming for PDE reels."""
from __future__ import annotations

import os
import subprocess
from typing import Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch
import numpy as np

# Canvas constants: 1080 x 1920 (9:16 vertical), 30 fps
WIDTH = 1080
HEIGHT = 1920
DPI = 200
FIGSIZE = (WIDTH / DPI, HEIGHT / DPI)  # (5.4, 9.6) inches
FPS = 30

# Cohesive Editorial Textbook Palette
BG_PAPER = "#F7F4EC"
BG_CARD = "#EFECE2"
INK = "#181A20"
INK_MUTED = "#525766"
HAIRLINE = "#D9D3C7"
GRID_LIGHT = "#E4DFD4"

CRIMSON = "#C82829"
CRIMSON_DARK = "#8F1819"
AMBER = "#D97706"
GOLD = "#E5A00D"
COBALT = "#1D4ED8"
COBALT_DARK = "#1E3A8A"
INDIGO = "#3730A3"
VIOLET = "#6D28D9"
TEAL = "#0F766E"
TEAL_DARK = "#115E59"
CORAL = "#E11D48"


def _pick_font(candidates: list[str], fallback: str) -> str:
    available = {f.name for f in fm.fontManager.ttflist}
    for name in candidates:
        if name in available:
            return name
    return fallback


FONT_SERIF = _pick_font(["Crimson Pro", "EB Garamond", "DejaVu Serif"], "DejaVu Serif")
FONT_SANS = _pick_font(["IBM Plex Sans", "DejaVu Sans"], "DejaVu Sans")
FONT_MONO = _pick_font(["IBM Plex Mono", "DejaVu Sans Mono"], "DejaVu Sans Mono")


def configure_matplotlib() -> None:
    plt.rcParams.update({
        "figure.facecolor": BG_PAPER,
        "axes.facecolor": BG_PAPER,
        "savefig.facecolor": BG_PAPER,
        "text.color": INK,
        "axes.edgecolor": HAIRLINE,
        "axes.labelcolor": INK_MUTED,
        "xtick.color": INK_MUTED,
        "ytick.color": INK_MUTED,
        "font.family": FONT_SANS,
        "mathtext.fontset": "stix",
        "axes.linewidth": 0.9,
        "lines.antialiased": True,
    })


# Custom editorial colormaps anchored on warm paper
CMAP_HEAT = LinearSegmentedColormap.from_list(
    "editorial_heat",
    ["#F7F4EC", "#F6E2B3", "#F59E0B", "#EA580C", "#C82829", "#7F1D1D"],
    N=256,
)

CMAP_DIV = LinearSegmentedColormap.from_list(
    "editorial_div",
    ["#1E3A8A", "#2563EB", "#93C5FD", "#F7F4EC", "#FCA5A5", "#DC2626", "#7F1D1D"],
    N=256,
)

CMAP_VORT = LinearSegmentedColormap.from_list(
    "editorial_vort",
    ["#1E3A8A", "#1D4ED8", "#60A5FA", "#F7F4EC", "#F87171", "#C82829", "#7F1D1D"],
    N=256,
)

CMAP_FISHER = LinearSegmentedColormap.from_list(
    "editorial_fisher",
    [
        (0.00, "#F7F4EC"),
        (0.08, "#FDE68A"),
        (0.25, "#F59E0B"),
        (0.45, "#E11D48"),
        (0.68, "#14B8A6"),
        (0.85, "#0F766E"),
        (1.00, "#115E59"),
    ],
    N=256,
)


def create_editorial_figure(
    kicker: str,
    title: str,
    subtitle: str,
    equation: str,
    eq_fontsize: float = 14.5,
) -> plt.Figure:
    """Create the standardized 9:16 editorial textbook canvas with header and equation box."""
    configure_matplotlib()
    fig = plt.figure(figsize=FIGSIZE, dpi=DPI, facecolor=BG_PAPER)

    # Subtle top rule
    line = plt.Line2D([0.075, 0.925], [0.958, 0.958], transform=fig.transFigure,
                      color=HAIRLINE, linewidth=0.9)
    fig.add_artist(line)

    # Kicker
    fig.text(
        0.5, 0.941, kicker,
        ha="center", va="center",
        fontsize=8.5, fontweight="semibold",
        fontfamily=FONT_MONO, color=INK_MUTED,
    )

    # Serif display title
    fig.text(
        0.5, 0.909, title,
        ha="center", va="center",
        fontsize=21.5, fontweight="bold",
        fontfamily=FONT_SERIF, color=INK,
    )

    # Physical intuition subtitle
    fig.text(
        0.5, 0.878, subtitle,
        ha="center", va="center",
        fontsize=10.5, fontweight="normal",
        fontfamily=FONT_SANS, color=INK_MUTED,
    )

    # Boxed LaTeX PDE formula
    box = FancyBboxPatch(
        (0.075, 0.806), 0.85, 0.054,
        boxstyle="round,pad=0.004,rounding_size=0.012",
        transform=fig.transFigure,
        facecolor=BG_CARD,
        edgecolor=HAIRLINE,
        linewidth=1.0,
    )
    fig.add_artist(box)
    fig.text(
        0.5, 0.833, equation,
        ha="center", va="center",
        fontsize=eq_fontsize,
        color=INK,
    )

    return fig


def style_companion_ax(ax: plt.Axes, title: str = "", ylabel: str = "") -> None:
    ax.set_facecolor(BG_CARD)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax.spines[spine].set_color(HAIRLINE)
        ax.spines[spine].set_linewidth(0.9)
    ax.tick_params(labelsize=7.5, colors=INK_MUTED, length=3, width=0.8)
    ax.grid(True, color=GRID_LIGHT, linewidth=0.6, alpha=0.85)
    if title:
        ax.set_title(title, loc="left", fontsize=8.5, fontweight="semibold",
                     fontfamily=FONT_SANS, color=INK, pad=5)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=7.8, fontfamily=FONT_SANS, color=INK_MUTED)


class FFmpegPipe:
    """Stream raw RGBA frames from matplotlib directly into silent H.264 MP4."""

    def __init__(self, out_path: str, width: int = WIDTH, height: int = HEIGHT, fps: int = FPS, crf: int = 21):
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        self.out_path = out_path
        self.cmd = [
            "ffmpeg", "-y",
            "-f", "rawvideo",
            "-vcodec", "rawvideo",
            "-pix_fmt", "rgba",
            "-s", f"{width}x{height}",
            "-r", str(fps),
            "-i", "-",
            "-an",
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-crf", str(crf),
            "-preset", "medium",
            "-movflags", "+faststart",
            out_path,
        ]
        self.proc: Optional[subprocess.Popen] = None

    def __enter__(self) -> "FFmpegPipe":
        self.proc = subprocess.Popen(
            self.cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
        )
        return self

    def write_figure(self, fig: plt.Figure) -> None:
        assert self.proc is not None and self.proc.stdin is not None
        fig.canvas.draw()
        buf = np.asarray(fig.canvas.buffer_rgba())
        self.proc.stdin.write(buf.tobytes())

    def write_rgba(self, rgba: np.ndarray) -> None:
        assert self.proc is not None and self.proc.stdin is not None
        self.proc.stdin.write(np.ascontiguousarray(rgba, dtype=np.uint8).tobytes())

    def __exit__(self, exc_type, exc, tb) -> None:
        assert self.proc is not None
        if self.proc.stdin:
            self.proc.stdin.close()
        stderr = self.proc.stderr.read().decode("utf-8", errors="replace") if self.proc.stderr else ""
        ret = self.proc.wait()
        if exc_type is None and ret != 0:
            raise RuntimeError(f"ffmpeg failed ({ret}) for {self.out_path}:\n{stderr[-1200:]}")
