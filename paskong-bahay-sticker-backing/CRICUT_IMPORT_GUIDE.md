# Cricut Design Space Import & Placement Guide — Paskong Bahay (6-Piece Sticker Set)

All files in this folder are formatted for **single-sheet Kiss-Cut Stickers + Die-Cut Backing Sheet** printing in **Cricut Design Space (Print Then Cut)**:
- **Zero silhouettes or placement labels** are printed on the backing sheet—so nothing can ever peek out in your final print and you never need to resize or shift stickers to hide a guide.
- **Exact 1:1 registration** is achieved by setting the backing sheet to `X: 0.00"`, `Y: 0.00"` and entering each sticker's exact **Width, X, and Y** in Cricut Design Space's top toolbar.
- Every sticker PNG is **alpha-sanitized** (single connected opaque region, zero stray pixels, spotless `#FFFFFF` vinyl rim) and exported in both **300 DPI** and **600 DPI** with embedded DPI metadata.

---

## 1. Quick Cricut Design Space Setup (Kiss-Cut + Die-Cut)

1. **Upload the Clean Backing Sheet** (`backing-sheet-cricut-6.45x9.825.png` or `-600dpi.png`) as **Print Then Cut**.
   - In the top toolbar, set **Size** to **`W: 6.45"`**, **`H: 9.825"`** (Lock Proportions ON) and **Position** to **`X: 0.00"`**, **`Y: 0.00"`**.
   - Set this layer's cut operation to **Die-Cut** (outer rectangle cut).
2. **Upload the 6 Individual Stickers** (`cricut-stickers-png/300dpi/` or `600dpi/`) as **Complex → Print Then Cut**.
   - For each sticker, type its exact **Width** (Lock Proportions ON), **X**, and **Y** from the table below into Cricut's top toolbar.
   - Set all 6 sticker layers to **Kiss-Cut**.
3. **Lock Together**: Select the backing sheet + all 6 stickers → click **Attach** (or **Create Sticker** with Kiss-Cut stickers + Die-Cut border) → **Make**.

---

## 2. Backing Sheet Import

| File | Size (Lock Proportions ON) | Position (`X, Y`) | Pixels | DPI | Cut Setting |
|---|---|---|---|---|---|
| `backing-sheet-cricut-6.45x9.825.png` | **6.45" × 9.825"** | **`X: 0.00"`, `Y: 0.00"`** | `1935 × 2948 px` | `300 DPI` | Die-Cut (Add Bleed **ON** recommended) |
| `backing-sheet-cricut-6.45x9.825-600dpi.png` | **6.45" × 9.825"** | **`X: 0.00"`, `Y: 0.00"`** | `3870 × 5895 px` | `600 DPI` | Die-Cut (High-Res 2× backup, Add Bleed **ON**) |

---

## 3. Individual Stickers — Exact Size & Toolbar `(X, Y)` Coordinates

*(All `X, Y` positions are measured from the top-left corner of each sticker's bounding box, matching Cricut Design Space's Position toolbar when the backing sheet is anchored at `X: 0.00"`, `Y: 0.00"`.)*

| Slot | Sticker | Width (`W`) | Height (`H`) | Position `X` | Position `Y` | 300 DPI (`cricut-stickers-png/300dpi/`) | 600 DPI (`cricut-stickers-png/600dpi/`) |
|---|---|---|---|---|---|---|---|
| `01` | Spreading Holiday Cheer (From My Bed!) | **2.550"** | **2.420"** | **0.442"** | **1.440"** | `01-spreading-holiday-cheer.png` (`765×726`) | `01-spreading-holiday-cheer.png` (`1530×1452`) |
| `02` | In My "Silent Night" Era / Bawal Istorbohin | **2.420"** | **2.437"** | **3.523"** | **1.432"** | `02-silent-night-era.png` (`726×731`) | `02-silent-night-era.png` (`1452×1462`) |
| `03` | Add To Cart Lang Ang Kaya Ngayong Pasko | **2.550"** | **2.363"** | **0.442"** | **4.102"** | `03-add-to-cart-pasko.png` (`765×709`) | `03-add-to-cart-pasko.png` (`1530×1418`) |
| `04` | Pagod Na Ako, Merry Christmas. | **2.200"** | **2.443"** | **3.633"** | **4.095"** | `04-pagod-na-ako.png` (`660×733`) | `04-pagod-na-ako.png` (`1320×1466`) |
| `05` | Sana All May Holiday Spirit. | **2.167"** | **2.427"** | **0.633"** | **6.803"** | `05-sana-all-holiday-spirit.png` (`650×728`) | `05-sana-all-holiday-spirit.png` (`1300×1456`) |
| `06` | Sleighing... ...Barely. | **2.093"** | **2.497"** | **3.687"** | **6.768"** | `06-sleighing-barely.png` (`628×749`) | `06-sleighing-barely.png` (`1256×1498`) |

> **Tip**: Because every sticker already has a crisp pure-white `#FFFFFF` vinyl border baked in, you do **not** need to add an extra Offset in Cricut Design Space—just set each sticker to **Kiss-Cut**, type its `W`, `X`, and `Y`, and **Attach** all layers to the backing sheet.

---

## 4. Visual Reference & Master Vector Files

- `sheet-with-stickers-applied-300dpi.png` — Exact placement reference showing all 6 stickers positioned on the `6.45" × 9.825"` backing sheet.
- `before-and-after-peel-showcase.png` — Side-by-side preview of **01 // Stickers Applied** and **02 // Clean Backing Sheet (No Silhouettes)**.
- `backing-sheet-vector.svg` — Self-contained scalable master SVG (with embedded Zapcraft Studio Gold Wordmark) for future edits.
