# PRIZMA-GIFZ V3.4 — Editorial Edition (GitHub Pages)

- **Live site:** https://vatsalvarma.github.io/PRIZMA-GIFZ/
- **Repository:** https://github.com/vatsalvarma/PRIZMA-GIFZ

| Editorial Home | Catalogue Shop |
| --- | --- |
| ![Home Desktop](home-desktop.png) | ![Shop Desktop](shop-desktop.png) |

| Live Studio | Sample Branded Export |
| --- | --- |
| ![Studio Desktop](studio-desktop.png) | ![Sample Branded Concept](sample-branded-concept.png) |

> Deployed automatically to GitHub Pages via `.github/workflows/deploy-pages.yml` on pushes to `main` (publishing `index.html`, `.nojekyll`, preview screenshots, `catalogue-images/`, and `artwork-masters/`, while keeping `PRIVATE_DO_NOT_DEPLOY/` excluded via `.gitignore`).

---

# V3.4 editorial release

Read START-HERE.md first. The notes below describe inherited source and setup; they do not imply the full production backend is integrated.

# PRIZMA-GIFZ V3.1 — integrated commercial workflow prototype

## Review immediately
Open `frontend/public/v31.html` in Chrome or Edge. This is the same self-contained file as the distributed standalone HTML. No internet, server or installation is required for the interactive prototype. All business records are simulated; use test data only. Where browser local storage is permitted, data remains in that browser. Use Operations > Export demo records for a copy. If storage is blocked or full, a notification appears; do not depend on it for real orders. Uploaded existing video is preview-only and not persisted. SVG previews are illustrative and not exact vendor dielines. Browser WebM export is a six-second silent concept slideshow, not generated cinematic footage.

## What's included
- 20 industry contexts, 30 illustrative products, 12 ready-made kits; recommendations based on industry, recipient, occasion, budget, quantity, dispatch date, exclusions and brand style.
- Live estimated kit pricing; integer MOQ 50; target 35% gross margin on illustrative direct cost. Supplier cost editing in Operations; historic request estimates are snapshots. No GST, freight or actual supplier validation. Pricing uses round-up to whole rupees on each line.
- Per-product artwork: company text, message, upload logo/customer image, colour, move, rotate, scale within illustrative boundary, PNG proof export, saved revisions. Reference photos and video review. Local animated video preview and WebM export.
- Enquiry and purchase request, versioned artwork review and customer approval/revision, manual simulated production/QC/dispatch/delivery. Customer and operations dashboards, recurring programme configuration, support tickets and demo data export. No payments, external notifications, courier booking, recurring execution or actual fulfilment.
- Responsive layout; generated hero artwork retained from V2; 12 curated photographic kit concepts and 30 individual AI-generated product thumbnails; custom recommendations show selected product thumbnails. Editable artwork remains vector-based.

## Source architecture and status
`prototype/template.html`, `prototype/app.js` and `frontend/src/v31/engine.ts` are the V3.1 review application source. Build both preview variants using `python prototype/build.py` (Python standard library only, uses the included compiled engine). To recompile the TypeScript engine first, run `python prototype/build.py --compile-engine` (requires global TypeScript compiler). The supplied compiled output is ready to use.
`frontend/` retains the V2 React/TypeScript/Vite/Tailwind code and dependency list, with V3.1 mounted as an isolated HTML iframe at `/gifz/`; the earlier React storefront is `/gifz/legacy`, and V2 admin route is `/gifz/admin`. This is a bridge for review, **not** a native React rewrite of the V3.1 workflow. Not all requested libraries are used by the new standalone application. React build/dependencies were not verified in this environment.
`backend/` retains the V2 Spring Boot/Java17 JWT/JPA/MySQL enquiry and upload implementation. Adds V3.1 static catalogue and server-side illustrative price endpoint (`GET /api/gifz/v31/catalog`, `POST /api/gifz/v31/estimate`, e.g. `{"quantity":50,"items":["notebook","pen"]}`). Java was not compiled; V3.1 browser workflow does not call these APIs. `deploy/schema.sql` is the existing V2 enquiries schema, not a production V3.1 relational data model. No customer accounts or protected multi-tenant V3.1 dashboard endpoints are available.

## Validation
- TypeScript engine compiled in strict mode; browser JS syntax checked.
- `node prototype/test-engine.mjs` — 294 cases passed: 150 item/quantity pricing cases, six invalid quantities, duplicate and unknown product rejection, 60 recommendation briefs across 20 industries, impossible budget, 75 rotated artwork boundary cases.
- Chromium desktop rendered HTML test: 12 cards; recommendation, quantity validation, logo/reference upload, PNG export, WebM export, purchase request, operations quote review and artwork publication, customer approval and purchase confirmation, recurring programme, support ticket, production/QC/dispatch/delivery, support resolution. No page JS errors. Direct file/localhost navigation blocked by environment, so set_content used; real-origin persistence/reload was not verified. Browser PDF printing and uploaded video playback were not separately tested. 
- Chromium mobile rendered HTML test: no horizontal overflow at 390px across seven pages. Not a comprehensive device/accessibility/performance audit.
- No Maven, production API or DB integration tests; no payment/security testing. Tests are sample acceptance checks, not a production guarantee.

## Production integration required
1. Supplier-approved SKU data, actual costs and available print templates; confirm realistic delivery commitments. Use actual artwork and product photos for commercial proofs.
2. Implement authenticated customer / operations roles, tenant separation, relational schema, immutable server-calculated quotation, durable artwork storage and audit trails. Move V3.1 workflows to native React components with API-backed mutations. Protect upload endpoints, rate limits, privacy and retention.
3. Integrate verified payment and reconciliation, order/invoice lifecycle, shipping tracking, email/support channels, recurring scheduler and notifications. No live integrations have been made. Test with Spring Boot/JUnit, MySQL and end-to-end browser tests.
4. Parent site integration: confirm actual theme tokens; verify Nginx route `/gifz/` and `/api/gifz/`, build React with `npm install && npm run build`, backend with Maven Java 17 after configuring `.env.example` and database. Use isolated staging first; never expose this demo's unrestricted operations view as a real customer/admin interface.
