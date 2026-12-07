"""Compute a smooth closed SVG die-cut contour path (M ... C ... Z) from an SVG or PNG."""

from __future__ import annotations

import math
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _sticker_common import flood_fill_outside, load_image_rgba

Pt = Tuple[float, float]
Key = Tuple[int, int]

_EDGE_TABLE: Dict[int, Tuple[Tuple[str, str], ...]] = {
    1: (("L", "B"),),
    2: (("B", "R"),),
    3: (("L", "R"),),
    4: (("R", "T"),),
    5: (("L", "T"), ("R", "B")),
    6: (("B", "T"),),
    7: (("L", "T"),),
    8: (("T", "L"),),
    9: (("T", "B"),),
    10: (("T", "R"), ("B", "L")),
    11: (("T", "R"),),
    12: (("R", "L"),),
    13: (("R", "B"),),
    14: (("B", "L"),),
}


def _interp(x1: float, y1: float, v1: float, x2: float, y2: float, v2: float, iso: float = 0.5) -> Pt:
    denom = v2 - v1
    if abs(denom) < 1e-9:
        return ((x1 + x2) * 0.5, (y1 + y2) * 0.5)
    t = max(0.0, min(1.0, (iso - v1) / denom))
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def _quant_key(pt: Pt) -> Key:
    return (int(round(pt[0] * 100.0)), int(round(pt[1] * 100.0)))


def _marching_squares_loops(field: np.ndarray, iso: float = 0.5) -> List[List[Pt]]:
    v0 = field[:-1, :-1]
    v1 = field[:-1, 1:]
    v2 = field[1:, 1:]
    v3 = field[1:, :-1]

    cases = (
        ((v0 >= iso).astype(np.uint8) << 3)
        | ((v1 >= iso).astype(np.uint8) << 2)
        | ((v2 >= iso).astype(np.uint8) << 1)
        | (v3 >= iso).astype(np.uint8)
    )
    ys, xs = np.nonzero((cases != 0) & (cases != 15))

    adj: Dict[Key, List[Tuple[Key, Pt, Pt]]] = defaultdict(list)
    for y_i, x_i in zip(ys.tolist(), xs.tolist()):
        idx = int(cases[y_i, x_i])
        fx, fy = float(x_i), float(y_i)
        c0 = float(v0[y_i, x_i])
        c1 = float(v1[y_i, x_i])
        c2 = float(v2[y_i, x_i])
        c3 = float(v3[y_i, x_i])
        edges = {
            "T": _interp(fx, fy, c0, fx + 1.0, fy, c1, iso),
            "R": _interp(fx + 1.0, fy, c1, fx + 1.0, fy + 1.0, c2, iso),
            "B": _interp(fx, fy + 1.0, c3, fx + 1.0, fy + 1.0, c2, iso),
            "L": _interp(fx, fy, c0, fx, fy + 1.0, c3, iso),
        }
        for e_start, e_end in _EDGE_TABLE[idx]:
            a, b = edges[e_start], edges[e_end]
            ka, kb = _quant_key(a), _quant_key(b)
            if ka != kb:
                adj[ka].append((kb, a, b))

    loops: List[List[Pt]] = []
    while adj:
        first_key = next(iter(adj))
        cur_key = first_key
        loop: List[Pt] = []
        while cur_key in adj and adj[cur_key]:
            edge = adj[cur_key].pop(0)
            if not adj[cur_key]:
                del adj[cur_key]
            loop.append(edge[1])
            cur_key = edge[0]
            if cur_key == first_key:
                break
        if len(loop) >= 8:
            loops.append(loop)
    return loops


def _smooth_and_resample(pts: List[Pt]) -> List[Pt]:
    for _ in range(6):
        n = len(pts)
        pts = [
            (
                0.25 * pts[(i - 1) % n][0] + 0.5 * pts[i][0] + 0.25 * pts[(i + 1) % n][0],
                0.25 * pts[(i - 1) % n][1] + 0.5 * pts[i][1] + 0.25 * pts[(i + 1) % n][1],
            )
            for i in range(n)
        ]

    m = len(pts)
    total_len = sum(
        math.hypot(pts[(i + 1) % m][0] - pts[i][0], pts[(i + 1) % m][1] - pts[i][1])
        for i in range(m)
    )
    target_steps = max(24, int(round(total_len / 16.0)))
    step_len = total_len / float(target_steps)

    resampled: List[Pt] = [pts[0]]
    cur_idx = 0
    seg_start, seg_end = pts[0], pts[1 % m]
    seg_len = max(1e-6, math.hypot(seg_end[0] - seg_start[0], seg_end[1] - seg_start[1]))
    dist_along = 0.0

    for _ in range(1, target_steps):
        need = step_len
        while need > (seg_len - dist_along):
            need -= seg_len - dist_along
            cur_idx = (cur_idx + 1) % m
            seg_start, seg_end = pts[cur_idx], pts[(cur_idx + 1) % m]
            seg_len = max(1e-6, math.hypot(seg_end[0] - seg_start[0], seg_end[1] - seg_start[1]))
            dist_along = 0.0
        dist_along += need
        t = dist_along / seg_len
        resampled.append(
            (
                seg_start[0] + t * (seg_end[0] - seg_start[0]),
                seg_start[1] + t * (seg_end[1] - seg_start[1]),
            )
        )
    return resampled


def _to_bezier_path(pts: List[Pt]) -> str:
    n = len(pts)
    parts = [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"]
    tension = 1.0 / 6.0
    for i in range(n):
        p0 = pts[(i - 1) % n]
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n]
        c1x = p1[0] + (p2[0] - p0[0]) * tension
        c1y = p1[1] + (p2[1] - p0[1]) * tension
        c2x = p2[0] - (p3[0] - p1[0]) * tension
        c2y = p2[1] - (p3[1] - p1[1]) * tension
        parts.append(f"C {c1x:.2f} {c1y:.2f} {c2x:.2f} {c2y:.2f} {p2[0]:.2f} {p2[1]:.2f}")
    parts.append("Z")
    return " ".join(parts)


def main() -> int:
    if len(sys.argv) < 5:
        print("Usage: diecut_contour.py <artwork.svg|png> <w> <h> <offsetPx>", file=sys.stderr)
        return 1

    try:
        w = int(sys.argv[2])
        h = int(sys.argv[3])
        offset = float(sys.argv[4])
    except ValueError:
        print("Usage: diecut_contour.py <artwork.svg|png> <w> <h> <offsetPx>", file=sys.stderr)
        return 1

    rgba = load_image_rgba(sys.argv[1], width=w, height=h)
    alpha = np.array(rgba, dtype=np.uint8)[:, :, 3]
    mask = alpha > 20

    dist = ndimage.distance_transform_edt(~mask)
    dilated = dist <= offset
    outside = flood_fill_outside(dilated)
    field = (~outside).astype(np.float64)

    for _ in range(3):
        nxt = np.zeros_like(field)
        nxt[1:-1, 1:-1] = (
            field[:-2, :-2]
            + field[:-2, 1:-1]
            + field[:-2, 2:]
            + field[1:-1, :-2]
            + field[1:-1, 1:-1]
            + field[1:-1, 2:]
            + field[2:, :-2]
            + field[2:, 1:-1]
            + field[2:, 2:]
        ) / 9.0
        field = nxt

    loops = _marching_squares_loops(field, iso=0.5)
    if not loops:
        print("No contour loop found", file=sys.stderr)
        return 4

    main_loop = max(loops, key=len)
    resampled = _smooth_and_resample(main_loop)
    print(_to_bezier_path(resampled))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
