#!/usr/bin/env python3
"""Batch-resize product images onto a square white canvas.

Shopify and Google Merchant Center prefer square images (e.g. 2000x2000).
This tool pads instead of stretching, so products never look distorted.

Requires Pillow:  pip install Pillow

Usage:
    python tools/image_resize.py ./photos --size 2000 --output ./photos-square
"""
import argparse
import os
import sys

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}


def square_canvas(image, size, background=(255, 255, 255)):
    """Return `image` centred on a square canvas of `size` px."""
    from PIL import Image

    img = image.convert("RGB")
    img.thumbnail((size, size), Image.LANCZOS)
    canvas = Image.new("RGB", (size, size), background)
    x = (size - img.width) // 2
    y = (size - img.height) // 2
    canvas.paste(img, (x, y))
    return canvas


def process_folder(input_dir, output_dir, size):
    try:
        from PIL import Image
    except ImportError:
        sys.exit("Pillow is required: pip install Pillow")
    os.makedirs(output_dir, exist_ok=True)
    done = 0
    for name in sorted(os.listdir(input_dir)):
        if os.path.splitext(name)[1].lower() not in EXTENSIONS:
            continue
        src = os.path.join(input_dir, name)
        dst = os.path.join(output_dir, os.path.splitext(name)[0] + ".jpg")
        with Image.open(src) as img:
            square_canvas(img, size).save(dst, "JPEG", quality=90)
        print(f"{name} -> {dst} ({size}x{size})")
        done += 1
    print(f"Done: {done} image(s).")
    return done


def main():
    p = argparse.ArgumentParser(description="Resize product images to a square canvas.")
    p.add_argument("input", help="Folder with product images")
    p.add_argument("--size", type=int, default=2000)
    p.add_argument("--output", default="resized")
    a = p.parse_args()
    process_folder(a.input, a.output, a.size)


if __name__ == "__main__":
    main()
