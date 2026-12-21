# -*- coding: utf-8 -*-
"""Shared dark-navy theme, glow-pen helpers, ghost-free redraw, and VO sync
for the 3 Fourier Series Manim reels (1080x1920 vertical, 30 fps).
"""
import os
import json
import numpy as np
from PIL import Image
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 30
config.background_color = "#080d1a"

# Palette
NAVY_CENTER = np.array([22, 36, 68], dtype=np.float32)
NAVY_EDGE = np.array([6, 10, 22], dtype=np.float32)

GOLD = "#ffd166"
CYAN = "#38bdf8"
MINT = "#4ade80"
ROSE = "#fb7185"
LAVENDER = "#a78bfa"
CREAM = "#f1f5f9"
MUTED = "#94a3b8"
DIM_LINE = "#334155"
CARD_BG = "#0f172a"

SERIF_FONT = "DejaVu Serif"
SANS_FONT = "DejaVu Sans"

BG_PATH = "/tmp/fourier_vo/bg_navy_1080x1920.png"


def ensure_bg_image():
    os.makedirs(os.path.dirname(BG_PATH), exist_ok=True)
    if os.path.exists(BG_PATH):
        return BG_PATH
    w, h = 540, 960
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w * 0.5) / (w * 0.55)
    ny = (yy - h * 0.42) / (h * 0.55)
    r2 = np.clip(nx * nx + ny * ny, 0.0, 1.8)
    t = np.clip(np.sqrt(r2) / 1.25, 0.0, 1.0)
    t = t ** 1.35
    img = NAVY_CENTER[None, None, :] * (1.0 - t[:, :, None]) + NAVY_EDGE[None, None, :] * t[:, :, None]
    # Subtle vignette near corners
    vig = 1.0 - 0.28 * np.clip((nx * nx + ny * ny - 0.5) / 1.2, 0.0, 1.0)
    img = np.clip(img * vig[:, :, None], 0, 255).astype(np.uint8)
    Image.fromarray(img, mode="RGB").save(BG_PATH)
    return BG_PATH


def add_navy_bg(scene):
    bg = ImageMobject(ensure_bg_image())
    bg.width = config.frame_width + 0.08
    bg.height = config.frame_height + 0.08
    bg.move_to(ORIGIN)
    bg.set_z_index(-100)
    scene.add(bg)
    return bg


def title_text(s, size=34, color=CREAM, weight=BOLD):
    t = Text(s, font=SERIF_FONT, font_size=size, color=color, weight=weight)
    if t.width > 8.1:
        t.scale_to_fit_width(8.1)
    return t


def body_text(s, size=24, color=CREAM, weight=NORMAL):
    t = Text(s, font=SANS_FONT, font_size=size, color=color, weight=weight)
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t


def make_top_header(tag, title, caption):
    tag_m = body_text(tag, size=19, color=GOLD, weight=BOLD)
    title_m = title_text(title, size=33, color=CREAM)
    rule = Line([-3.6, 0, 0], [3.6, 0, 0], color=GOLD, stroke_width=2.0, stroke_opacity=0.65)
    cap_m = body_text(caption, size=23, color="#bae6fd")

    tag_m.move_to([0, 7.18, 0])
    title_m.move_to([0, 6.56, 0])
    rule.move_to([0, 6.08, 0])
    cap_m.move_to([0, 5.56, 0])
    return VGroup(tag_m, title_m, rule), cap_m


def set_caption(scene, cap_mob, new_text, color="#bae6fd", run_time=0.45):
    new_cap = body_text(new_text, size=23, color=color).move_to([0, 5.56, 0])
    scene.play(ReplacementTransform(cap_mob, new_cap), run_time=run_time)
    return new_cap


def panel_card(w, h, stroke=CYAN, opacity=0.86):
    return RoundedRectangle(
        width=w,
        height=h,
        corner_radius=0.22,
        fill_color=CARD_BG,
        fill_opacity=opacity,
        stroke_color=stroke,
        stroke_width=2.0,
        stroke_opacity=0.85,
    )


def glow_dot(pos, color=GOLD, r=0.085):
    p = np.array([pos[0], pos[1], 0.0], dtype=float)
    d1 = Dot(p, radius=r * 2.5, color=color, fill_opacity=0.18)
    d2 = Dot(p, radius=r * 1.45, color=color, fill_opacity=0.42)
    d3 = Dot(p, radius=r * 0.72, color=WHITE, fill_opacity=0.98)
    return VGroup(d1, d2, d3)


def glow_polyline(points, color=GOLD, stroke_width=3.2, opacity=1.0):
    pts = np.asarray(points, dtype=float)
    if pts.ndim != 2 or len(pts) < 2:
        return VGroup()
    if pts.shape[1] == 2:
        pts = np.column_stack([pts, np.zeros(len(pts))])
    halo = VMobject(stroke_color=color, stroke_width=stroke_width * 2.6, stroke_opacity=0.22 * opacity)
    halo.set_points_as_corners(pts)
    core = VMobject(stroke_color=color, stroke_width=stroke_width, stroke_opacity=opacity)
    core.set_points_as_corners(pts)
    return VGroup(halo, core)


def make_redraw(func):
    """Manim 0.22 Cairo ghost-free dynamic redraw helper."""
    holder = VGroup()
    initial = func()
    if isinstance(initial, VGroup):
        holder.add(*initial.submobjects)
    else:
        holder.add(initial)

    def _upd(mob):
        for q in mob.family_members_with_points():
            q.points = np.zeros((0, 3))
        mob.submobjects = []
        new_m = func()
        if isinstance(new_m, VGroup):
            mob.add(*new_m.submobjects)
        else:
            mob.add(new_m)

    holder.add_updater(_upd)
    return holder


def area_polygons_between(ax, xs, ys, pos_color=CYAN, neg_color=ROSE, opacity=0.42):
    """Build exact filled polygons for positive and negative lobes of y(x) on ax."""
    grp = VGroup()
    if len(xs) < 2:
        return grp

    def flush_run(run_x, run_y, is_pos):
        if len(run_x) < 2:
            return
        top_pts = [ax.c2p(float(x), float(y)) for x, y in zip(run_x, run_y)]
        bot_pts = [ax.c2p(float(run_x[-1]), 0.0), ax.c2p(float(run_x[0]), 0.0)]
        poly = Polygon(*(top_pts + bot_pts), stroke_width=0,
                       fill_color=pos_color if is_pos else neg_color,
                       fill_opacity=opacity)
        grp.add(poly)

    cur_x = [xs[0]]
    cur_y = [ys[0]]
    cur_pos = ys[0] >= 0

    for i in range(1, len(xs)):
        x0, y0 = xs[i - 1], ys[i - 1]
        x1, y1 = xs[i], ys[i]
        if (y0 >= 0 and y1 >= 0) or (y0 < 0 and y1 < 0):
            cur_x.append(x1)
            cur_y.append(y1)
        else:
            # Zero crossing interpolation
            frac = abs(y0) / (abs(y0) + abs(y1) + 1e-12)
            xz = x0 + frac * (x1 - x0)
            cur_x.append(xz)
            cur_y.append(0.0)
            flush_run(cur_x, cur_y, cur_pos)
            cur_x = [xz, x1]
            cur_y = [0.0, y1]
            cur_pos = y1 >= 0
    flush_run(cur_x, cur_y, cur_pos)
    return grp


def setup_vo(scene):
    dur_path = os.environ.get("VO_DUR_JSON")
    tl_path = os.environ.get("VO_TIMELINE_JSON")
    vo_durs = json.load(open(dur_path)) if dur_path and os.path.exists(dur_path) else {}
    timeline = []

    def mark(sid):
        t0 = float(scene.time)
        timeline.append({"id": sid, "start": round(t0, 3)})
        return t0

    def end_vo(sid, t0, fallback=0.8, pad=0.55):
        dur = vo_durs.get(sid)
        if dur is not None:
            rem = dur - (float(scene.time) - t0) + pad
            if rem > 0.05:
                scene.wait(rem)
        else:
            scene.wait(fallback)

    def save_tl():
        if tl_path:
            with open(tl_path, "w") as f:
                json.dump({"timeline": timeline, "total": round(float(scene.time), 3)}, f, indent=2)

    return mark, end_vo, save_tl


def math_text(markup, size=30, color=CREAM):
    m = MarkupText(markup, font=SERIF_FONT, font_size=size, color=color)
    if m.width > 7.7:
        m.scale_to_fit_width(7.7)
    return m
