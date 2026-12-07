"""Probe background pixels or extract die-cut stickers from flat beige or white+shadow backgrounds."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sticker_common import flood_fill_outside, load_image_rgba, save_png_with_dpi


def _probe(path: str) -> int:
    rgba = load_image_rgba(path)
    arr = np.array(rgba, dtype=np.uint8)
    h, w, _ = arr.shape
    print(f"{path}: {w}x{h}")
    y = h // 2
    samples = []
    for x in range(0, w // 2, 4):
        r, g, b = int(arr[y, x, 0]), int(arr[y, x, 1]), int(arr[y, x, 2])
        if min(r, g, b) < 252:
            samples.append(f"x={x}:({r},{g},{b})")
            if len(samples) >= 25:
                break
    print("  midline non-252 samples:", " ".join(samples))
    return 0


def _extract_bg_mask(rgb: np.ndarray, mode: str) -> np.ndarray:
    r = rgb[:, :, 0].astype(np.int16)
    g = rgb[:, :, 1].astype(np.int16)
    b = rgb[:, :, 2].astype(np.int16)
    mn = np.minimum(np.minimum(r, g), b)
    mx = np.maximum(np.maximum(r, g), b)

    if mode == "beige":
        # Non-pure-white and non-dark-ink pixels are traversable background
        is_white_rim = (mn >= 238) & ((mx - mn) <= 14)
        is_dark_ink = mx < 165
        return flood_fill_outside(is_white_rim | is_dark_ink)

    # white_shadow: Phase 1 pure white border flood-fill, Phase 2 adjacent gray shadow flood-fill
    phase1 = flood_fill_outside(~(mn >= 247))
    is_shadow = (mn >= 180) & (mn < 247) & ((mx - mn) <= 18)

    shadow_components, _ = ndimage.label(is_shadow)
    touches_phase1 = ndimage.binary_dilation(phase1, structure=ndimage.generate_binary_structure(2, 1))
    seed_labels = np.unique(shadow_components[touches_phase1 & (shadow_components > 0)])
    if seed_labels.size == 0:
        return phase1
    return phase1 | np.isin(shadow_components, seed_labels)


def main() -> int:
    if len(sys.argv) < 3:
        print("Usage: extract_sticker.py probe <in.jpg|png> | extract <in.jpg|png> <out.png> <beige|white_shadow>", file=sys.stderr)
        return 1

    if sys.argv[1] == "probe":
        return _probe(sys.argv[2])

    if sys.argv[1] != "extract" or len(sys.argv) < 5:
        print("Usage: extract_sticker.py extract <in.jpg|png> <out.png> <beige|white_shadow>", file=sys.stderr)
        return 1

    in_path, out_path, mode = sys.argv[2], sys.argv[3], sys.argv[4]
    rgba = load_image_rgba(in_path)
    arr = np.array(rgba, dtype=np.uint8)
    h, w, _ = arr.shape

    bg = _extract_bg_mask(arr[:, :, :3], mode)
    fg = ~bg
    ys, xs = np.nonzero(fg)
    if ys.size == 0:
        print(f"No foreground pixels detected in {in_path}", file=sys.stderr)
        return 2

    bg_count = ndimage.convolve(
        bg.astype(np.uint8),
        np.ones((3, 3), dtype=np.uint8),
        mode="constant",
        cval=0,
    )
    alpha = np.full((h, w), 255, dtype=np.uint8)
    alpha[bg] = 0
    alpha[fg & (bg_count >= 2)] = 225
    alpha[fg & (bg_count >= 4)] = 160

    pad = 12
    x0, y0 = max(0, int(xs.min()) - pad), max(0, int(ys.min()) - pad)
    x1, y1 = min(w - 1, int(xs.max()) + pad), min(h - 1, int(ys.max()) + pad)

    cropped = arr[y0 : y1 + 1, x0 : x1 + 1].copy()
    cropped_alpha = alpha[y0 : y1 + 1, x0 : x1 + 1]
    cropped[cropped_alpha == 0] = 0
    cropped[:, :, 3] = cropped_alpha

    cw, ch = cropped.shape[1], cropped.shape[0]
    save_png_with_dpi(Image.fromarray(cropped, mode="RGBA"), out_path, dpi=300.0)
    print(f"Extracted {out_path}: {cw}x{ch}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
