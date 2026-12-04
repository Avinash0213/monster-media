# Monster Media — website

Static site for Monster Media (organic-first content & social media agency), deployed with GitHub Pages.

- `site/` — the published site (static export: `index.html`, `nx/` scripts/styles/fonts, `frames/` scroll-film image sequence, `logo/`, `og.jpg`)
- `.github/workflows/pages.yml` — deploys `site/` to GitHub Pages on every push to `main`

`frames/d/` holds the 1920×1080 desktop sequence (24 fps, 264 frames) and `frames/m/` the 1280×720 mobile sequence (20 fps, 220 frames).
`scripts/make-mobile-frames.sh` regenerates the mobile set from the desktop set.

Preview locally: `cd site && python3 -m http.server 8000`, then open http://localhost:8000

## Mobile tweaks

`site/` is a built export, so mobile fixes are applied to the built files by
`scripts/patch-mobile-film.py` (already applied; it refuses to run twice).
It adds a lighter 960×540 frame set for phones (`frames/s`, built by
`scripts/make-mobile-frames.sh`), removes canvas flicker, keeps scroll
progress stable when the mobile address bar hides, and fills the empty
bands around the film on phones with a blurred glow of the current frame.
