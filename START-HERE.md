# PRIZMABRIXX / GIFZ V3.4 — Editorial Edition

Open `index.html` to review the approved warm off-white / charcoal / forest-green design. Existing V3.3 commerce and live studio functionality is preserved. Original embedded executive gift-box photograph and existing PRIZMABRIXX wordmark are unchanged. The laptop mockup is a design reference only (`artwork-masters/approved-editorial-reference.png`); it is not embedded as a website screenshot in the hero. The live page uses the real responsive layout, one hero CTA, and search below the hero; on other pages search stays in the header. Georgia/system font stacks avoid external font downloads. The original printing finish controls remain available because those are product features, not decorative UI.

`editable/editorial.css` and `editable/editorial.js` contain the new theme and small navigation enhancement. They are already embedded in `index.html` and `frontend/public/v33.html` (the inherited file name is kept for React route compatibility). 70/70 original browser assertions plus 10/10 editorial-specific assertions passed in Chromium, using local set_content. See `test-results.json` and `editorial-test-results.json`. Run `python test_v33.py` and `python test_editorial.py` to reproduce. These are targeted checks, not certification of accessibility or production readiness. No actual customer messages were sent. Desktop and mobile homepage screenshots were captured in fresh browser sessions.

## Inherited integration and scope notes


## Preview
Open index.html in Chrome or Edge. It is a self-contained, editable HTML/CSS/JavaScript prototype with embedded assets. The customer homepage is the default. Shop → select products → Live studio → Cart → request quote. Use the sample coffee kit for the six-surface full-scene renderer. Staff demo is in the footer; it is not authentication. Do not enter real personal data.

## Developer integration
Target https://www.prizmabrixx.com/gifz/ (not deployed). The inherited Vite config sets base `/gifz/`; React Router uses basename `/gifz`. In frontend run npm install, then npm run dev or npm run build. The root React route loads public/v33.html in an iframe for exact visual reference. The approved design is index.html; editable/ contains the Option C and editorial overrides for inspection, already embedded in index.html. For production, migrate prototype flows into React components using the shared parent header/footer and actual parent design tokens. Parent source was not supplied; the warm ivory/charcoal/forest-green editorial design is an adaptation, not an exact match. The legacy React and Java sources are inherited foundations, not a fully migrated v3.3 backend. Do not deploy iframe demo to real buyers. Backend setup follows inherited README/.env.example (Java 17, Maven, Spring Boot, MySQL); revalidate deployment config and schema. Build not executed here.

## Public/private separation
Never upload PRIVATE_DO_NOT_DEPLOY, historical quotes, source catalogue originals, or commercial pricing mappings to a publicly served path. Public prototype contains neutral names, illustrative (not actual negotiated) costs and no detected supplier-name strings; verify image rights and mandatory product/food labels. Never treat the browser demo's state or hidden staff route as secure.

## Test results
70/70 targeted Chromium assertions passed using set_content (browser navigation to test origin blocked). Includes 28 layout checks (7 screens at 360, 390, 768, 1024 pixels), search/filter/pagination, comparison, wishlist, add/remove via quick view, brand placement, logo upload, PNG export, local enquiry, operations view and PIN syntax. Persistence in a real origin, payment, live supplier rates/availability, authentication, authorization, actual delivery, API/database integration, WCAG conformance and real user testing are unverified. Run python test_v33.py (Playwright, Pillow, Chromium installed); change browser executable as required. legacy-tests contains prior regression scripts for historical builds; not evidence of new release testing.

## Scope
216 entries and 20 curated collections remain. Existing photo studio is retained, with one calibrated six-item scene; other products use individual reference images or require calibration. Live AI generation, arbitrary photorealistic scenes, 3D, payment and live shipping not connected. No supplier-confirmed 50-unit prices or guaranteed delivery. Cart supports one unit of each selected SKU per gift kit; quantity applies to identical kits. No real orders or messages sent. The site has not been published.
