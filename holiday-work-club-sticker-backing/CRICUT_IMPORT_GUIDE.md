# Cricut Design Space Import & Sizing Guide — Holiday Work Club (6-Pack)

All files in this folder are formatted for importing **separately** into Cricut Design Space (**Print Then Cut**):
- Every sticker PNG has been **alpha-sanitized** (single connected opaque region, zero floating stray pixels) so Cricut traces clean single die-cut outlines.
- The backing sheet PNG is sized to your exact **`6.45" × 9.825"`** (`1935 × 2948 px` @ 300 DPI, plus a **600 DPI** `3870 × 5895 px` version if Cricut Design Space shows a false-positive low-resolution warning on tall sheets).

---

## 1. Sticker Sheet Backing Import

| File | Cricut Size (Lock Proportions ON) | Pixels | Cricut Print Setting |
|---|---|---|---|
| `backing-sheet-cricut-6.45x9.825.png` | **6.45" × 9.825"** | `1935 × 2948 px` (300 DPI) | Print Then Cut (Add Bleed **ON** recommended for clean edge trim) |
| `backing-sheet-cricut-6.45x9.825-600dpi.png` | **6.45" × 9.825"** | `3870 × 5895 px` (600 DPI) | Optional high-DPI fallback if Cricut flags a low-res warning |

---

## 2. Individual Vinyl Stickers Import (`cricut-stickers-png/`)

Import each PNG into Cricut Design Space as **Complex → Print Then Cut Image**, then set its exact **Width** (with Lock Proportions **ON**) to match its placement zone on the `6.45" × 9.825"` backing sheet:

| File (`cricut-stickers-png/`) | Sticker | Exact Width | Exact Height | Source Pixels |
|---|---|---|---|---|
| `01-business-on-top.png` | Business On Top, Noche Buena Pajamas On Bottom! | **2.02"** | **2.46"** | `1378 × 1678 px` |
| `02-peace-of-mind.png` | All I Want For Christmas Is Peace of Mind (and 13th Month ₱!) | **2.95"** | **2.28"** | `2161 × 1672 px` |
| `03-manifesting-leave.png` | Manifesting Approved Leave Credits | **2.53"** | **2.39"** | `1775 × 1673 px` |
| `04-busy-slack.png` | Silent Night, Busy Slack. | **2.55"** | **2.38"** | `1809 × 1687 px` |
| `05-survived-xmas-party.png` | I Survived Another Company Christmas Party | **2.15"** | **2.45"** | `1405 × 1599 px` |
| `06-noche-buena-gremlin.png` | Corporate Slave By Day, Noche Buena Gremlin By Night! | **2.18"** | **2.44"** | `1451 × 1625 px` |

> **Tip**: Because every sticker already has a crisp pure-white `#FFFFFF` vinyl border baked in, you do **not** need to add an extra Offset in Cricut Design Space—just keep **Add Bleed: ON** (optional) or **OFF** (since the outer edge is solid white).

---

## 3. Visual Reference Files
- `sheet-with-stickers-applied-300dpi.png` — Exact placement reference showing all 6 stickers mounted on the `6.45" × 9.825"` backing sheet.
- `before-and-after-peel-showcase.png` — Side-by-side preview of **01 // Stickers Applied** and **02 // Backing Sheet with Placement Labels**.
- `backing-sheet-vector.svg` — Master scalable vector source for future edits.
