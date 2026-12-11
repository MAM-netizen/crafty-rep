"""Cross-platform PNG QA inspector (replaces macOS `sips` dimension/DPI/alpha checks)."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sticker_common import measure_edge_roughness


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
            cutline_info = ""
            if has_alpha:
                a = np.array(img.getchannel("A"))
                a_min, a_max = int(a.min()), int(a.max())
                alpha_range = f"min={a_min}, max={a_max}"
                if a_min == 0 and a_max > 0:
                    m = measure_edge_roughness(a)
                    cutline = (
                        "SMOOTH"
                        if (m["opaque_components"] == 1 and m["bg_components"] == 1 and m["j3_max"] <= 1.5)
                        else "ROUGH"
                    )
                    cutline_info = (
                        f" | comps={m['opaque_components']}/{m['bg_components']} "
                        f"| edge={m['edge_px']}px | jitter={m['j3_p95']:.2f}/{m['j3_max']:.2f}px "
                        f"| cutline={cutline}"
                    )
            print(f"{p}: {w}x{h} px | mode={img.mode} | dpi={dpi_str} | hasAlpha={has_alpha} ({alpha_range}){cutline_info}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
