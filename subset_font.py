#!/usr/bin/env python3
"""
Simple font subsetting utility (MVP)

Usage:
    python subset_font.py input.ttf latin
    python subset_font.py input.ttf latin-ext --format woff2
    python subset_font.py input.ttf emoji
    python subset_font.py input.ttf custom --unicodes U+0020-007E,U+00A0

Requires:
    pip install fonttools brotli
"""

import argparse
import subprocess
import os
from fontTools.ttLib import TTFont


PRESETS = {
    # Basic printable ASCII
    "latin": "U+0020-007E",

    # Latin + Latin-1 Supplement + Extended-A
    "latin-ext": "U+0020-024F",

    # Emoji block (basic)
    "emoji": "U+1F300-1FAFF",
}


def count_glyphs(font_path):
    font = TTFont(font_path)
    glyph_count = len(font.getGlyphOrder())
    font.close()
    return glyph_count


def format_size(bytes_size):
    return f"{bytes_size / 1024:.1f} KB"


def main():
    parser = argparse.ArgumentParser(description="Subset a font file.")
    parser.add_argument("input", help="Input font file (.ttf/.otf)")
    parser.add_argument("preset", choices=["latin", "latin-ext", "emoji", "custom"])
    parser.add_argument("--unicodes", help="Custom unicode range (for preset=custom)")
    parser.add_argument("--format", choices=["woff2", "ttf"], default="woff2")

    args = parser.parse_args()

    input_path = args.input

    if args.preset == "custom":
        if not args.unicodes:
            print("Error: --unicodes required for custom preset.")
            return
        unicode_range = args.unicodes
    else:
        unicode_range = PRESETS[args.preset]

    base_name = os.path.splitext(os.path.basename(input_path))[0]
    output_path = f"{base_name}-{args.preset}.{args.format}"

    original_size = os.path.getsize(input_path)
    original_glyphs = count_glyphs(input_path)

    print("Original glyphs:", original_glyphs)
    print("Original size:", format_size(original_size))

    cmd = [
        "pyftsubset",
        input_path,
        f"--output-file={output_path}",
        f"--unicodes={unicode_range}",
        "--layout-features=*",
        "--no-hinting",
    ]

    if args.format == "woff2":
        cmd.append("--flavor=woff2")

    subprocess.run(cmd, check=True)

    new_size = os.path.getsize(output_path)
    new_glyphs = count_glyphs(output_path)

    print("\nSubset glyphs:", new_glyphs)
    print("Subset size:", format_size(new_size))

    reduction = 100 * (1 - new_size / original_size)
    print(f"Size reduction: {reduction:.1f}%")
    print("Output written to:", output_path)


if __name__ == "__main__":
    main()