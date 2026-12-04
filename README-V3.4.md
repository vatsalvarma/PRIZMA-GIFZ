# PRIZMABRIXX / GIFZ V3.4 — Editorial Edition

Open `index.html` to review the approved warm off-white / charcoal / forest-green design. Existing V3.3 commerce and live studio functionality is preserved. Original embedded executive gift-box photograph and existing PRIZMABRIXX wordmark are unchanged. The laptop mockup is a design reference only (`artwork-masters/approved-editorial-reference.png`); it is not embedded as a website screenshot in the hero. The live page uses the real responsive layout, one hero CTA, and search below the hero; on other pages search stays in the header. Georgia/system font stacks avoid external font downloads. The original printing finish controls remain available because those are product features, not decorative UI.

`editable/editorial.css` and `editable/editorial.js` contain the new theme and small navigation enhancement. They are already embedded in `index.html` and `frontend/public/v33.html` (the inherited file name is kept for React route compatibility). 70/70 original browser assertions plus 10/10 editorial-specific assertions passed in Chromium, using local set_content. See `test-results.json` and `editorial-test-results.json`. Run `python test_v33.py` and `python test_editorial.py` to reproduce. These are targeted checks, not certification of accessibility or production readiness. No actual customer messages were sent. Desktop and mobile homepage screenshots were captured in fresh browser sessions.

## Inherited integration and scope notes

See START-HERE.md for security and production limitations.
