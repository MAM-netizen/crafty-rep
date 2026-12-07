"""Shared cross-platform image, SVG rendering, and morphology helpers."""

from __future__ import annotations

import io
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
