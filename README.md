# PRIZMA-GIFZ — V3.2.3 Live Gift Studio

Interactive corporate gifting catalogue and live brand customisation studio demo, configured for **GitHub Pages**.

- **Live site:** https://vatsalvarma.github.io/PRIZMA-GIFZ/
- **Repository:** https://github.com/vatsalvarma/PRIZMA-GIFZ

## Previews & Assets

| Desktop Studio | Sample Branded Export |
| --- | --- |
| ![Studio Desktop](studio-desktop.png) | ![Sample Branded Concept](sample-branded-concept.png) |

| Base Lifestyle Scene | Mobile Studio |
| --- | --- |
| ![Coffee Scene](coffee-scene.webp) | ![Studio Mobile](studio-mobile.png) |

## Included Static Files

- `index.html` — Self-contained interactive studio, 216-entry catalogue, gift finder, kit builder, quote preview, and browser-local demo workspaces (with 169 embedded JPEG/WebP images so SVG-to-PNG and WebM exports work cleanly without cross-origin tainting).
- `coffee-scene.webp` — Base 1536×1024 unbranded lifestyle concept scene.
- `sample-branded-concept.png` — Example 2304×1536 exported branded scene.
- `studio-desktop.png` & `studio-mobile.png` — Desktop and mobile studio reference renders.
- `.nojekyll` — Ensures GitHub Pages serves static files directly without Jekyll processing.
- `.github/workflows/deploy-pages.yml` — Automated GitHub Actions workflow to publish the static site to GitHub Pages on pushes to `main`.

## GitHub Pages Setup

In the GitHub repository settings (**Settings → Pages → Build and deployment**):
- Choose **GitHub Actions** as the source to use `.github/workflows/deploy-pages.yml`, **or**
- Choose **Deploy from a branch** (`main` / `/ (root)`) since `index.html`, `.nojekyll`, and all image assets are available at the repository root.

## Notes & Disclaimers

- Prices, lead times, and product previews are indicative studio demo visuals; supplier verification, physical print proofs, taxation, and freight require confirmation.
- State and demo requests persist only in your browser's `localStorage`; no backend endpoints, live payments, or private supplier records are deployed.
- See [START-HERE.md](START-HERE.md) for the full build and verification notes.
