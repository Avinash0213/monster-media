# Monster Media — website

Static site for Monster Media (organic-first content & social media agency), deployed with GitHub Pages.

- `site/` — the published site (static export: `index.html`, `nx/` scripts/styles/fonts, `frames/` scroll-film image sequence, `logo/`, `og.jpg`)
- `.github/workflows/pages.yml` — deploys `site/` to GitHub Pages on every push to `main`

`frames/d/` holds the 1920×1080 desktop sequence (24 fps, 264 frames) and `frames/m/` the 1280×720 mobile sequence (20 fps, 220 frames).
`scripts/make-mobile-frames.sh` regenerates the mobile set from the desktop set.

Preview locally: `cd site && python3 -m http.server 8000`, then open http://localhost:8000
