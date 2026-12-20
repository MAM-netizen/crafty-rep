from collections import deque
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw"
CUTOUTS_DIR = BASE_DIR / "cutouts"
PREVIEW_PATH = BASE_DIR / "preview-all-6-stickers.png"

FONT_BOLD_PATH = (
    BASE_DIR.parent
    / "christmas-vinyl-stickers"
    / "assets"
    / "fonts"
    / "Poppins-Bold.ttf"
)
FONT_REG_PATH = (
    BASE_DIR.parent
    / "christmas-vinyl-stickers"
    / "assets"
    / "fonts"
    / "Poppins-Regular.ttf"
)

STICKERS = [
    ("01-dasurv-ko-to.png", "DASURV KO 'TO"),
    ("02-nabudol-na-naman.png", "NABUDOL NA NAMAN"),
    ("03-lutang-na-naman.png", "LUTANG NA NAMAN"),
    ("04-eme-lang.png", "EME LANG!"),
    ("05-omsim.png", "OMSIM!"),
    ("06-awit-lods.png", "AWIT, LODS"),
]

CANVAS_SIZE = 1200
MAX_FIT = 1040
BG_TOLERANCE = 32.0
WHITE_STOP = 230
FRINGE_DIST = 110.0


def load_font(path: Path, size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        if path.exists():
            return ImageFont.truetype(str(path), size)
    except OSError:
        pass
    return ImageFont.load_default()


def color_dist(c1: tuple[int, int, int], c2: tuple[float, float, float]) -> float:
    return (
        (c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2 + (c1[2] - c2[2]) ** 2
    ) ** 0.5


def sample_corner_bg(img: Image.Image, patch: int = 16) -> tuple[float, float, float]:
    w, h = img.size
    px = img.load()
    rs, gs, bs = [], [], []
    corners = [
        (0, 0),
        (max(0, w - patch), 0),
        (0, max(0, h - patch)),
        (max(0, w - patch), max(0, h - patch)),
    ]
    for cx, cy in corners:
        for y in range(cy, min(h, cy + patch)):
            for x in range(cx, min(w, cx + patch)):
                r, g, b = px[x, y][:3]
                rs.append(r)
                gs.append(g)
                bs.append(b)
    rs.sort()
    gs.sort()
    bs.sort()
    mid = len(rs) // 2
    return (float(rs[mid]), float(gs[mid]), float(bs[mid]))


def remove_background_bfs(img: Image.Image) -> tuple[Image.Image, tuple[float, float, float], float]:
    rgb = img.convert("RGB")
    w, h = rgb.size
    bg = sample_corner_bg(rgb)
    rgba = rgb.convert("RGBA")
    px = rgba.load()

    visited = bytearray(w * h)
    removed = bytearray(w * h)
    q: deque[tuple[int, int]] = deque()

    def try_seed(x: int, y: int) -> None:
        idx = y * w + x
        if visited[idx]:
            return
        r, g, b, _ = px[x, y]
        if r > WHITE_STOP and g > WHITE_STOP and b > WHITE_STOP:
            return
        if color_dist((r, g, b), bg) <= BG_TOLERANCE:
            visited[idx] = 1
            q.append((x, y))

    for x in range(w):
        try_seed(x, 0)
        try_seed(x, h - 1)
    for y in range(h):
        try_seed(0, y)
        try_seed(w - 1, y)

    while q:
        x, y = q.popleft()
        idx = y * w + x
        removed[idx] = 1
        px[x, y] = (px[x, y][0], px[x, y][1], px[x, y][2], 0)

        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                nidx = ny * w + nx
                if not visited[nidx]:
                    visited[nidx] = 1
                    r, g, b, _ = px[nx, ny]
                    if r > WHITE_STOP and g > WHITE_STOP and b > WHITE_STOP:
                        continue
                    if color_dist((r, g, b), bg) <= BG_TOLERANCE:
                        q.append((nx, ny))

    # Single 1-pixel fringe cleanup pass on boundary semi-gray pixels (anti-aliased JPEG transition)
    to_clear = []
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            idx = y * w + x
            if removed[idx]:
                continue
            r, g, b, _ = px[x, y]
            # Never touch bright white die-cut rim pixels
            if r > WHITE_STOP and g > WHITE_STOP and b > WHITE_STOP:
                continue
            # Check if adjacent to a removed background pixel
            if (
                removed[idx - 1]
                or removed[idx + 1]
                or removed[idx - w]
                or removed[idx + w]
            ):
                # Only remove low-saturation gray-ish transition pixels leaning toward bg
                sat = max(r, g, b) - min(r, g, b)
                if sat < 28 and color_dist((r, g, b), bg) <= FRINGE_DIST:
                    to_clear.append((x, y))

    for x, y in to_clear:
        px[x, y] = (px[x, y][0], px[x, y][1], px[x, y][2], 0)

    # Also softly feather tiny anti-aliased edge transition into pure white for a crisp white vinyl rim
    alpha_mask = rgba.split()[3]
    alpha_px = alpha_mask.load()
    for x, y in to_clear:
        alpha_px[x, y] = 0
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if alpha_px[x, y] == 255:
                if (
                    alpha_px[x - 1, y] == 0
                    or alpha_px[x + 1, y] == 0
                    or alpha_px[x, y - 1] == 0
                    or alpha_px[x, y + 1] == 0
                ):
                    r, g, b, _ = px[x, y]
                    # If it's a bright anti-aliased gray pixel on the outer white border, brighten to pure white
                    if r > 180 and g > 180 and b > 180 and (max(r, g, b) - min(r, g, b)) < 20:
                        px[x, y] = (255, 255, 255, 255)

    total = w * h
    transparent_count = sum(1 for i in range(total) if px[i % w, i // w][3] == 0)
    transparent_pct = (transparent_count / total) * 100.0
    return rgba, bg, transparent_pct


def fit_to_canvas(rgba: Image.Image) -> tuple[Image.Image, tuple[int, int]]:
    bbox = rgba.getbbox()
    if bbox is None:
        raise ValueError("Image became completely transparent!")
    cropped = rgba.crop(bbox)
    cw, ch = cropped.size
    scale = min(MAX_FIT / cw, MAX_FIT / ch)
    nw = max(1, int(round(cw * scale)))
    nh = max(1, int(round(ch * scale)))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (CANVAS_SIZE, CANVAS_SIZE), (0, 0, 0, 0))
    ox = (CANVAS_SIZE - nw) // 2
    oy = (CANVAS_SIZE - nh) // 2
    canvas.paste(resized, (ox, oy), resized)
    return canvas, (cw, ch)


def render_preview(cutout_paths: list[tuple[Path, str, str]]) -> None:
    cols, rows = 3, 2
    board_w, board_h = 2400, 1780
    header_h = 190
    pad_x = 90
    pad_y = 40
    gap_x = 60
    gap_y = 50
    cell_w = (board_w - 2 * pad_x - (cols - 1) * gap_x) // cols
    cell_h = (board_h - header_h - 2 * pad_y - (rows - 1) * gap_y) // rows

    board = Image.new("RGBA", (board_w, board_h), (58, 61, 69, 255))
    draw = ImageDraw.Draw(board)

    # Subtle top accent bar using sticker set palette dots
    palette_dots = [
        (168, 198, 134),  # matcha
        (246, 223, 140),  # butter yellow
        (159, 180, 232),  # periwinkle
        (243, 156, 130),  # coral peach
        (250, 247, 240),  # warm cream
    ]
    title_font = load_font(FONT_BOLD_PATH, 54)
    sub_font = load_font(FONT_REG_PATH, 26)
    label_font = load_font(FONT_BOLD_PATH, 28)
    file_font = load_font(FONT_REG_PATH, 20)

    title = "PINOY SLANG DIE-CUT STICKERS — LO-FI DOODLE SET (6 PCS)"
    tb = draw.textbbox((0, 0), title, font=title_font)
    tw = tb[2] - tb[0]
    draw.text(((board_w - tw) // 2, 52), title, fill=(250, 247, 240), font=title_font)

    subtitle = "Transparent 1200×1200 RGBA PNG Cutouts · 300 DPI · Unified White Die-Cut Border"
    sb = draw.textbbox((0, 0), subtitle, font=sub_font)
    sw = sb[2] - sb[0]
    draw.text(((board_w - sw) // 2, 124), subtitle, fill=(208, 212, 222), font=sub_font)

    # Small palette dots flanking subtitle
    dot_r = 7
    left_x = (board_w - sw) // 2 - 28
    right_x = (board_w + sw) // 2 + 28
    for i, col in enumerate(palette_dots):
        draw.ellipse(
            (left_x - i * 22 - dot_r, 139 - dot_r, left_x - i * 22 + dot_r, 139 + dot_r),
            fill=col,
        )
        draw.ellipse(
            (right_x + i * 22 - dot_r, 139 - dot_r, right_x + i * 22 + dot_r, 139 + dot_r),
            fill=col,
        )

    for idx, (path, fname, title_text) in enumerate(cutout_paths):
        r = idx // cols
        c = idx % cols
        x0 = pad_x + c * (cell_w + gap_x)
        y0 = header_h + pad_y + r * (cell_h + gap_y)

        # Card backdrop slightly lighter/darker slate so white borders pop unmistakably
        draw.rounded_rectangle(
            (x0, y0, x0 + cell_w, y0 + cell_h),
            radius=28,
            fill=(74, 78, 88, 255),
            outline=(98, 103, 115, 255),
            width=2,
        )

        sticker = Image.open(path).convert("RGBA")
        max_sticker = min(cell_w - 60, cell_h - 130)
        sticker_thumb = sticker.resize((max_sticker, max_sticker), Image.Resampling.LANCZOS)

        sx = x0 + (cell_w - max_sticker) // 2
        sy = y0 + 26 + (cell_h - 120 - max_sticker) // 2

        # Soft drop shadow ONLY on preview card so white die-cut rim reads physically
        shadow_alpha = sticker_thumb.split()[3].filter(ImageFilter.GaussianBlur(12))
        shadow = Image.new("RGBA", sticker_thumb.size, (18, 20, 26, 130))
        shadow.putalpha(shadow_alpha.point(lambda a: int(a * 0.45)))
        board.alpha_composite(shadow, (sx, sy + 10))
        board.alpha_composite(sticker_thumb, (sx, sy))

        # Labels underneath
        lb = draw.textbbox((0, 0), title_text, font=label_font)
        lw = lb[2] - lb[0]
        draw.text(
            (x0 + (cell_w - lw) // 2, y0 + cell_h - 86),
            title_text,
            fill=(250, 247, 240),
            font=label_font,
        )

        fb = draw.textbbox((0, 0), fname, font=file_font)
        fw = fb[2] - fb[0]
        draw.text(
            (x0 + (cell_w - fw) // 2, y0 + cell_h - 46),
            fname,
            fill=(186, 192, 206),
            font=file_font,
        )

    board.convert("RGB").save(PREVIEW_PATH, "PNG", dpi=(150, 150))
    print(f"Saved preview contact sheet: {PREVIEW_PATH}")


def main() -> None:
    CUTOUTS_DIR.mkdir(parents=True, exist_ok=True)
    rendered = []
    for fname, label in STICKERS:
        raw_path = RAW_DIR / fname
        out_path = CUTOUTS_DIR / fname
        img = Image.open(raw_path)
        orig_size = img.size
        rgba, bg, transparent_pct = remove_background_bfs(img)
        final_canvas, crop_size = fit_to_canvas(rgba)
        final_canvas.save(out_path, "PNG", dpi=(300, 300))
        print(
            f"{fname}: orig={orig_size[0]}x{orig_size[1]}, "
            f"corner_bg=({bg[0]:.0f},{bg[1]:.0f},{bg[2]:.0f}), "
            f"transparent={transparent_pct:.1f}%, "
            f"crop_bbox={crop_size[0]}x{crop_size[1]} -> {CANVAS_SIZE}x{CANVAS_SIZE} RGBA"
        )
        rendered.append((out_path, fname, label))

    render_preview(rendered)


if __name__ == "__main__":
    main()
