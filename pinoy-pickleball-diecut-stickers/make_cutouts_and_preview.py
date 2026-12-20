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
    ("01-bawal-sa-kitchen.png", "BAWAL SA KITCHEN!"),
    ("02-last-game-na-talaga.png", "LAST GAME NA TALAGA"),
    ("03-budol-sa-paddle.png", "BUDOL SA PADDLE"),
    ("04-dink-lang-nang-dink.png", "DINK LANG NANG DINK"),
    ("05-open-play-na-naman.png", "OPEN PLAY NA NAMAN"),
    ("06-pasok-yun-lods.png", "PASOK YUN, LODS!"),
]

CANVAS_SIZE = 1200
MAX_FIT = 1040
BG_TOLERANCE = 36.0
WHITE_STOP = 230
FRINGE_DIST = 115.0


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

    def is_bg_like(r: int, g: int, b: int) -> bool:
        if r > WHITE_STOP and g > WHITE_STOP and b > WHITE_STOP:
            return False
        if color_dist((r, g, b), bg) <= BG_TOLERANCE:
            return True
        # Handle faint neutral drop-shadow tint just darker than bg (still well above charcoal ink)
        sat = max(r, g, b) - min(r, g, b)
        lum = (r + g + b) / 3.0
        bg_lum = (bg[0] + bg[1] + bg[2]) / 3.0
        if sat < 24 and (bg_lum - 55.0) <= lum <= (bg_lum + 22.0):
            return True
        return False

    def try_seed(x: int, y: int) -> None:
        idx = y * w + x
        if visited[idx]:
            return
        r, g, b, _ = px[x, y]
        if is_bg_like(r, g, b):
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
                    if is_bg_like(r, g, b):
                        q.append((nx, ny))

    # Single 1-pixel fringe cleanup pass on boundary semi-gray pixels (anti-aliased JPEG transition)
    to_clear = []
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            idx = y * w + x
            if removed[idx]:
                continue
            r, g, b, _ = px[x, y]
            if r > WHITE_STOP and g > WHITE_STOP and b > WHITE_STOP:
                continue
            if (
                removed[idx - 1]
                or removed[idx + 1]
                or removed[idx - w]
                or removed[idx + w]
            ):
                sat = max(r, g, b) - min(r, g, b)
                if sat < 28 and color_dist((r, g, b), bg) <= FRINGE_DIST:
                    to_clear.append((x, y))

    for x, y in to_clear:
        px[x, y] = (px[x, y][0], px[x, y][1], px[x, y][2], 0)

    # Clean outer anti-aliased edge pixels on white die-cut rim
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


def draw_dashed_rounded_rect(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    outline: tuple[int, int, int, int],
    width: int = 3,
    dash: int = 18,
    gap: int = 12,
    pad: int = 24,
) -> None:
    x0, y0, x1, y1 = box[0] + pad, box[1] + pad, box[2] - pad, box[3] - pad
    # Top and bottom dashed edges
    x = x0
    while x < x1:
        xe = min(x + dash, x1)
        draw.line((x, y0, xe, y0), fill=outline, width=width)
        draw.line((x, y1, xe, y1), fill=outline, width=width)
        x += dash + gap
    # Left and right dashed edges
    y = y0
    while y < y1:
        ye = min(y + dash, y1)
        draw.line((x0, y, x0, ye), fill=outline, width=width)
        draw.line((x1, y, x1, ye), fill=outline, width=width)
        y += dash + gap


def render_preview(slots: list[tuple[Path | None, str, str]]) -> None:
    ready_count = sum(1 for p, _, _ in slots if p is not None)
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

    palette_dots = [
        (168, 198, 134),  # matcha
        (246, 223, 140),  # butter yellow
        (159, 180, 232),  # periwinkle
        (243, 156, 130),  # coral peach
        (250, 247, 240),  # warm cream
    ]
    title_font = load_font(FONT_BOLD_PATH, 50)
    sub_font = load_font(FONT_REG_PATH, 26)
    label_font = load_font(FONT_BOLD_PATH, 27)
    file_font = load_font(FONT_REG_PATH, 20)
    ph_badge_font = load_font(FONT_BOLD_PATH, 24)
    ph_title_font = load_font(FONT_BOLD_PATH, 34)
    ph_sub_font = load_font(FONT_REG_PATH, 22)

    status_tag = "(6 PCS)" if ready_count == len(slots) else f"({ready_count}/{len(slots)} READY)"
    title = f"PINOY PICKLEBALL DIE-CUT STICKERS — LO-FI DOODLE SET {status_tag}"
    tb = draw.textbbox((0, 0), title, font=title_font)
    tw = tb[2] - tb[0]
    draw.text(((board_w - tw) // 2, 54), title, fill=(250, 247, 240), font=title_font)

    subtitle = "Transparent 1200×1200 RGBA PNG Cutouts · 300 DPI · Unified White Die-Cut Border"
    sb = draw.textbbox((0, 0), subtitle, font=sub_font)
    sw = sb[2] - sb[0]
    draw.text(((board_w - sw) // 2, 124), subtitle, fill=(208, 212, 222), font=sub_font)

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

    for idx, (path, fname, title_text) in enumerate(slots):
        r = idx // cols
        c = idx % cols
        x0 = pad_x + c * (cell_w + gap_x)
        y0 = header_h + pad_y + r * (cell_h + gap_y)

        if path is not None:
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

            shadow_alpha = sticker_thumb.split()[3].filter(ImageFilter.GaussianBlur(12))
            shadow = Image.new("RGBA", sticker_thumb.size, (18, 20, 26, 130))
            shadow.putalpha(shadow_alpha.point(lambda a: int(a * 0.45)))
            board.alpha_composite(shadow, (sx, sy + 10))
            board.alpha_composite(sticker_thumb, (sx, sy))
        else:
            draw.rounded_rectangle(
                (x0, y0, x0 + cell_w, y0 + cell_h),
                radius=28,
                fill=(64, 67, 76, 255),
                outline=(94, 98, 110, 255),
                width=2,
            )
            draw_dashed_rounded_rect(
                draw,
                (x0, y0, x0 + cell_w, y0 + cell_h - 100),
                outline=(126, 132, 148, 255),
                width=3,
                dash=16,
                gap=12,
                pad=48,
            )
            # Centered pill + title inside placeholder frame
            pill_text = "PENDING QUOTA RESET"
            pb = draw.textbbox((0, 0), pill_text, font=ph_badge_font)
            pw = pb[2] - pb[0]
            px0 = x0 + (cell_w - pw - 44) // 2
            py0 = y0 + 210
            draw.rounded_rectangle(
                (px0, py0, px0 + pw + 44, py0 + 50),
                radius=25,
                fill=(246, 223, 140, 255),
            )
            draw.text((px0 + 22, py0 + 10), pill_text, fill=(35, 33, 38), font=ph_badge_font)

            tb2 = draw.textbbox((0, 0), title_text, font=ph_title_font)
            tw2 = tb2[2] - tb2[0]
            draw.text(
                (x0 + (cell_w - tw2) // 2, y0 + 292),
                title_text,
                fill=(232, 234, 240),
                font=ph_title_font,
            )

            note_text = "Prompt saved in pending-prompts.md"
            nb = draw.textbbox((0, 0), note_text, font=ph_sub_font)
            nw = nb[2] - nb[0]
            draw.text(
                (x0 + (cell_w - nw) // 2, y0 + 350),
                note_text,
                fill=(170, 176, 192),
                font=ph_sub_font,
            )

        # Labels underneath
        lb = draw.textbbox((0, 0), title_text, font=label_font)
        lw = lb[2] - lb[0]
        draw.text(
            (x0 + (cell_w - lw) // 2, y0 + cell_h - 86),
            title_text,
            fill=(250, 247, 240) if path is not None else (200, 205, 218),
            font=label_font,
        )

        file_label = fname if path is not None else f"{fname} (pending)"
        fb = draw.textbbox((0, 0), file_label, font=file_font)
        fw = fb[2] - fb[0]
        draw.text(
            (x0 + (cell_w - fw) // 2, y0 + cell_h - 46),
            file_label,
            fill=(186, 192, 206) if path is not None else (148, 154, 170),
            font=file_font,
        )

    board.convert("RGB").save(PREVIEW_PATH, "PNG", dpi=(150, 150))
    print(f"Saved preview contact sheet ({ready_count}/{len(slots)} ready): {PREVIEW_PATH}")


def main() -> None:
    CUTOUTS_DIR.mkdir(parents=True, exist_ok=True)
    slots: list[tuple[Path | None, str, str]] = []
    for fname, label in STICKERS:
        raw_path = RAW_DIR / fname
        out_path = CUTOUTS_DIR / fname
        if not raw_path.exists():
            print(f"{fname}: PENDING (raw file not yet generated)")
            slots.append((None, fname, label))
            continue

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
        slots.append((out_path, fname, label))

    render_preview(slots)


if __name__ == "__main__":
    main()
