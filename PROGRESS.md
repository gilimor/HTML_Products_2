# Project Progress and Resumption Guide

This file tracks what’s done, what’s pending, and how to resume. Keep this updated after each change. Share this path when starting a new chat so the agent can sync context.

Repo path: `C:\Limor Shaked Products\HTML_Products`
Primary spec: `MASTER_PROMPT.md`

## Status Summary
- Brand/context: Set in spec. OK
- Assets: CSS/JS present. HTML for HE/EN present.
- JSON: `data/products_en.json` OK-ish; `data/products_he.json` updated for Directions/Warnings/Volume from existing texts; Key Actives/INCI pending verification where unclear.
- Encoding: Templates and data are UTF‑8. Terminal may show `?` unless set to UTF‑8 (see Encoding Notes).

## Completed
- Audit repo structure and files
- Add `MASTER_PROMPT.md` to repo
- Add this `PROGRESS.md` tracker
- Fix mojibake in HE/EN templates and standardize UTF‑8
- Replace `assets/app.js` (grid/product rendering, SEO, JSON‑LD, `id` preserved on lang switch); fix Hebrew strings and breadcrumbs
- Create `data/products_he_raw.json` backup; sanitize `data/products_he.json` with explicit TODO markers where needed
- Apply existing texts to `data/products_he.json` via `data/field_tracker.csv` (Directions, Warnings, Volume; partial Key Actives)
- Normalize EN diacritics for "Décolleté" in `data/products_en.json` (Pai)
- Improve accessibility: set `images.alt` (HE/EN) to a meaningful "name — subtitle" when placeholder/empty
- Fill HE key_actives from EN where clearly printed as Latin on back labels (applied: chang-rai-foam, ko-chang-acurenew, koh-phi-phi-clear)
- Implement marketing page rendering from `data/marketing_{he,en}.json` into `he/marketing.html` and `en/marketing.html`
- Improve search: index/subtitle/tagline plus marketing copy and benefits are searchable on the catalog page
 - SEO: add canonical/hreflang/OG/Twitter and JSON‑LD (WebSite/Organization) for index; SEO meta for marketing pages; support `?q=` initializing search
- **Fix Post Pages Navigation (Req 33)**: Moved navigation menu from bottom to top with proper styling - 19,151 post pages fixed (17,384 + 1,767 structure fixes)

## In Progress
- Optional: refine marketing copy (HE/EN) into `data/marketing_{he,en}.json`
- INCI (HE): verify and complete exact printed INCI strings product‑by‑product; keep TODO/VERIFY where unclear.

## Pending / Next
- Verify and complete Hebrew back‑label fields in `data/products_he.json` (INCI). Keep TODO where unclear; do not invent.
- Optional: normalize additional special characters in `data/products_en.json` if encountered
- Optional: map real image paths (current JSON uses logical `images/<id>-front/back.jpg`)
- QA pass: RTL layout, SEO meta, alt texts, keyboard nav

## Step‑By‑Step Resume Plan
1) Fix HE HTML (about/product/marketing) — ensure readable Hebrew, correct ARIA labels, and `dir="rtl"`. [DONE]
2) Fix EN HTML (replace replacement characters and strange punctuation, keep structure). [DONE]
3) Update `assets/app.js` — fix Hebrew messages, breadcrumbs, JSON‑LD brand strings; keep logic intact. [DONE]
4) Populate and verify `data/products_he.json` from the provided texts/PDFs. Do NOT invent INCI/actives. [IN PROGRESS]
5) QA checklist below. [PENDING]

## QA Checklist
- [ ] 11 products render in both languages
- [ ] No invented actives/INCI beyond the back label PDFs/texts
- [ ] Missing fields marked clearly as TODO
- [ ] Hebrew pages render RTL and text is readable (no mojibake)
- [ ] SEO `<title>`/`<meta name="description">` present on all pages
- [ ] Language switch keeps product `id` in product pages
- [ ] Images have `alt` text

## Encoding Notes (Shell)
- To see Hebrew correctly in terminal:
  - Run: `chcp 65001`
  - Run: `[Console]::InputEncoding  = [System.Text.UTF8Encoding]::new()`
         `[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()`
- Read files with explicit encoding:
  - `Get-Content -Encoding UTF8 data\products_he.json | Out-String`
  - `Get-Content -Encoding UTF8 he\index.html | Out-String`
- VS Code integrated terminal: use a font that supports Hebrew (Consolas / Cascadia Code) and ensure UTF‑8.
- Add real content to About pages (HE/EN) and new Professional pages with routines, layering, and safety guidance
- Add hero sections on index pages (HE/EN) with brand messaging and CTAs
- Update navigation to include Professional (all pages)
