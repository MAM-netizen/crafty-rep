"""Segment artwork from white-shadow or checkerboard backgrounds and rebuild a clean white vinyl rim."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sticker_common import flood_fill_outside, load_image_rgba, save_png_with_dpi


def main() -> int:
    if len(sys.argv) < 3:
        print("Usage: rebuild_white_border.py <in.png|jpg> <out.png> [radiusPx]", file=sys.stderr)
        return 1

    in_path, out_path = sys.argv[1], sys.argv[2]
    rad = float(sys.argv[3]) if len(sys.argv) >= 4 else 52.0

    rgba = load_image_rgba(in_path)
    arr = np.array(rgba, dtype=np.uint8)
    h, w, _ = arr.shape

    r = arr[:, :, 0].astype(np.int16)
    g = arr[:, :, 1].astype(np.int16)
    b = arr[:, :, 2].astype(np.int16)
    a_in = arr[:, :, 3]
    mn = np.minimum(np.minimum(r, g), b)
    mx = np.maximum(np.maximum(r, g), b)

    art = (a_in > 20) & ((mx < 130) | ((mx - mn) > 24))
    if not np.any(art):
        print(f"No artwork pixels detected in {in_path}", file=sys.stderr)
        return 2

    dist = ndimage.distance_transform_edt(~art)
    dilated = dist <= rad
    outside = flood_fill_outside(dilated)
    inside = ~outside

    ys, xs = np.nonzero(inside)
    pad = 16
    x0, y0 = max(0, int(xs.min()) - pad), max(0, int(ys.min()) - pad)
    x1, y1 = min(w - 1, int(xs.max()) + pad), min(h - 1, int(ys.max()) + pad)

    sub_in = arr[y0 : y1 + 1, x0 : x1 + 1]
    sub_dist = dist[y0 : y1 + 1, x0 : x1 + 1]
    sub_out = outside[y0 : y1 + 1, x0 : x1 + 1]

    out = np.zeros_like(sub_in)
    sub_inside = ~sub_out

    alpha = np.clip(np.round((rad + 0.5 - sub_dist) * 255.0), 0, 255).astype(np.uint8)
    white_rim = sub_inside & (sub_dist > 4.0)
    artwork_area = sub_inside & (sub_dist <= 4.0)

    out[white_rim, :3] = 255
    out[white_rim, 3] = alpha[white_rim]
    out[artwork_area, :3] = sub_in[artwork_area, :3]
    out[artwork_area, 3] = alpha[artwork_area]

    cw, ch = out.shape[1], out.shape[0]
    save_png_with_dpi(Image.fromarray(out, mode="RGBA"), out_path, dpi=300.0)
    print(f"Clean {out_path}: {cw}x{ch}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
