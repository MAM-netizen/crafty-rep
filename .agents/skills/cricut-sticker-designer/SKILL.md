---
name: cricut-sticker-designer
description: >-
  End-to-end graphic design and Cricut Print-Then-Cut production workflow for vinyl sticker sets
  and mutually-completing backing sheets. Combines graphic design fundamentals (hierarchy, grids,
  typography, cohesive color systems, ruthless visual QA) with ready-to-paste Google Flow prompt
  packs for individual vinyl sticker artwork, dropped Flow export extraction and Cricut-ready
  stray-pixel sanitization, exact-trim clean backing sheet design (default 6.45" x 9.825" @ 300/600 DPI)
  with zero printed silhouettes, and exact Cricut Design Space (W, H, X, Y) placement guides for
  single-sheet Kiss-Cut stickers + Die-Cut backing sheet workflows. Use whenever the user wants to
  design vinyl stickers from scratch or provided assets, process Google Flow sticker exports, create
  a complementary sticker backing sheet, or export Cricut Print-Then-Cut sticker packs.
category: creative-design
---

# Cricut Vinyl Sticker & Complementary Backing Sheet Designer

Create cohesive, print-ready vinyl sticker sets and illustrated backing cards where **the backing completes the stickers and vice versa**, packaged for separate import into **Cricut Design Space (Print Then Cut)**.

## Artwork Generation Boundary (Google Flow Split)

- **Google Flow (User):** Generates all individual vinyl sticker illustrations (`Nano Banana 3`, `1:1` aspect ratio; optional style-reference image from the first approved sticker to lock line weight and palette). **Never invoke Antigravity's built-in `image-generator` for individual vinyl sticker artworks.**
- **Antigravity (Agent):** Handles concepts & copy, ready-to-paste Google Flow prompt packs, transparent `300 DPI` / `600 DPI` cutout extraction & Cricut sanitization, **kiss-cut sticker sheet layouts**, **cardstock product backing cards**, showcase mockups, and `CRICUT_IMPORT_GUIDE.md`.

---

## Core Design Principles (Graphic Design Craft)

Apply these fundamentals to every sticker and backing card:

1. **Hierarchy answers three questions**: What is this? Why should I care? What is the punchline/action? Use size, weight, color contrast, and position so every sticker passes the **5-second squint test** at physical 2"–3" size.
2. **Grids create order**: Align the backing sheet to a balanced multi-row grid (e.g., `2 × 3` for 6 stickers) with consistent margins and breathing room (`>= 0.20"`–`0.30"` visual gutters).
3. **Typography discipline**: Limit to **2 typefaces** (one expressive display face for headlines/badges, one clean mono or sans for labels/specs). Keep text crisp, optically centered, and free of collisions with wires, borders, or props.
4. **Color with purpose**: Extract and lock a unified palette from the user's assets (matching the exact ink outline hue—e.g., warm espresso `#3B2318` for storybook sets or obsidian `#11131A` for bold vector sets—plus 1 dominant color, 1–2 accents, and warm/neutral paper tones).
5. **Mutual Storytelling ("Backing Completes Stickers & Vice Versa")**:
   - **Stickers Applied**: The backing is a continuous scene/world (e.g., multi-room home, desk, landscape, or workshop) whose props, lighting, and architecture extend seamlessly beyond each sticker's white vinyl border—while the stickers populate and bring the backing scene to life.
   - **Clean Printable Backing (Zero Silhouettes by Default)**: For Cricut Design Space **Kiss-Cut stickers + Die-Cut backing sheet** workflows printed together, **do NOT print sticker silhouettes, dashed outlines, or placement labels on the backing sheet**. Printed silhouettes force tedious resizing/shifting in Design Space (which distorts relative sticker scale or leaves silhouettes peeking out in the print). Instead, keep the printable backing completely clean and provide **exact top-left `(X, Y)` coordinates + `(W, H)` dimensions** in `CRICUT_IMPORT_GUIDE.md` (anchored to Backing at `X: 0.00", Y: 0.00"`) so every sticker lands on the exact pixel designed for the scene. *(Only add compact centered text placement labels—never tight 96% contour silhouettes—if the user explicitly requests a separate hand-assembled sheet.)*

---

## Default Production Specs (Cricut Print-Then-Cut Workflow)

Unless the user specifies different dimensions or counts, use these proven defaults:

- **Format Distinction (Always Confirm Which Format)**:
  - **Sticker Sheet (Default)**: A multi-sticker sheet (`6.45" × 9.825"`) printed together in Cricut Design Space (**Die-Cut backing sheet + Kiss-Cut individual stickers**). **Assume the stickers on a sticker sheet are Kiss-Cut vinyl stickers**—never label them as "Die-Cut Stickers" on the backing sheet (use copy like `6 VINYL STICKERS` or `6-PIECE VINYL STICKER SHEET`). Keep the printable backing **clean with zero silhouettes or placement labels** so nothing peeks out in the print; deliver exact **`(W, H, X, Y)` toolbar coordinates** in `CRICUT_IMPORT_GUIDE.md` (with Backing anchored at `X: 0.00", Y: 0.00"`). The backing is a **disposable sticker sheet**, **not** a keepsake card—never add "keep as a keepsake card" copy or after-peel doodles.
  - **Cardstock Product Backing Card**: Used for **individual loose die-cut vinyl stickers** packaged together with the backing card (e.g., in a clear sleeve/poly bag). **Assume the stickers for a product backing card are Die-Cut vinyl stickers** ("Die-Cut Stickers" copy is appropriate here). **No placement slots, pockets, or dashed outlines**—since the stickers are already die-cut ready. Instead, design a clean retail display card with brand/collection header, complementary framing or atmospheric backdrop, an uncluttered central display zone so the die-cut sticker(s) pop, and optional retail details (vinyl specs, social/shop handle, and **optional hang-hole safe zone** — always keep the hang hole as an option and confirm with the user whether to include one).

---

## Brand Identity (`Zapcraft Studio`)

Use the bundled official **Zapcraft Studio** wordmark assets in `resources/brand/` on sticker sheets and cardstock product backing cards:

- **Gold Wordmark (`#FCBC3C` with warm cream outline)**:
  - Full: `resources/brand/zapcraft-studio-logo-gold.png`
  - Tight-trimmed (`609 × 354`, ~`1.72:1` aspect): `resources/brand/zapcraft-studio-logo-gold-trimmed.png`
  - **Best on**: Dark or rich surfaces (deep holiday green, espresso, navy, crimson, charcoal, or dark badges/pills).
- **Red Wordmark (`#DC3434` with warm cream outline)**:
  - Full: `resources/brand/zapcraft-studio-logo-red.png`
  - Tight-trimmed (`609 × 354`, ~`1.72:1` aspect): `resources/brand/zapcraft-studio-logo-red-trimmed.png`
  - **Best on**: Light, warm cream, off-white, or pastel surfaces.
- **Usage Rules**:
  - Always preserve the original aspect ratio (`~1.72:1`) and natural upward slant — never stretch, rotate flat, or crowd the logo against borders.
  - To keep master `.svg` files self-contained across macOS, Windows, and external vector editors, embed the trimmed PNG as a `data:image/png;base64,...` URI (or composite with Pillow when targeting raster-only outputs).
- **Sticker Count**: **6 individual stickers** (Kiss-Cut on a Sticker Sheet; Die-Cut when packaged on a Cardstock Product Backing Card), imported separately into Cricut Design Space and exported in **both 300 DPI (`cricut-stickers-png/300dpi/`) and 600 DPI (`cricut-stickers-png/600dpi/`)** at their exact physical print dimensions so Cricut Design Space never flags low-resolution warnings.
- **Sticker Sheet Size**: **`6.45" × 9.825"`** exact trim — export **both** **300 DPI** (`1935 × 2948 px`) and **600 DPI** (`3870 × 5895 px`) PNGs, imported separately into Cricut Design Space (Cricut's own Add Bleed toggle handles edge bleed).
- **Newly Designed Stickers (Default — Clean Transparent Background, No Baked Border)**:
  - Export clean artwork and lettering directly on a **pure transparent background** (`RGBA`, `alpha = 0` outside the artwork, zero white/solid backdrop, zero baked `#FFFFFF` vinyl border, zero drop shadows, zero stray semi-transparent specks or checkerboard artifacts).
  - Separate letters, stars, badges, and floating props intentionally remain separate opaque elements on transparent alpha—**Cricut Design Space** applies the sticker border via **Create Sticker** (or **Offset → Flatten**).
  - Do **NOT** bake a white die-cut border (`diecut_contour.py`) or run single-component contour smoothing (`cricut_sanitize.py`) on borderless designs unless the user explicitly asks for a baked border.
- **Pre-Bordered Stickers (User-Provided Assets That Already Have Die-Cut Borders)**:
  - Preserve/purify the clean solid `#FFFFFF` die-cut vinyl rim (`~2–2.5 mm`) over pure transparent alpha with zero baked drop shadows.
  - Enforce **Cricut Alpha Hygiene** (`comps=1/1`, single connected opaque region, zero stray semi-transparent pixels) and **Cricut Cutline Smoothness** via `cricut_sanitize.py` (padded Euclidean rolling-ball closing/opening + continuous SDF Gaussian smoothing; default `r_close=28, r_open=10, sigma=12` @ 600 DPI / `14, 5, 6` @ 300 DPI, or stronger e.g. `48, 12, 14` @ 600 DPI for intricate notches; `cutline=SMOOTH`, `j3_max <= 1.5 px`).

---

## Step-by-Step Workflow

### 1. Read the Brief & Gather Assets
Confirm (or infer from provided files):
- Theme, brand/audience, and tone (e.g., playful Taglish holiday, bold tech vector, cozy botanical).
- Sticker count (default 6) and backing dimensions (default `6.45" × 9.825"`).
- User-provided assets (uploaded images, sample stickers, graphics, or local file paths). If an upload fails in chat, accept a direct local file path and inspect it with `read_file`.

### 2. Pre-Build Approval Gate: Collection Title, Typography & Product Specs (Mandatory)
**Before generating final sticker artwork or the final backing sheet**, present concise, curated choices to the user (using `ask_question` or a short structured list) and wait for their selection to avoid unnecessary iterations:
1. **Backing Sheet Collection Title & Subtitle**: Propose **3–4 distinct options** matching the pack's tone (e.g., playful Taglish, punchy English, cozy editorial) along with a recommended pick.
2. **Typography Direction (for Stickers & Backing)**: Propose **2–3 typeface/lettering pairings** (display face + secondary/mono face, weight, outline/fill treatment) and confirm any **sticker copy** before rendering.
3. **Product Specs (Never Assume)**: Always ask the user before printing any material or product specs on the backing sheet or card (e.g., glossy vs. matte vinyl, waterproof/weatherproof, laminate finish, shop handles). Never invent unconfirmed specs.

Do **not** skip this gate unless the user explicitly says to surprise them or already provided exact final titles, typography, and product specs.

### 3. Design or Extract & Sanitize All Stickers
- **If generating new vinyl stickers via Google Flow (Preferred for Illustrated Sticker Sets)**:
  - After Step 2 approval, provide **Google Flow panel defaults** (`Nano Banana 3`, `Nano Banana 2.1` fallback, `1:1` aspect ratio, optional style-reference image from the first approved sticker to lock line weight and palette across the set) plus **one self-contained copy-paste prompt per sticker** enforcing:
    - Exact verified text spelling and punctuation (apostrophes, commas, exclamation marks).
    - Shared style and exact hex color palette across the whole set.
    - Domain visual accuracy guardrails (e.g., perforated wiffle pickleballs + flat solid paddles, never stringed tennis/badminton rackets).
    - **Die-cut construction:** ONE continuous pure-white (`#FFFFFF`) die-cut border wrapping artwork and text with zero detached floating islands.
    - **Extraction-ready background:** Centered with ~10–15% margin on a completely flat, solid medium slate-gray (`#7A7D85`) background with zero drop shadow, zero texture, and zero watermarks (never prompt a white background, which merges with the white die-cut rim).
  - Once the user drops the Flow exports, inspect **every** render via `read_file` for exact spelling, domain accuracy, continuous white border, and zero watermarks. Match dropped filenames via globbing (Flow exports can contain Unicode ellipses like `…`), convert/normalize them to `01-<slug>.png`..`0N-<slug>.png`, and extract + sanitize via `python scripts/extract_sticker.py` (or a border-connected 4-neighbor corner BFS flood-fill stopping strictly at bright white rim pixels `R>230, G>230, B>230` with a 1-pixel neutral-gray anti-alias fringe cleanup pass) + `python scripts/cricut_sanitize.py` into **both 300 DPI and 600 DPI** Cricut-ready transparent PNGs.
- **If designing from scratch (Default: Borderless Transparent PNG)**:
  - Author clean artwork (vector SVG or high-res raster) directly on a **pure transparent background** (`3.0"` finished on `3.25"` artboard or target physical dimensions) with bold consistent outlines/clean edges and **no baked `#FFFFFF` die-cut border**—let Cricut Design Space generate the sticker border.
  - Export every sticker at **both 300 DPI (`cricut-stickers-png/300dpi/01-*.png` … `06-*.png`) and 600 DPI (`cricut-stickers-png/600dpi/01-*.png` … `06-*.png`)** sized to exact physical print pixel dimensions (`width_in × 300` and `width_in × 600`) with explicit `300` / `600` DPI metadata and clean transparent alpha. Do **not** run `cricut_sanitize.py` on borderless designs, because single-component filtering drops disconnected letters and floating accents. *(Only add a baked white border via `python scripts/diecut_contour.py` if the user explicitly requests pre-bordered stickers.)*
- **If using user-provided sticker assets that already have die-cut borders**:
  - Inspect each source image (`read_file` + edge color probe via `python scripts/extract_sticker.py probe <img_path>`) to classify its background:
    - *Flat beige/gray background* → flood-fill from image borders up to the pure-white vinyl rim (`python scripts/extract_sticker.py extract <in> <out.png> beige`).
    - *White background with drop shadow* or *fake checkerboard background* → segment artwork pixels by darkness/chroma, compute Euclidean Distance Transform, and rebuild a spotless pure `#FFFFFF` die-cut vinyl border (`python scripts/rebuild_white_border.py`).
  - Run `python scripts/cricut_sanitize.py <in.png> <out.png> <dpi>` on **every** pre-bordered sticker PNG to strip disconnected stray edge pixels, apply DPI-scaled Euclidean + SDF contour smoothing (`--no-smooth` or `--r-close`/`--r-open`/`--sigma` overrides available), purify the `#FFFFFF` outer rim, and embed exact DPI metadata.
  - Once final physical sticker dimensions are locked on the backing grid, export **every sticker at both 300 DPI (`cricut-stickers-png/300dpi/01-*.png` … `06-*.png`) and 600 DPI (`cricut-stickers-png/600dpi/01-*.png` … `06-*.png`)** sized to their exact physical print pixel dimensions (`width_in × 300` and `width_in × 600`), alpha-sanitized as a single connected component with explicit `300` / `600` DPI metadata.

### 4. Design the Backing (Sticker Sheet vs. Cardstock Product Backing Card)
1. **If designing a Sticker Sheet**:
   - Build the sheet in scalable vector SVG at exact `W × H` (`1935 × 2948` for `6.45" × 9.825"` @ 300 DPI) with a continuous scene extending each sticker's world and **zero printed silhouettes or placement labels** on the printable sheet.
   - Record each sticker's exact top-left **`X = (cx - w/2) / 300`** and **`Y = (cy - h/2) / 300`** (in inches, 3 decimal places) alongside `W` and `H` for `CRICUT_IMPORT_GUIDE.md`.
   - Footer: Optional concise sticker-sheet strip (e.g., brand name, pack count, or user-confirmed vinyl spec — never "keepsake card" copy).
2. **If designing a Cardstock Product Backing Card (for large die-cut stickers)**:
   - **Do NOT add placement slots, pockets, or dashed outlines**—the stickers are already die-cut ready.
   - Build a clean retail display card at the requested cardstock dimensions (300 DPI) with brand/collection header, complementary border/background art, a clean open central zone where the loose die-cut sticker(s) sit with high contrast, and optional hang-hole clearance / vinyl spec / shop handle.
3. Rasterize the backing SVG to `300 DPI` PNG with `python scripts/svg2png.py`.

### 5. Composite Reference & Showcase Mockups
Using Python **Pillow** (cross-platform on macOS and Windows; avoid relying on macOS CoreSVG for external `<image href>` URIs):
1. Render **`sheet-with-stickers-applied-300dpi.png`** — all stickers mounted at their exact target coordinates with subtle realistic vinyl drop shadows. *(For newly designed borderless stickers, keep the exported `cricut-stickers-png/` files strictly borderless on transparent alpha even if a mockup previews how they sit on the sheet.)*
2. Render **`before-and-after-peel-showcase.png`** — a clean side-by-side presentation showing:
   - **01 // Stickers Applied** (full assembled sheet)
   - **02 // Clean Backing Sheet (No Silhouettes)** (clean printable backing ready for Kiss-Cut + Die-Cut printing)

### 6. Ruthless Visual QA (Mandatory)
Inspect **all** rendered PNGs with `read_file` before finishing:
- **Borderless newly designed stickers**: Inspect on **dark and light backgrounds** to verify a pure transparent background (`alpha = 0` outside artwork), crisp unclipped edges, zero white/gray fringe halos, zero checkerboard residue, and zero stray specks. Verify exact pixel dimensions, `300 DPI` / `600 DPI` metadata, and `hasAlpha: True` via `python scripts/inspect_png.py <files...>` (multiple opaque components are expected when letters or accents are separate elements).
- **Pre-bordered stickers**: Inspect on a **dark background** to verify zero gray shadow halos, zero checkerboard residue, and intact `#FFFFFF` borders. Verify exact pixel dimensions, `300 DPI` / `600 DPI` metadata, `hasAlpha: True`, and cutline smoothness (`comps=1/1`, `cutline=SMOOTH`, `j3_max <= 1.5 px`) via `python scripts/inspect_png.py <files...>` plus dark-background / zoomed edge inspection.
- Check the **clean backing sheet** to verify zero stray silhouettes or placement labels remain, clean margins, balanced grid dividers/props, and crisp typography.
- Check the **applied sheet** to verify zero overlapping stickers, clean header/footer clearance, and exact visual alignment with surrounding props matching the recorded `(X, Y)` coordinates.

### 7. Export Deliverables & Cricut Import Guide
Organize all outputs cleanly inside `<project-slug>-sticker-backing/`:
- `backing-sheet-cricut-<W>x<H>.png` — Exact-trim 300 DPI PNG ready for Cricut Print-Then-Cut.
- `backing-sheet-cricut-<W>x<H>-600dpi.png` — Exact-trim 600 DPI high-res PNG backup for Cricut Print-Then-Cut.
- `backing-sheet-vector.svg` — Master scalable vector backing file.
- `cricut-stickers-png/300dpi/01-*.png` … `06-*.png` — Clean 300 DPI transparent PNGs at exact physical print size (borderless transparent artwork by default for new designs; single-component smoothed `#FFFFFF` rim for pre-bordered stickers).
- `cricut-stickers-png/600dpi/01-*.png` … `06-*.png` — Clean 600 DPI transparent PNGs (2× resolution) with `600 DPI` metadata.
- `sheet-with-stickers-applied-300dpi.png` — Full visual placement reference.
- `before-and-after-peel-showcase.png` — Side-by-side presentation preview.
- `CRICUT_IMPORT_GUIDE.md` — Step-by-step **Kiss-Cut stickers + Die-Cut backing sheet** setup plus a table of exact `Width × Height` and top-left **`(X, Y)` Position coordinates** (in inches, Lock Proportions ON, Backing anchored at `X: 0.00", Y: 0.00"`), along with both 300 DPI and 600 DPI file paths and pixel dimensions. For newly designed borderless stickers, instruct the user to apply their desired **Border / Offset** in Cricut Design Space (**Create Sticker** or **Offset**); for pre-bordered stickers, note not to add an extra Offset.

---

## Bundled Helper Scripts (`scripts/`)

Cross-platform Python scripts (macOS & Windows; install dependencies once with `pip install -r scripts/requirements.txt`, plus `playwright install chromium` if Chromium/Edge/Chrome is not already available). *(Note: `diecut_contour.py`, `rebuild_white_border.py`, and `cricut_sanitize.py` are for **pre-bordered die-cut stickers** or when a baked white border is explicitly requested—do not use them on borderless transparent-background designs.)*

- `scripts/svg2png.py` — Rasterizes SVG to exact pixel dimensions with `300 DPI` (or custom DPI) metadata and full alpha transparency (`resvg_py` / `playwright` / `cairosvg`, with macOS `svg2png.swift` fallback).
- `scripts/diecut_contour.py` — Computes a 2D Euclidean Distance Transform + Marching Squares + arc-length resampled Catmull-Rom cubic Bézier contour (`M ... C ... Z`) from any SVG or transparent PNG (only when baking a white die-cut border).
- `scripts/extract_sticker.py` — Probes edge colors and extracts pre-bordered die-cut stickers from flat beige/gray or white+shadow backgrounds.
- `scripts/rebuild_white_border.py` — Segments colored/ink artwork from white-shadow or fake-checkerboard backgrounds and rebuilds a clean solid `#FFFFFF` vinyl border via Euclidean Distance Transform (for pre-bordered stickers).
- `scripts/cricut_sanitize.py` — For pre-bordered die-cut stickers: keeps only the single largest connected opaque component, smooths outer cutlines via DPI-scaled Euclidean closing/opening + continuous SDF anti-aliasing, purifies `#FFFFFF` outer rims, and embeds exact DPI metadata for clean Cricut Print-Then-Cut tracing.
- `scripts/inspect_png.py` — Cross-platform PNG QA inspector (dimensions, color mode, DPI metadata, alpha range, plus edge-roughness jitter and `cutline=SMOOTH/ROUGH` verification for pre-bordered transparent stickers).

*(Legacy macOS-only `.swift` equivalents remain in `scripts/` for reference.)*

---

## Technical Pitfalls to Avoid

- **Embedded Logos in Master SVGs**: Embed raster brand logos as `data:image/png;base64,...` URIs inside `.svg` files so they render identically across macOS, Windows, and vector editors.
- **No `qlmanage` in sandbox**: Always rasterize with `python scripts/svg2png.py`.
- **Optical Vertical Centering**: When targeting macOS CoreSVG compatibility, `dominant-baseline="central"` can shift slightly high on uppercase display text; compute optical cap-height center via `y = cy + fontSize * 0.35`.
