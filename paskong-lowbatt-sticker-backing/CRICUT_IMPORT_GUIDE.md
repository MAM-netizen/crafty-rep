# Cricut Design Space Import & Sizing Guide — Paskong Lowbatt (6-Piece Sticker Set)

All files in this folder are formatted for importing **separately** into **Cricut Design Space (Print Then Cut)**:
- Every individual sticker PNG has been **alpha-sanitized** (single connected opaque component, zero floating stray pixels) with a crisp pure-white `#FFFFFF` die-cut vinyl border over pure transparency.
- Both **300 DPI** (standard Print Then Cut) and **600 DPI** (2× high-resolution) exports are included with embedded DPI metadata so Cricut Design Space never flags low-resolution warnings.
- The backing sheet PNG is sized to your exact **`6.45" × 9.825"`** trim dimensions.

---

## 1. Sticker Sheet Backing Import

| File | Cricut Size (Lock Proportions ON) | Pixels | DPI | Cricut Print Setting |
|---|---|---|---|---|
| `backing-sheet-cricut-6.45x9.825.png` | **6.45" × 9.825"** | `1935 × 2948 px` | `300 DPI` | Print Then Cut (Add Bleed **ON** recommended for clean edge trim) |
| `backing-sheet-cricut-6.45x9.825-600dpi.png` | **6.45" × 9.825"** | `3870 × 5895 px` | `600 DPI` | Print Then Cut (High-Res 2× backup, Add Bleed **ON**) |

---

## 2. Individual Vinyl Stickers Import (`cricut-stickers-png/`)

Import each PNG into Cricut Design Space as **Complex → Print Then Cut Image**, then set its exact **Width** (with **Lock Proportions ON**) to match its 96%-inset placement silhouette on the `6.45" × 9.825"` backing sheet 1:1:

| Slot | Sticker | Exact Width | Exact Height | 300 DPI File (`cricut-stickers-png/300dpi/`) | 300 DPI Pixels | 600 DPI File (`cricut-stickers-png/600dpi/`) | 600 DPI Pixels |
|---|---|---|---|---|---|---|---|
| `01` | Spreading Holiday Cheer (From My Bed!) | **2.34"** | **2.22"** | `01-spreading-holiday-cheer.png` | `702 × 666 px` | `01-spreading-holiday-cheer.png` | `1404 × 1332 px` |
| `02` | In My "Silent Night" Era / Bawal Istorbohin | **2.24"** | **2.26"** | `02-silent-night-era.png` | `673 × 678 px` | `02-silent-night-era.png` | `1346 × 1356 px` |
| `03` | Add To Cart Lang Ang Kaya Ngayong Pasko | **2.37"** | **2.19"** | `03-add-to-cart-pasko.png` | `710 × 658 px` | `03-add-to-cart-pasko.png` | `1420 × 1316 px` |
| `04` | Sana All May Holiday Spirit. | **2.07"** | **2.31"** | `04-sana-all-holiday-spirit.png` | `620 × 692 px` | `04-sana-all-holiday-spirit.png` | `1240 × 1384 px` |
| `05` | Sleighing... ...Barely. | **1.95"** | **2.33"** | `05-sleighing-barely.png` | `585 × 698 px` | `05-sleighing-barely.png` | `1170 × 1396 px` |
| `06` | Pagod Na Ako, Merry Christmas. | **2.08"** | **2.31"** | `06-pagod-na-ako.png` | `623 × 692 px` | `06-pagod-na-ako.png` | `1246 × 1384 px` |

> **Tip**: Because every sticker already has a crisp pure-white `#FFFFFF` vinyl border baked in, you do **not** need to add an extra Offset in Cricut Design Space—just keep **Add Bleed: OFF** (or ON if you prefer) and let Cricut trace the clean outer white contour.

---

## 3. Visual Reference & Master Vector Files

- `sheet-with-stickers-applied-300dpi.png` — Exact placement reference showing all 6 stickers mounted on the `6.45" × 9.825"` backing sheet.
- `before-and-after-peel-showcase.png` — Side-by-side preview of **01 // Stickers Applied** and **02 // Backing Sheet with Placement Labels**.
- `backing-sheet-vector.svg` — Self-contained scalable master SVG (with embedded Zapcraft Studio Gold Wordmark) for future edits.
