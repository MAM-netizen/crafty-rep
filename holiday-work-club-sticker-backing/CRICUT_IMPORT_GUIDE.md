# Cricut Design Space Import & Placement Guide — Holiday Work Club (6-Piece Sticker Set)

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
| `01` | Business On Top, Noche Buena Pajamas On Bottom! | **2.020"** | **2.460"** | **0.507"** | **1.553"** | `01-business-on-top.png` (`606×738`) | `01-business-on-top.png` (`1212×1476`) |
| `02` | All I Want For Christmas Is Peace of Mind (and 13th Month ₱!) | **2.950"** | **2.283"** | **3.042"** | **1.642"** | `02-peace-of-mind.png` (`885×685`) | `02-peace-of-mind.png` (`1770×1370`) |
| `03` | Manifesting Approved Leave Credits | **2.530"** | **2.383"** | **0.442"** | **4.192"** | `03-manifesting-leave.png` (`759×715`) | `03-manifesting-leave.png` (`1518×1430`) |
| `04` | Silent Night, Busy Slack. | **2.550"** | **2.377"** | **3.465"** | **4.195"** | `04-busy-slack.png` (`765×713`) | `04-busy-slack.png` (`1530×1426`) |
| `05` | I Survived Another Company Christmas Party | **2.150"** | **2.447"** | **0.632"** | **6.793"** | `05-survived-xmas-party.png` (`645×734`) | `05-survived-xmas-party.png` (`1290×1468`) |
| `06` | Corporate Slave By Day, Noche Buena Gremlin By Night! | **2.180"** | **2.440"** | **3.650"** | **6.797"** | `06-noche-buena-gremlin.png` (`654×732`) | `06-noche-buena-gremlin.png` (`1308×1464`) |

> **Tip**: Because every sticker already has a crisp pure-white `#FFFFFF` vinyl border baked in, you do **not** need to add an extra Offset in Cricut Design Space—just set each sticker to **Kiss-Cut**, type its `W`, `X`, and `Y`, and **Attach** all layers to the backing sheet.

---

## 4. Visual Reference & Master Vector Files

- `sheet-with-stickers-applied-300dpi.png` — Exact placement reference showing all 6 stickers positioned on the `6.45" × 9.825"` backing sheet.
- `before-and-after-peel-showcase.png` — Side-by-side preview of **01 // Stickers Applied** and **02 // Clean Backing Sheet (No Silhouettes)**.
- `backing-sheet-vector.svg` — Self-contained scalable master SVG (with embedded Zapcraft Studio Gold Wordmark) for future edits.
