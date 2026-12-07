# Pasko sa Barangay — Cricut Design Space Import Guide

**Collection:** Pasko sa Barangay — *Aguinaldo, Asong Galit & GCash Edition*  
**Brand:** Zapcraft Studio  
**Sheet Trim Size:** `6.45" × 9.825"` (`1935 × 2948 px` @ 300 DPI; `3870 × 5895 px` @ 600 DPI also included)

---

## 1. Exact Import Dimensions (Lock Proportions ON)

Upload each file into **Cricut Design Space** as **Print Then Cut**, keep **Lock Proportions ON**, and enter the exact **Width** (Height will match automatically):

| Asset | 300 DPI File (`px`) | 600 DPI File (`px`) | Width (in) | Height (in) |
| --- | --- | --- | ---: | ---: |
| **Backing Sheet** | `backing-sheet-cricut-6.45x9.825.png` (`1935 × 2948`) | `backing-sheet-cricut-6.45x9.825-600dpi.png` (`3870 × 5895`) | **6.450"** | **9.825"** |
| **Slot 01 — Santa, I-GCash Mo Na Lang!** | `cricut-stickers-png/300dpi/01-santa-gcash.png` (`810 × 689`) | `cricut-stickers-png/600dpi/01-santa-gcash.png` (`1620 × 1378`) | **2.700"** | **2.296"** |
| **Slot 02 — Hoy Santa! Mag-ingat sa Aso** | `cricut-stickers-png/300dpi/02-hoy-santa-aso.png` (`810 × 692`) | `cricut-stickers-png/600dpi/02-hoy-santa-aso.png` (`1620 × 1384`) | **2.700"** | **2.306"** |
| **Slot 03 — Ho-Ho-Ho-y! Patali ng Aso** | `cricut-stickers-png/300dpi/03-hohohoy-patali-aso.png` (`785 × 700`) | `cricut-stickers-png/600dpi/03-hohohoy-patali-aso.png` (`1570 × 1400`) | **2.616"** | **2.333"** |
| **Slot 04 — Naka-Lock ang Gate!** | `cricut-stickers-png/300dpi/04-nakalock-ang-gate.png` (`810 × 693`) | `cricut-stickers-png/600dpi/04-nakalock-ang-gate.png` (`1620 × 1386`) | **2.700"** | **2.310"** |
| **Slot 05 — Ninong, Ninang! Pwede GCash** | `cricut-stickers-png/300dpi/05-ninong-ninang-gcash.png` (`810 × 676`) | `cricut-stickers-png/600dpi/05-ninong-ninang-gcash.png` (`1620 × 1352`) | **2.700"** | **2.253"** |
| **Slot 06 — Ba't Biglang Naka-Offline?!** | `cricut-stickers-png/300dpi/06-ninong-ninang-offline.png` (`810 × 689`) | `cricut-stickers-png/600dpi/06-ninong-ninang-offline.png` (`1620 × 1378`) | **2.700"** | **2.296"** |

---

## 2. Print Then Cut Setup Notes

1. **Separate Imports**: Import the backing sheet and the 6 individual sticker PNGs as separate Print-Then-Cut uploads so you can cut the backing card on cardstock/backing stock and the 6 stickers on vinyl sticker paper.
2. **Add Bleed**: Leave Cricut Design Space's **Add Bleed** toggle **ON** for the backing sheet (edge-to-edge full-bleed trim). For the 6 vinyl stickers, each already includes a uniform solid `#FFFFFF` die-cut rim over a clean transparent alpha channel (single connected component, zero stray pixels).
3. **1:1 Assembly**: Each slot on the backing sheet has a **96%-inset** dashed silhouette matching the sticker's exact die-cut contour plus its slot label (`SLOT 01`–`SLOT 06`). Once mounted at the dimensions above, every sticker completely covers its placement guide.

---

## 3. Reference Files in This Folder

- `backing-sheet-vector.svg` — Master self-contained scalable vector backing sheet.
- `backing-sheet-cricut-6.45x9.825.png` — Exact-trim 300 DPI PNG ready for Cricut Print-Then-Cut.
- `backing-sheet-cricut-6.45x9.825-600dpi.png` — High-res 600 DPI backup PNG for Cricut Print-Then-Cut.
- `cricut-stickers-png/300dpi/01-*.png` … `06-*.png` — Alpha-sanitized 300 DPI transparent sticker PNGs (exact print size).
- `cricut-stickers-png/600dpi/01-*.png` … `06-*.png` — Alpha-sanitized 600 DPI transparent sticker PNGs (2× high-res).
- `sheet-with-stickers-applied-300dpi.png` — Full assembled visual placement reference.
- `before-and-after-peel-showcase.png` — Side-by-side preview of applied stickers vs. empty backing sheet.
