# Cricut Design Space Import Guide — Paskong Pinoy Survival Pack

Exact print dimensions and import settings for **Cricut Design Space (Print Then Cut)** so all 6 die-cut vinyl stickers align 1:1 with their soft-filled placement silhouettes on the backing sheet.

---

## 1. Backing Sheet (`6.45" × 9.825"`)

Import the backing sheet as a **Print Then Cut** image (upload as *Complex*, no background removal needed).

| Asset | File Path | Exact Size (in) | Pixel Dimensions | DPI | Notes |
|---|---|---|---|---|---|
| **Backing Sheet (300 DPI — Standard)** | `backing-sheet-cricut-6.45x9.825.png` | `6.450" × 9.825"` | `1935 × 2948 px` | 300 DPI | Exact trim; enable Cricut **Add Bleed** if desired |
| **Backing Sheet (600 DPI — High-Res)** | `backing-sheet-cricut-6.45x9.825-600dpi.png` | `6.450" × 9.825"` | `3870 × 5895 px` | 600 DPI | 2× resolution backup (zero low-res warnings) |
| **Master Vector Source** | `backing-sheet-vector.svg` | `6.450" × 9.825"` | `1935 × 2948` viewBox | Vector | Self-contained SVG with embedded Zapcraft Studio wordmark |

---

## 2. Individual Die-Cut Stickers (Import Separately)

Import each sticker as a **Print Then Cut** image (transparent PNG, single connected opaque component, uniform `#FFFFFF` die-cut rim).  
In Cricut Design Space, turn **Lock Proportions ON** and enter the **Width** (or **Height**) below to match the backing sheet slots 1:1.

| # | Sticker Name | Exact Size (W × H in) | 300 DPI File (`cricut-stickers-png/300dpi/`) | 300 DPI Pixels | 600 DPI File (`cricut-stickers-png/600dpi/`) | 600 DPI Pixels |
|---|---|---|---|---|---|---|
| **01** | Mano. Kuha. Sibat. | `2.227" × 2.317"` | `01-mano-kuha-sibat.png` | `668 × 695 px` | `01-mano-kuha-sibat.png` | `1336 × 1390 px` |
| **02** | 13th Month Pay | `2.000" × 2.317"` | `02-13th-month-pay.png` | `600 × 695 px` | `02-13th-month-pay.png` | `1200 × 1390 px` |
| **03** | Ninong & Ninang Hunt | `2.410" × 2.317"` | `03-ninong-ninang-hunt.png` | `723 × 695 px` | `03-ninong-ninang-hunt.png` | `1446 × 1390 px` |
| **04** | Party Now, Hugas Later | `1.953" × 2.317"` | `04-party-now-hugas-later.png` | `586 × 695 px` | `04-party-now-hugas-later.png` | `1172 × 1390 px` |
| **05** | Out of Coverage | `2.083" × 2.317"` | `05-out-of-coverage.png` | `625 × 695 px` | `05-out-of-coverage.png` | `1250 × 1390 px` |
| **06** | Leftovers | `1.973" × 2.317"` | `06-leftovers-new-year.png` | `592 × 695 px` | `06-leftovers-new-year.png` | `1184 × 1390 px` |

> [!TIP]
> All 6 stickers share the exact same print height (`2.317"`). With **Lock Proportions ON**, simply set **Height = `2.317"`** for every sticker and Cricut will lock each width automatically!

---

## 3. Reference & Presentation Previews

- **`sheet-with-stickers-applied-300dpi.png`** — Full 300 DPI assembled visual placement reference.
- **`before-and-after-peel-showcase.png`** — Side-by-side presentation showing **01 // Stickers Applied** and **02 // Backing Sheet with Placement Labels**.
