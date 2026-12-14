# Banner assets

| File | Purpose |
|---|---|
| `banner.svg` | The animated banner used in the profile README. Self-contained: both fonts are embedded as base64 woff2, because an `<img>` cannot load an external webfont. Honours `prefers-reduced-motion`. |
| `banner-static.png` | Still version of the same design, for places that cannot render SVG (LinkedIn, slide decks, PDFs). |
| `make-banner.py` | Regenerates `banner.svg`. Run `python3 make-banner.py` from this folder. |
| `fraunces.woff2`, `inter.woff2` | Latin subsets of [Fraunces](https://fonts.google.com/specimen/Fraunces) and [Inter](https://fonts.google.com/specimen/Inter), both under the SIL Open Font License 1.1. Embedded by the generator. |

The palette and typography match [nesrine-derouiche.pages.dev](https://nesrine-derouiche.pages.dev/):
coral `#d95448`, blush `#f2e4e4`, ink `#2b2626`, Fraunces for display and Inter for text.
