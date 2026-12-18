#!/usr/bin/env python3
"""Deterministic frame renderer: HTML animation -> MP4.

The HTML must expose window.render(t) where t is seconds; the same t must
always produce the same frame. Each frame is screenshot in headless Chromium
and assembled with ffmpeg.

Usage:
    python render.py promo-template.html --duration 46 --fps 30 --out promo.mp4
    python render.py promo-template.html --duration 2 --out test.mp4   # quick check

Requirements: pip install playwright && playwright install chromium; ffmpeg.
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("html", help="HTML file exposing window.render(t)")
    ap.add_argument("--duration", type=float, default=46.0, help="seconds (default 46)")
    ap.add_argument("--fps", type=int, default=30, help="frames per second (default 30)")
    ap.add_argument("--out", default="promo.mp4", help="output MP4 path")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--crf", type=int, default=23, help="x264 CRF (higher = smaller)")
    ap.add_argument("--keep-frames", action="store_true", help="keep PNG frames dir")
    ap.add_argument("--chromium", default=None,
                    help="path to Chromium executable (default: Playwright's bundled)")
    args = ap.parse_args()

    html = Path(args.html).resolve()
    if not html.exists():
        print(f"error: {html} not found", file=sys.stderr)
        return 1
    if not shutil.which("ffmpeg"):
        print("error: ffmpeg not on PATH", file=sys.stderr)
        return 1
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("error: pip install playwright && playwright install chromium",
              file=sys.stderr)
        return 1

    frames_dir = Path(tempfile.mkdtemp(prefix="promo-frames-"))
    total = int(round(args.duration * args.fps))
    print(f"rendering {total} frames ({args.duration}s @ {args.fps}fps) -> {args.out}")

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=args.chromium)
        page = browser.new_page(viewport={"width": args.width, "height": args.height})
        page.goto(html.as_uri())
        page.wait_for_timeout(400)
        has_render = page.evaluate("typeof window.render === 'function'")
        if not has_render:
            print("error: window.render(t) not defined in HTML", file=sys.stderr)
            browser.close()
            return 1
        for i in range(total):
            page.evaluate(f"window.render({i / args.fps})")
            page.screenshot(path=str(frames_dir / f"f{i:05d}.png"))
            if i % (args.fps * 5) == 0:
                print(f"  frame {i}/{total}")
        browser.close()

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-framerate", str(args.fps),
        "-i", str(frames_dir / "f%05d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", str(args.crf), "-preset", "medium",
        "-movflags", "+faststart",
        args.out,
    ]
    subprocess.run(cmd, check=True)
    size_mb = Path(args.out).stat().st_size / 1e6
    print(f"done: {args.out} ({size_mb:.2f} MB)")
    if args.keep_frames:
        print(f"frames kept in {frames_dir}")
    else:
        shutil.rmtree(frames_dir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
