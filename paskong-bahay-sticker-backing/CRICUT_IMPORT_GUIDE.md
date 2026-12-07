# Cricut Design Space Import & Sizing Guide — Paskong Bahay (6-Pack)

All files in this folder are formatted for importing **separately** into Cricut Design Space (**Print Then Cut**):
- Every sticker PNG has been **alpha-sanitized** (single connected opaque region, zero floating stray pixels) so Cricut traces clean single die-cut outlines.
- The backing card PNG is sized to your exact **`6.45" × 9.825"`** (`1935 × 2948 px` @ 300 DPI) trim dimensions.

---

## 1. Sticker Sheet Backing Import

| File | Cricut Size (Lock Proportions ON) | Pixels @ 300 DPI | Cricut Print Setting |
|---|---|---|---|
| `backing-sheet-cricut-6.45x9.825.png` | **6.45" × 9.825"** | `1935 × 2948 px` | Print Then Cut (Add Bleed **ON** recommended for clean edge trim) |

---

## 2. Individual Vinyl Stickers Import (`cricut-stickers-png/`)

Import each PNG into Cricut Design Space as **Complex → Print Then Cut Image**, then set its exact **Width** (with Lock Proportions **ON**) to match its pocket on the `6.45" × 9.825"` backing card:

| File (`cricut-stickers-png/`) | Sticker | Exact Width | Exact Height | Source Pixels |
|---|---|---|---|---|
| `01-spreading-holiday-cheer.png` | Spreading Holiday Cheer (From My Bed!) | **2.55"** | **2.43"** | `798 × 759 px` |
| `02-silent-night-era.png` | In My Silent Night Era / Bawal Istorbohin | **2.45"** | **2.42"** | `764 × 755 px` |
| `03-add-to-cart-pasko.png` | Add To Cart Lang Ang Kaya Ngayong Pasko | **2.55"** | **2.36"** | `769 × 713 px` |
| `04-pagod-na-ako.png` | Pagod Na Ako, Merry Christmas. | **2.22"** | **2.46"** | `647 × 719 px` |
| `05-sana-all-holiday-spirit.png` | Sana All May Holiday Spirit. | **2.17"** | **2.43"** | `1545 × 1730 px` |
| `06-sleighing-barely.png` | Sleighing... ...Barely. | **2.08"** | **2.50"** | `646 × 775 px` |

> **Tip**: Because every sticker already has a crisp pure-white `#FFFFFF` vinyl border baked in, you do **not** need to add an extra Offset in Cricut Design Space—just keep **Add Bleed: ON** (optional) or **OFF** (since the outer edge is solid white).

---

## 3. Visual Reference Files
- `sheet-with-6-stickers-applied-300dpi.png` — Exact placement reference showing all 6 stickers mounted on the `6.45" × 9.825"` backing.
- `before-and-after-peel-showcase.png` — Side-by-side preview of **Stickers Applied**, **Half-Peeled**, and **Empty Sticker Sheet (Placement Labels)**.
- `backing-sheet-vector.svg` — Master scalable vector source for future edits.
