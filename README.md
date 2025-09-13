Limor Shaked — Bilingual Catalog (HE/EN)

Overview
- Static site with HE/EN pages loading product data from JSON in `data/`.
- Strict rule: Directions, Key Actives, INCI, Warnings, Volume must match the back label exactly as printed. When unknown, keep TODO.

Key Files
- `data/products_he.json` / `data/products_en.json`: Product data per language.
- `data/field_tracker.csv`: Source-of-truth tracker for PDF-extracted/back-label text per product.
- `data/image_mapping.csv`: Logical mapping of image files (front/back) to product IDs.
- `data/categories.json`: Initial category assignments for filters.
- `assets/app.js`: Loads JSON, renders grid/product pages, injects JSON‑LD Product, Breadcrumbs, and OG/Twitter.

Add/Update Data
1) If you add new back labels (PDF):
   - Place PDFs in project root or `./pdfs/`.
   - (Optional) Extract text for convenience using Poppler:
     - powershell -NoProfile -ExecutionPolicy Bypass -File tools/extract_from_pdfs.ps1

2) Fill tracker with exact “as printed” strings (from PDFs):
   - Open `data/field_tracker.csv` and copy/paste the exact text for: directions, key_actives (only if explicitly printed), inci (single string), warnings, volume.
   - For anything missing/unreadable, leave TODO and add a short note.

3) Update product JSONs:
   - Mirror the same values into `data/products_he.json` and `data/products_en.json`.
   - Keep order/punctuation for INCI exactly as printed. Do not reorder or rename ingredients.

Images
- Keep existing filenames; map them logically in `data/image_mapping.csv` to `images/<id>-front.jpg` / `images/<id>-back.jpg`.
- Use meaningful `images.alt` per product without keyword stuffing.

SEO & Structure
- `assets/app.js` injects:
  - Canonical + `hreflang` (he/en/x-default) on product pages.
  - JSON‑LD Product + BreadcrumbList per product.
  - Open Graph + Twitter tags (title/description/image/locale).
- `robots.txt` and `sitemap.xml` are included; replace https://example.com with your domain before deploying.

Accessibility & RTL
- HE pages use `dir="rtl"`, EN uses `dir="ltr"`.
- Images are lazy‑loaded and sized to reduce CLS.
- Search/filter controls have ARIA labels; keyboard focus is supported by default.

Quality Checklist (each product)
- Both languages render with the correct name/subtitle/tagline.
- Directions/Warnings/INCI/Volume match the back label exactly (or TODO present with note).
- JSON‑LD Product present; OG/Twitter meta present on product pages.
- `images.alt` set; front/back mapped in `data/image_mapping.csv`.

Troubleshooting INCI from PDFs
- Some PDFs contain multi‑column layouts that interleave lines in text extraction.
- Prefer single‑page back label PDFs or sharp back photos for clean INCI.
- When in doubt, keep INCI as TODO and request a sharper back image/PDF.

