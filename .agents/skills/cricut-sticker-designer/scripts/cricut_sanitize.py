"""Keep only the largest connected opaque region, smooth cutlines for Cricut, and embed DPI metadata."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sticker_common import (
    largest_connected_component,
    load_image_rgba,
    save_png_with_dpi,
    smooth_cricut_contour,
)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sanitize sticker alpha, smooth cutline contours for Cricut, and embed DPI metadata."
    )
    parser.add_argument("input_png", help="Source sticker PNG")
    parser.add_argument("output_png", help="Destination sanitized PNG")
    parser.add_argument("dpi", nargs="?", type=float, default=300.0, help="Target DPI metadata (default: 300)")
    parser.add_argument("--no-smooth", action="store_true", help="Skip Euclidean + SDF contour smoothing")
    parser.add_argument("--r-close", type=float, default=None, help="Euclidean closing radius in px")
    parser.add_argument("--r-open", type=float, default=None, help="Euclidean opening radius in px")
    parser.add_argument("--sigma", type=float, default=None, help="SDF Gaussian smoothing sigma in px")
    parser.add_argument("--rim-width", type=float, default=None, help="Outer #FFFFFF rim purify width in px")
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    in_path, out_path, dpi = args.input_png, args.output_png, float(args.dpi)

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

    if args.no_smooth:
        edge_mask = main_mask & (arr[:, :, 3] < 240)
        arr[edge_mask, :3] = 255
        save_png_with_dpi(Image.fromarray(arr, mode="RGBA"), out_path, dpi=dpi)
        print(f"Sanitized {out_path}: {w}x{h}, components={comp_count}, strayPixelsRemoved={removed}")
        return 0

    smoothed, info = smooth_cricut_contour(
        arr,
        dpi=dpi,
        r_close=args.r_close,
        r_open=args.r_open,
        sigma=args.sigma,
        rim_width=args.rim_width,
    )
    if info["touches_canvas"]:
        print(f"Warning: smoothed silhouette touches canvas border in {out_path}", file=sys.stderr)

    save_png_with_dpi(Image.fromarray(smoothed, mode="RGBA"), out_path, dpi=dpi)
    b, a = info["before"], info["after"]
    print(
        f"Sanitized {out_path}: {w}x{h}, dpi={dpi:.0f}, strayPixelsRemoved={removed}, "
        f"smooth(rc={info['r_close']}, ro={info['r_open']}, sig={info['sigma']}), "
        f"edge={b['edge_px']}->{a['edge_px']}px, j3_max={b['j3_max']:.2f}->{a['j3_max']:.2f}px, "
        f"min_bw={info['min_bw']:.1f}px, comps={a['opaque_components']}/{a['bg_components']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
