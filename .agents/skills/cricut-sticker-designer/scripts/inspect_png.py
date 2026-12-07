"""Cross-platform PNG QA inspector (replaces macOS `sips` dimension/DPI/alpha checks)."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: inspect_png.py <image.png> [<image2.png> ...]", file=sys.stderr)
        return 1

    for raw in sys.argv[1:]:
        p = Path(raw)
        with Image.open(p) as img:
            w, h = img.size
            dpi = img.info.get("dpi")
            dpi_str = f"{dpi[0]:.1f}x{dpi[1]:.1f}" if dpi else "unset"
            has_alpha = "A" in img.getbands()
            alpha_range = "n/a"
            if has_alpha:
                a = np.array(img.getchannel("A"))
                alpha_range = f"min={int(a.min())}, max={int(a.max())}"
            print(f"{p}: {w}x{h} px | mode={img.mode} | dpi={dpi_str} | hasAlpha={has_alpha} ({alpha_range})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
