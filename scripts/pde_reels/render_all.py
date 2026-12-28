"""Orchestrator: render all 7 individual PDE reels in parallel, build overview, and generate QA contact sheets."""
from __future__ import annotations

import argparse
import concurrent.futures
import os
import subprocess
import time
from PIL import Image

import sim_heat
import sim_wave
import sim_maxwell
import sim_schrodinger
import sim_navier_stokes
import sim_cauchy
import sim_fisher
import build_overview

INDIVIDUAL_JOBS = [
    ("fourier-heat.mp4", sim_heat.render),
    ("dalembert-wave.mp4", sim_wave.render),
    ("maxwell-equations.mp4", sim_maxwell.render),
    ("schrodinger-equation.mp4", sim_schrodinger.render),
    ("navier-stokes.mp4", sim_navier_stokes.render),
    ("cauchy-elasticity.mp4", sim_cauchy.render),
    ("fisher-reaction-diffusion.mp4", sim_fisher.render),
]


def _run_one(args: tuple[str, str]) -> tuple[str, float, int]:
    name, out_dir = args
    fn = dict(INDIVIDUAL_JOBS)[name]
    out_path = os.path.join(out_dir, name)
    t0 = time.time()
    fn(out_path)
    dt = time.time() - t0
    size = os.path.getsize(out_path)
    return name, dt, size


def make_contact_sheet(mp4_path: str, qa_png_path: str) -> None:
    """Extract 4 frames at 0%, 33%, 66%, 95% and tile into a 4x1 contact sheet."""
    os.makedirs(os.path.dirname(os.path.abspath(qa_png_path)), exist_ok=True)
    probe = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        mp4_path,
    ]).decode().strip()
    dur = float(probe)
    fracs = [0.02, 0.33, 0.66, 0.95]
    tw, th = 360, 640
    sheet = Image.new("RGB", (tw * 4 + 30, th + 20), "#E6E1D6")
    for idx, frac in enumerate(fracs):
        ts = max(0.0, min(dur - 0.05, dur * frac))
        raw = subprocess.check_output([
            "ffmpeg", "-v", "error",
            "-ss", f"{ts:.3f}",
            "-i", mp4_path,
            "-frames:v", "1",
            "-vf", f"scale={tw}:{th}:flags=lanczos",
            "-f", "rawvideo",
            "-pix_fmt", "rgb24",
            "-",
        ])
        img = Image.frombytes("RGB", (tw, th), raw)
        sheet.paste(img, (idx * (tw + 10), 10))
    sheet.save(qa_png_path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--qa-dir", required=True)
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    os.makedirs(args.qa_dir, exist_ok=True)

    selected = [name for name, _ in INDIVIDUAL_JOBS if not args.only or name in args.only]
    if selected:
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
            for name, dt, size in ex.map(_run_one, [(n, args.out_dir) for n in selected]):
                print(f"[OK] {name:30s}  {dt:5.1f}s  {size/1024:7.1f} KB", flush=True)

    if not args.only or "pde-seven-overview.mp4" in args.only:
        t0 = time.time()
        ov_path = os.path.join(args.out_dir, "pde-seven-overview.mp4")
        build_overview.render(args.out_dir, ov_path)
        dt = time.time() - t0
        size = os.path.getsize(ov_path)
        print(f"[OK] {'pde-seven-overview.mp4':30s}  {dt:5.1f}s  {size/1024:7.1f} KB", flush=True)

    # Generate contact sheets for all rendered MP4s
    all_names = selected + (["pde-seven-overview.mp4"] if (not args.only or "pde-seven-overview.mp4" in args.only) else [])
    for name in all_names:
        mp4 = os.path.join(args.out_dir, name)
        qa_png = os.path.join(args.qa_dir, name.replace(".mp4", "-qa.png"))
        make_contact_sheet(mp4, qa_png)
        print(f"[QA] {qa_png}", flush=True)


if __name__ == "__main__":
    main()
