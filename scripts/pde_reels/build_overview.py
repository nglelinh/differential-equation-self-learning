"""08. Seven Famous PDEs Overview — original 24s composite built directly from our 7 MP4 reels."""
from __future__ import annotations

import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from common import WIDTH, HEIGHT, FPS, BG_PAPER, BG_CARD, HAIRLINE, INK, INK_MUTED, FFmpegPipe

REEL_ORDER = [
    ("fourier-heat.mp4", "01 · Heat"),
    ("dalembert-wave.mp4", "02 · Wave"),
    ("maxwell-equations.mp4", "03 · Maxwell"),
    ("schrodinger-equation.mp4", "04 · Schrödinger"),
    ("navier-stokes.mp4", "05 · Navier–Stokes"),
    ("cauchy-elasticity.mp4", "06 · Elasticity"),
    ("fisher-reaction-diffusion.mp4", "07 · Fisher–KPP"),
]


def _load_video_frames(path: str, w: int, h: int, n_frames: int) -> np.ndarray:
    """Decode n_frames RGB frames resized to (w, h) using ffmpeg."""
    cmd = [
        "ffmpeg", "-v", "error",
        "-i", path,
        "-vf", f"scale={w}:{h}:flags=lanczos",
        "-frames:v", str(n_frames),
        "-f", "rawvideo",
        "-pix_fmt", "rgb24",
        "-",
    ]
    raw = subprocess.check_output(cmd)
    arr = np.frombuffer(raw, dtype=np.uint8)
    actual = len(arr) // (h * w * 3)
    arr = arr[:actual * h * w * 3].reshape((actual, h, w, 3))
    if actual < n_frames:
        pad = np.repeat(arr[-1:], n_frames - actual, axis=0)
        arr = np.concatenate([arr, pad], axis=0)
    return arr


def _find_ttf(candidates: list[str]) -> str | None:
    for p in candidates:
        if os.path.exists(p):
            return p
    return None


def _make_hero_card(card_w: int, card_h: int) -> np.ndarray:
    """Render the top-left title card of the 2x4 gallery."""
    img = Image.new("RGB", (card_w, card_h), BG_CARD)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, card_w - 1, card_h - 1], outline=HAIRLINE, width=2)

    serif_path = _find_ttf([
        "/usr/share/fonts/truetype/crimsonpro/CrimsonPro-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    ])
    sans_path = _find_ttf([
        "/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ])
    mono_path = _find_ttf([
        "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-SemiBold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    ])

    f_kicker = ImageFont.truetype(mono_path, 15) if mono_path else ImageFont.load_default()
    f_title = ImageFont.truetype(serif_path, 42) if serif_path else ImageFont.load_default()
    f_sub = ImageFont.truetype(sans_path, 18) if sans_path else ImageFont.load_default()

    # Accent bar
    draw.rectangle([32, 46, 92, 52], fill="#C82829")
    draw.text((32, 68), "NUMERICAL ATLAS", fill=INK_MUTED, font=f_kicker)
    draw.text((32, 108), "Seven\nFamous\nPDEs", fill=INK, font=f_title, spacing=8)
    draw.text((32, 278), "Heat · Wave · Maxwell\nSchrödinger · Fluids\nElasticity · Fisher–KPP",
              fill=INK_MUTED, font=f_sub, spacing=7)
    return np.asarray(img, dtype=np.uint8)


def _compose_gallery(
    thumb_frames: list[np.ndarray],
    frame_idx: int,
    hero_card: np.ndarray,
    positions: list[tuple[int, int]],
    card_w: int,
    card_h: int,
) -> np.ndarray:
    canvas = np.full((HEIGHT, WIDTH, 3), [247, 244, 236], dtype=np.uint8)
    # Place hero card in slot 0 (top-left)
    x0, y0 = positions[0]
    canvas[y0:y0 + card_h, x0:x0 + card_w] = hero_card
    # Place 7 live simulation thumbnails in slots 1..7
    for idx in range(7):
        x, y = positions[idx + 1]
        fr = thumb_frames[idx][frame_idx % len(thumb_frames[idx])]
        canvas[y:y + card_h, x:x + card_w] = fr
        # Subtle 2px border around each thumbnail
        border = np.array([217, 211, 199], dtype=np.uint8)
        canvas[y:y + 2, x:x + card_w] = border
        canvas[y + card_h - 2:y + card_h, x:x + card_w] = border
        canvas[y:y + card_h, x:x + 2] = border
        canvas[y:y + card_h, x + card_w - 2:x + card_w] = border
    return canvas


def render(reels_dir: str, out_path: str) -> None:
    # 2x4 gallery geometry on 1080x1920
    margin_x = 36
    margin_y = 68
    gap_x = 24
    gap_y = 24
    card_w = (WIDTH - 2 * margin_x - gap_x) // 2       # 492
    card_h = (HEIGHT - 2 * margin_y - 3 * gap_y) // 4  # 428
    # Fit 9:16 thumbnails cleanly (crop/scale to card_w x card_h? Better: preserve aspect or slight crop of center+header)
    # Actually 492 x 428 is ~1.15:1; if we scale 1080x1920 -> 240x428 it would be narrow.
    # Better: use 2x4 grid where each card shows the crisp center+title (crop top 0..1580 -> 1080x1580 or 3x3? No, 2x4 with card_h = 440, card_w = 492).
    # Let's check: if we scale 1080x1920 with crop=1080:940:0:140 (captures title + equation + full simulation!) then scale to 492x428, aspect matches 1080/940 = 1.149 == 492/428 = 1.149! ZERO distortion!
    crop_h = int(round(WIDTH * card_h / card_w))  # 939 -> make even 940
    crop_h -= crop_h % 2
    crop_y = 148  # starts right above title, includes title, equation, and entire center simulation!

    positions = []
    for row in range(4):
        for col in range(2):
            px = margin_x + col * (card_w + gap_x)
            py = margin_y + row * (card_h + gap_y)
            positions.append((px, py))

    hero_card = _make_hero_card(card_w, card_h)

    # Decode cropped thumbnails for gallery (210 frames each, ~90 MB total RAM — super light!)
    thumb_frames = []
    for fname, _ in REEL_ORDER:
        p = os.path.join(reels_dir, fname)
        cmd = [
            "ffmpeg", "-v", "error",
            "-i", p,
            "-vf", f"crop={WIDTH}:{crop_h}:0:{crop_y},scale={card_w}:{card_h}:flags=lanczos",
            "-frames:v", "210",
            "-f", "rawvideo",
            "-pix_fmt", "rgb24",
            "-",
        ]
        raw = subprocess.check_output(cmd)
        arr = np.frombuffer(raw, dtype=np.uint8)
        n_f = len(arr) // (card_h * card_w * 3)
        thumb_frames.append(arr[:n_f * card_h * card_w * 3].reshape((n_f, card_h, card_w, 3)))

    # Timeline (24.0s = 720 frames @ 30fps):
    # - Opening gallery: 3.0s (90 frames)
    # - 7 spotlights: 2.5s each (75 frames x 7 = 525 frames, total 17.5s)
    # - Closing gallery: 3.5s (105 frames)
    # Total: 90 + 525 + 105 = 720 frames = 24.0s
    open_frames = 90
    spot_frames = 75
    close_frames = 105
    xfade = 8  # crisp 0.27s crossfade

    # Helper to stream full-res frames for one spotlight segment
    def load_spotlight_clip(path: str, start_frame: int, count: int) -> np.ndarray:
        start_sec = start_frame / float(FPS)
        cmd = [
            "ffmpeg", "-v", "error",
            "-ss", f"{start_sec:.4f}",
            "-i", path,
            "-frames:v", str(count),
            "-f", "rawvideo",
            "-pix_fmt", "rgb24",
            "-",
        ]
        raw = subprocess.check_output(cmd)
        arr = np.frombuffer(raw, dtype=np.uint8)
        n_f = len(arr) // (HEIGHT * WIDTH * 3)
        arr = arr[:n_f * HEIGHT * WIDTH * 3].reshape((n_f, HEIGHT, WIDTH, 3))
        if n_f < count:
            arr = np.concatenate([arr, np.repeat(arr[-1:], count - n_f, axis=0)], axis=0)
        return arr

    # Choose the most dynamic 2.5s window inside each 7.0s clip
    start_offsets = [15, 20, 45, 35, 30, 20, 35]

    def write_rgb(pipe: FFmpegPipe, rgb: np.ndarray) -> None:
        rgba = np.empty((HEIGHT, WIDTH, 4), dtype=np.uint8)
        rgba[:, :, :3] = rgb
        rgba[:, :, 3] = 255
        pipe.write_rgba(rgba)

    with FFmpegPipe(out_path) as pipe:
        # 1. Opening gallery (frames 0..open_frames-1)
        last_frame = None
        for i in range(open_frames):
            gal = _compose_gallery(thumb_frames, i * 2, hero_card, positions, card_w, card_h)
            write_rgb(pipe, gal)
            last_frame = gal

        # 2. Seven spotlights in sequence with crisp crossfades
        for idx, (fname, _) in enumerate(REEL_ORDER):
            clip = load_spotlight_clip(os.path.join(reels_dir, fname), start_offsets[idx], spot_frames)
            for j in range(spot_frames):
                if j < xfade and last_frame is not None:
                    alpha = (j + 1) / float(xfade + 1)
                    blended = ((1.0 - alpha) * last_frame.astype(np.float32) + alpha * clip[j].astype(np.float32)).astype(np.uint8)
                    write_rgb(pipe, blended)
                else:
                    write_rgb(pipe, clip[j])
            last_frame = clip[-1]

        # 3. Closing gallery
        for i in range(close_frames):
            gal = _compose_gallery(thumb_frames, (open_frames + i) * 2, hero_card, positions, card_w, card_h)
            if i < xfade and last_frame is not None:
                alpha = (i + 1) / float(xfade + 1)
                blended = ((1.0 - alpha) * last_frame.astype(np.float32) + alpha * gal.astype(np.float32)).astype(np.uint8)
                write_rgb(pipe, blended)
            else:
                write_rgb(pipe, gal)


if __name__ == "__main__":
    import sys
    reels_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(reels_dir, "pde-seven-overview.mp4")
    render(reels_dir, out_path)
