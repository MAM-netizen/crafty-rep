"""Keep only the largest connected opaque region and write a 300 DPI transparent PNG."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sticker_common import largest_connected_component, load_image_rgba, save_png_with_dpi


def main() -> int:
    if len(sys.argv) < 3:
        print("Usage: cricut_sanitize.py <input.png> <output.png> [dpi]", file=sys.stderr)
        return 1

    in_path, out_path = sys.argv[1], sys.argv[2]
    dpi = float(sys.argv[3]) if len(sys.argv) >= 4 else 300.0

    rgba = load_image_rgba(in_path)
    arr = np.array(rgba, dtype=np.uint8)
    h, w, _ = arr.shape
    alpha = arr[:, :, 3]

    main_mask, comp_count = largest_connected_component(alpha >= 100)
    if comp_count == 0:
        print(f"No opaque component found in {in_path}", file=sys.stderr)
        return 3

    outside = ~main_mask
    removed = int(np.count_nonzero(alpha[outside] > 0))
    arr[outside] = 0

    # Keep clean pure-white anti-aliased edge on semi-transparent perimeter pixels
    edge_mask = main_mask & (alpha < 240)
    arr[edge_mask, :3] = 255

    save_png_with_dpi(Image.fromarray(arr, mode="RGBA"), out_path, dpi=dpi)
    print(f"Sanitized {out_path}: {w}x{h}, components={comp_count}, strayPixelsRemoved={removed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
