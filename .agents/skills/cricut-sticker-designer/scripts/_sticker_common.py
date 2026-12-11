"""Shared cross-platform image, SVG rendering, and morphology helpers."""

from __future__ import annotations

import io
import math
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Tuple

import numpy as np
from PIL import Image
from scipy import ndimage


def save_png_with_dpi(img: Image.Image, out_path: str | Path, dpi: float = 300.0) -> None:
    """Save an RGBA PIL Image as a PNG with explicit DPI metadata."""
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    rgba = img.convert("RGBA") if img.mode != "RGBA" else img
    rgba.save(out, format="PNG", dpi=(float(dpi), float(dpi)))


def _render_svg_resvg(svg_path: Path, width: int, height: int) -> Image.Image:
    import resvg_py  # type: ignore

    png_bytes = resvg_py.svg_to_bytes(
        svg_path=str(svg_path),
        width=width,
        height=height,
    )
    return Image.open(io.BytesIO(png_bytes)).convert("RGBA")


def _render_svg_playwright(svg_path: Path, width: int, height: int) -> Image.Image:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = None
        last_err: Exception | None = None
        for launch_kwargs in ({}, {"channel": "msedge"}, {"channel": "chrome"}):
            try:
                browser = p.chromium.launch(**launch_kwargs)
                break
            except Exception as exc:  # pragma: no cover - fallback chain
                last_err = exc
        if browser is None:
            raise RuntimeError(f"Could not launch Chromium/Edge/Chrome via Playwright: {last_err}")

        try:
            page = browser.new_page(
                viewport={"width": int(width), "height": int(height)},
                device_scale_factor=1,
            )
            page.goto(svg_path.resolve().as_uri(), wait_until="load")
            page.evaluate(
                """({w, h}) => {
                    const svg = document.querySelector('svg');
                    if (!svg) throw new Error('No <svg> root element found');
                    if (!svg.getAttribute('viewBox')) {
                        const rect = svg.getBoundingClientRect();
                        const vbW = rect.width || w;
                        const vbH = rect.height || h;
                        svg.setAttribute('viewBox', `0 0 ${vbW} ${vbH}`);
                    }
                    svg.setAttribute('width', String(w));
                    svg.setAttribute('height', String(h));
                    svg.style.display = 'block';
                    document.documentElement.style.margin = '0';
                    document.documentElement.style.padding = '0';
                    document.documentElement.style.background = 'transparent';
                    if (document.body) {
                        document.body.style.margin = '0';
                        document.body.style.padding = '0';
                        document.body.style.background = 'transparent';
                    }
                }""",
                {"w": int(width), "h": int(height)},
            )
            png_bytes = page.screenshot(omit_background=True, full_page=False)
            return Image.open(io.BytesIO(png_bytes)).convert("RGBA")
        finally:
            browser.close()


def _render_svg_cairosvg(svg_path: Path, width: int, height: int) -> Image.Image:
    import cairosvg  # type: ignore

    png_bytes = cairosvg.svg2png(
        url=str(svg_path),
        output_width=int(width),
        output_height=int(height),
    )
    return Image.open(io.BytesIO(png_bytes)).convert("RGBA")


def _render_svg_macos_swift(svg_path: Path, width: int, height: int) -> Image.Image:
    swift_script = Path(__file__).with_name("svg2png.swift")
    if not swift_script.exists():
        raise FileNotFoundError(f"Fallback Swift script not found: {swift_script}")
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_png = Path(tmpdir) / "out.png"
        subprocess.run(
            ["swift", str(swift_script), str(svg_path), str(tmp_png), str(width), str(height)],
            check=True,
        )
        with Image.open(tmp_png) as img:
            return img.convert("RGBA")


def render_svg_to_image(svg_path: str | Path, width: int, height: int) -> Image.Image:
    """Rasterize an SVG file to an exact-size RGBA PIL Image across platforms."""
    path = Path(svg_path)
    errors: list[str] = []

    backends = [
        ("resvg_py", _render_svg_resvg),
        ("playwright", _render_svg_playwright),
        ("cairosvg", _render_svg_cairosvg),
    ]
    if sys.platform == "darwin":
        backends.append(("macos_swift", _render_svg_macos_swift))

    for name, fn in backends:
        try:
            img = fn(path, width, height)
            if img.size != (width, height):
                img = img.resize((width, height), Image.Resampling.LANCZOS)
            return img
        except Exception as exc:
            errors.append(f"{name}: {exc}")

    raise RuntimeError(
        f"Failed to rasterize SVG '{path}'. Install 'playwright' (plus `playwright install chromium` "
        f"or Edge/Chrome) or 'resvg-py'. Details:\n  - " + "\n  - ".join(errors)
    )


def load_image_rgba(
    path: str | Path,
    width: int | None = None,
    height: int | None = None,
) -> Image.Image:
    """Load an SVG or raster image as RGBA, optionally sized to (width, height)."""
    src = Path(path)
    if src.suffix.lower() == ".svg":
        if width is None or height is None:
            raise ValueError("Width and height are required when loading an SVG")
        return render_svg_to_image(src, width, height)

    with Image.open(src) as img:
        rgba = img.convert("RGBA")
        if width is not None and height is not None and rgba.size != (width, height):
            rgba = rgba.resize((width, height), Image.Resampling.LANCZOS)
        return rgba


def flood_fill_outside(blocked: np.ndarray) -> np.ndarray:
    """Return boolean mask of pixels in `~blocked` reachable from any image border (4-connected)."""
    free = ~blocked
    labeled, _ = ndimage.label(free)
    border_labels = np.unique(
        np.concatenate([labeled[0, :], labeled[-1, :], labeled[:, 0], labeled[:, -1]])
    )
    border_labels = border_labels[border_labels != 0]
    if border_labels.size == 0:
        return np.zeros_like(blocked, dtype=bool)
    return np.isin(labeled, border_labels)


def largest_connected_component(mask: np.ndarray) -> Tuple[np.ndarray, int]:
    """Return (largest_component_mask, total_component_count) using 4-connectivity."""
    labeled, num = ndimage.label(mask)
    if num == 0:
        return np.zeros_like(mask, dtype=bool), 0
    counts = np.bincount(labeled.ravel())
    counts[0] = 0
    main_id = int(np.argmax(counts))
    return labeled == main_id, int(num)


def measure_edge_roughness(alpha: np.ndarray) -> dict:
    """Measure cutline perimeter jitter and alpha connectivity for Cricut QA."""
    op = alpha > 128
    edge = op & ndimage.binary_dilation(~op)
    sdf = ndimage.distance_transform_edt(op) - ndimage.distance_transform_edt(~op)
    sdf3 = ndimage.gaussian_filter(sdf, sigma=3.0)
    j3 = np.abs(sdf[edge] - sdf3[edge])
    opaque_components = int(ndimage.label(alpha > 0)[1])
    bg_components = int(ndimage.label(alpha == 0)[1])
    return {
        "edge_px": int(edge.sum()),
        "j3_p95": float(np.percentile(j3, 95)) if j3.size else 0.0,
        "j3_max": float(j3.max()) if j3.size else 0.0,
        "opaque_components": opaque_components,
        "bg_components": bg_components,
    }


def smooth_cricut_contour(
    arr: np.ndarray,
    dpi: float = 300.0,
    r_close: float | None = None,
    r_open: float | None = None,
    sigma: float | None = None,
    rim_width: float | None = None,
) -> tuple[np.ndarray, dict]:
    """Smooth outer sticker cutline using padded Euclidean closing/opening + continuous SDF."""
    scale = float(dpi) / 600.0
    rc = float(r_close) if r_close is not None else max(4.0, round(28.0 * scale, 2))
    ro = float(r_open) if r_open is not None else max(2.0, round(10.0 * scale, 2))
    sig = float(sigma) if sigma is not None else max(2.0, round(12.0 * scale, 2))

    alpha = arr[:, :, 3]
    before_m = measure_edge_roughness(alpha)
    orig_op = alpha > 128
    if not np.any(orig_op):
        return arr.copy(), {
            "before": before_m,
            "after": before_m,
            "min_bw": 0.0,
            "r_close": rc,
            "r_open": ro,
            "sigma": sig,
            "rim_width": 0.0,
            "touches_canvas": False,
        }

    orig_dbg = ndimage.distance_transform_edt(orig_op)
    min_rgb = arr[:, :, :3].min(axis=2)
    art = orig_op & (min_rgb < 235) & (orig_dbg > max(4.0, 8.0 * scale))
    dist_to_art = (
        ndimage.distance_transform_edt(~art)
        if np.any(art)
        else np.full(alpha.shape, np.inf, dtype=np.float64)
    )

    pad = int(math.ceil(max(rc, ro) + sig * 4.0 + 16))
    p = np.pad(orig_op, pad, mode="constant", constant_values=False)

    if rc > 0:
        p = ndimage.distance_transform_edt(~p) <= rc
        p = ndimage.distance_transform_edt(p) > rc
        p = ndimage.binary_fill_holes(p)

    if ro > 0:
        p = ndimage.distance_transform_edt(p) > ro
        p = ndimage.distance_transform_edt(~p) <= ro

    p, _ = largest_connected_component(p)
    p = ndimage.binary_fill_holes(p)

    sdf = ndimage.distance_transform_edt(p) - ndimage.distance_transform_edt(~p)
    sdf_s = ndimage.gaussian_filter(sdf, sigma=sig)
    sdf_c = sdf_s[pad:-pad, pad:-pad]

    gy, gx = np.gradient(sdf_c)
    gmag = np.maximum(np.hypot(gx, gy), 1e-6)
    final_alpha = np.clip(np.round((0.5 + sdf_c / gmag) * 255.0), 0, 255).astype(np.uint8)

    op_lbl, op_n = ndimage.label(final_alpha > 0)
    if op_n > 1:
        sizes = np.bincount(op_lbl.ravel())
        sizes[0] = 0
        final_alpha[op_lbl != sizes.argmax()] = 0

    bg_lbl, bg_n = ndimage.label(final_alpha == 0)
    if bg_n > 1:
        sizes = np.bincount(bg_lbl.ravel())
        sizes[0] = 0
        main_bg = sizes.argmax()
        final_alpha[(final_alpha == 0) & (bg_lbl != main_bg)] = 255

    new_op = final_alpha > 128
    new_edge = new_op & ndimage.binary_dilation(~new_op)
    min_bw = float(dist_to_art[new_edge].min()) if (np.any(art) and np.any(new_edge)) else 0.0
    rw = float(rim_width) if rim_width is not None else max(4.0, min_bw - max(4.0, 6.0 * scale))

    dist_from_new_bg = ndimage.distance_transform_edt(final_alpha > 0)
    art_buf = max(2.0, 4.0 * scale)
    purify = (final_alpha > 0) & ((alpha < 255) | ((dist_from_new_bg <= rw) & (dist_to_art > art_buf)))

    out = arr.copy()
    out[:, :, 3] = final_alpha
    out[purify, :3] = 255
    out[final_alpha == 0, :3] = 0

    after_m = measure_edge_roughness(final_alpha)
    touches_canvas = bool(
        final_alpha[0, :].any()
        or final_alpha[-1, :].any()
        or final_alpha[:, 0].any()
        or final_alpha[:, -1].any()
    )
    return out, {
        "before": before_m,
        "after": after_m,
        "min_bw": min_bw,
        "r_close": rc,
        "r_open": ro,
        "sigma": sig,
        "rim_width": rw,
        "touches_canvas": touches_canvas,
    }
