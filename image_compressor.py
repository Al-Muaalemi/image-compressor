#!/usr/bin/env python3
"""Image Compressor - Compress images while maintaining quality."""

import argparse
import os
from PIL import Image


def compress_image(input_path: str, output_path: str, quality: int = 75) -> None:
    """Compress a single image file."""
    with Image.open(input_path) as img:
        # Convert RGBA to RGB if saving as JPEG
        if img.mode == "RGBA" and output_path.lower().endswith((".jpg", ".jpeg")):
            img = img.convert("RGB")
        img.save(output_path, optimize=True, quality=quality)
    original = os.path.getsize(input_path)
    compressed = os.path.getsize(output_path)
    print(f"{input_path} -> {output_path} | {original // 1024}KB -> {compressed // 1024}KB")


def main():
    parser = argparse.ArgumentParser(description="Compress images")
    parser.add_argument("input", help="Input image file or directory")
    parser.add_argument("-o", "--output", help="Output file or directory", default=None)
    parser.add_argument("-q", "--quality", type=int, default=75, help="Quality (1-95, default 75)")
    args = parser.parse_args()

    if os.path.isdir(args.input):
        out_dir = args.output or args.input
        os.makedirs(out_dir, exist_ok=True)
        for fname in os.listdir(args.input):
            if fname.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                compress_image(
                    os.path.join(args.input, fname),
                    os.path.join(out_dir, fname),
                    args.quality,
                )
    else:
        out = args.output or args.input
        compress_image(args.input, out, args.quality)


if __name__ == "__main__":
    main()
