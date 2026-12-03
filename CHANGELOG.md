<h1 align="center">Themis Endocris Changelog</h1>

<p align="center">
  <a href="#rc-i">RC I</a>
</p>

---

## Release Summary

| Release | Title | Date | Highlights |
|---|---|---|---|
| RC I | Themis | 3 Dec 2026 | Renamed Themis Endocris; body-map Home; gland pages with Overview, Hormones and Functions; new 3D models; split files and single-file build |

---

## RC I

*Themis · 3 December 2026*

**Changed**
- Renamed from Corpus Glandula to Themis Endocris, with the tagline "Balance through hormones"; new banner.
- Home is now a body map: the 3D body sits in the middle with gland tiles on both sides, ordered from head to pelvis.
- Glands in the body view are realistic pictures seen through a semi-transparent skin, in both the male and the female body.
- Each gland page is split into Overview, Hormones and Functions, with professional titles and captions.
- Neutral, flat visual theme with no glows; IBM Plex Sans throughout, embedded so it works offline.
- Breast development starts at puberty and the breast grows and shrinks naturally through adulthood, pregnancy and menopause.
- Split the single `index.html` into `index.html`, `css/style.css`, `js/app.js` and `js/data/`.

**Added**
- New male and female bodies (Male base mesh by bhagath2005, Female base mesh by Drazen).
- Breast development rendered from the Human Female Breast Anatomy model (Anatomy by Doctor Jana).
- Sperm model (Mercado Tres D) with its swimming animation inside the seminiferous tubule.
- Testosterone and body hair: the Male Body model (Alexander Antipov) with a puberty switch and slider; pubic, armpit and facial hair grow in that order.
- Hormone cards with target organ and the effects of too much and too little.
- Regulation cards showing each gland's negative or positive feedback loop.
- Disorders card on every gland, with "Show in simulation" opening the matching simulation state.
- Single-file offline build, `dist/Themis-Endocris.html`, made by `tools/build_single.py`.
- Credits with © attribution and licence for every model.

**Fixed**
- Scroll hint no longer covers the last buttons after the page or its content changes size.
- Bone and kidney tubule images are shown at a readable size on large screens.
- Snapshot export still produces one self-contained file when the app runs from separate files.

---

<p align="center"><sub><a href="README.md">README</a> · <a href="https://themis-endocris.stark-kodex.workers.dev">Launch the Simulator</a></sub></p>
