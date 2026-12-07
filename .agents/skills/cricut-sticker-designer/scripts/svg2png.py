"""Rasterize an SVG file to an exact-size transparent PNG with DPI metadata."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sticker_common import render_svg_to_image, save_png_with_dpi


def main() -> int:
    if len(sys.argv) < 5:
        print("Usage: svg2png.py <input.svg> <output.png> <widthPx> <heightPx> [dpi]", file=sys.stderr)
        return 1

    in_path = sys.argv[1]
    out_path = sys.argv[2]
    try:
        width_px = int(sys.argv[3])
        height_px = int(sys.argv[4])
        dpi = float(sys.argv[5]) if len(sys.argv) >= 6 else 300.0
    except ValueError:
        print("Usage: svg2png.py <input.svg> <output.png> <widthPx> <heightPx> [dpi]", file=sys.stderr)
        return 1

    img = render_svg_to_image(in_path, width_px, height_px)
    save_png_with_dpi(img, out_path, dpi=dpi)
    print(f"Wrote {out_path} ({width_px}x{height_px} @ {int(dpi)} DPI)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
