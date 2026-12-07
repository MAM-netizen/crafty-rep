# Zapcraft Vinyl Sticker Set — Series 01 (Print & Production Specs)

A cohesive 6-piece vinyl sticker collection (+ 4 bonus mini kiss-cut fillers) designed for **Zapcraft** in a bold modern vector aesthetic with thick `#11131A` ink outlines, cel/duotone shading, and custom smooth die-cut vinyl borders.

---

## Folder Structure & File Guide

| Folder / File | Purpose | Print-Ready Notes |
|---|---|---|
| `vector-svg/*.svg` | Master scalable vector files for each 3.0" die-cut sticker | Contains 3 semantic groups: `#Vinyl-Border`, `#Artwork`, and `#CutContour` (`#EC008C`, 1.5pt closed cubic Bézier path). Ready for Roland/Mimaki RIP, Illustrator, or StickerApp. |
| `print-png/*.png` | Transparent 300 DPI PNGs (`975 × 975 px` = `3.25" × 3.25"`) | Includes solid `#FFFFFF` vinyl border over transparent alpha channel, with **no** magenta cutline baked in. Upload directly to Sticker Mule, Printful, or StickerApp. |
| `cutline-proofs/*-proof.png` | Visual proof cards (`1100 × 1180 px`) | Displays the magenta dashed `CutContour`, `3.0"` max bound, and `3.25"` artboard boundary on a dark grid. |
| `sheet/zapcraft-sticker-sheet-5x7.svg` | Master vector 5" × 7" kiss-cut sticker sheet (`5.25" × 7.25"` with bleed) | Includes 6 main stickers + 4 mini fillers (`mini-01-bolt`, `mini-02-spark`, `mini-03-tag`, `mini-04-cursor`), `#CutContour` layer, and `#Trim-Marks`. |
| `sheet/zapcraft-sticker-sheet-5x7-print-300dpi.png` | Print-ready 300 DPI sheet PNG (`1575 × 2175 px`) | Full `0.125"` outer bleed included, no magenta lines or crop marks baked in. |
| `sheet/zapcraft-sticker-sheet-5x7-proof.png` | Visual sheet proof (`1575 × 2175 px` @ 300 DPI) | Shows trim box and all 10 kiss-cut magenta contours. |
| `preview/zapcraft-sticker-pack-showcase.png` | Studio presentation sheet (`2400 × 1600 px`) | Full overview showing the 5"×7" sheet, all 6 die-cuts, color palette, and specs. |

---

## Sticker Lineup

1. **`zapcraft-01-spark-mascot`** — *Zap Spark Mascot*: Hero lightning character holding a vector stylus over a midnight burst badge.
2. **`zapcraft-02-maker-crest`** — *Make Things That Zap Crest*: 24-tooth notched gear seal with curved perimeter typography and anvil-and-bolt emblem.
3. **`zapcraft-03-craft-mode`** — *Craft Mode: ON Switch*: Tactile retro-tech toggle housing with rocker switch and glowing cyan status LED.
4. **`zapcraft-04-ship-it`** — *Ship It! Rocket Badge*: Diagonal aerodynamic pennant with contrail ribbons and retro rocket-bolt.
5. **`zapcraft-05-prototype-lab`** — *Prototype Lab-01 Spec Plate*: Chamfered octagonal industrial spec plate with schematic crosshair, waveform, and barcode.
6. **`zapcraft-06-spark-fuel`** — *Spark Fuel Camp Mug*: Enamel maker mug with electric steam plumes and front patch.

---

## Color Palette

| Swatch | Hex | Role |
|---|---|---|
| **Ink Black** | `#11131A` | Primary outlines, typography, hard shadows |
| **Volt Gold** | `#FFB800` / `#FFE14D` | Brand spark, headlines, primary accents |
| **Zap Coral** | `#FF4D1C` | High-energy badges, rocket fins, ribbons |
| **Cyber Cyan** | `#00D2FF` | Tech highlights, LEDs, telemetry details |
| **Cobalt Blue** | `#1A6BFF` | Lifestyle contrast (Spark Fuel mug) |
| **Studio Cream** | `#FFF9EC` | Warm paper highlight & chassis surface |
| **Vinyl White** | `#FFFFFF` | Die-cut outer border (~2.4 mm / `28 px` @ 300 DPI) |
| **CutContour** | `#EC008C` | Non-printing plotter dieline (`#CutContour` SVG group) |

## Print Recommendations

- **Material**: 4 mil matte or satin UV-laminated waterproof vinyl (recommended over glossy for bold ink contrast and outdoor/bottle durability).
- **Color Conversion**: Artwork is authored in sRGB for digital/POD upload; if sending to an offset/solvent press, convert to CMYK (`U.S. Web Coated SWOP v2`) and keep `CutContour` as a spot color swatch named `CutContour` (`0/100/0/0`).
