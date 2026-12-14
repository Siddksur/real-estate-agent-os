#!/usr/bin/env python3
"""Make a Deal of the Week mystery graphic from a property-type base photo.

Blur and darken a consent-free, AI-generated property photo (never a real listing
photo), add a white padlock and the caption "Reply for full details".

Usage:
  python make_mystery_graphic.py --photo-base bases/condo.jpg --output graphics/mystery-condo.png
Requires Pillow (pip install pillow).
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

CAPTION = "Reply for full details"
WIDTH = 1040  # 2x a 520 px email image
FONTS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def font(size):
    for p in FONTS:
        if Path(p).exists():
            return ImageFont.truetype(p, size=size)
    return ImageFont.load_default()


def padlock(base, cx, cy, s):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    sw, sh, t = int(78 * s), int(64 * s), max(10, int(14 * s))
    bw, bh, r = int(100 * s), int(82 * s), int(16 * s)
    top = cy - int(6 * s)
    left = cx - bw // 2
    box = [cx - sw // 2, top - sh + int(10 * s), cx + sw // 2, top + int(22 * s)]
    d.arc(box, start=200, end=340, fill=(255, 255, 255, 255), width=t)
    y1, y2 = top - sh // 2, top + int(8 * s)
    d.rectangle([cx - sw // 2, y1, cx - sw // 2 + t, y2], fill=(255, 255, 255, 255))
    d.rectangle([cx + sw // 2 - t, y1, cx + sw // 2, y2], fill=(255, 255, 255, 255))
    d.rounded_rectangle([left, top, left + bw, top + bh], radius=r, fill=(255, 255, 255, 255))
    hr = max(6, int(10 * s))
    hy = top + int(bh * 0.36)
    d.ellipse([cx - hr, hy - hr, cx + hr, hy + hr], fill=(20, 20, 20, 255))
    d.rounded_rectangle([cx - int(3.5 * s), hy, cx + int(3.5 * s), hy + int(18 * s)], radius=3, fill=(20, 20, 20, 255))
    return Image.alpha_composite(base, layer)


def make(src: Path, dest: Path, width: int = WIDTH) -> None:
    im = Image.open(src).convert("RGB")
    im = im.resize((width, int(im.height * width / im.width)), Image.Resampling.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(radius=max(18, int(width * 0.028))))
    im = ImageEnhance.Brightness(im).enhance(0.48)
    im = ImageEnhance.Color(im).enhance(0.75)
    im = Image.blend(im, Image.new("RGB", im.size, (0, 0, 0)), 0.22)
    rgba = im.convert("RGBA")
    s = width / 1040
    cx, cy = width // 2, int(im.height * 0.42)
    rgba = padlock(rgba, cx, cy, s)
    f = font(max(28, int(36 * s)))
    d = ImageDraw.Draw(rgba)
    l, t, r, b = d.textbbox((0, 0), CAPTION, font=f)
    tx, ty = (width - (r - l)) // 2, cy + int(110 * s)
    pill = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle(
        [tx - int(22 * s), ty - int(10 * s), tx + (r - l) + int(22 * s), ty + (b - t) + int(10 * s)],
        radius=int(8 * s), fill=(0, 0, 0, 110))
    rgba = Image.alpha_composite(rgba, pill)
    ImageDraw.Draw(rgba).text((tx, ty), CAPTION, font=f, fill=(255, 255, 255, 255))
    dest.parent.mkdir(parents=True, exist_ok=True)
    rgba.convert("RGB").save(dest, "PNG", optimize=True)
    print(f"Wrote {dest}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--photo-base", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--width", type=int, default=WIDTH)
    a = ap.parse_args()
    make(Path(a.photo_base), Path(a.output), a.width)
