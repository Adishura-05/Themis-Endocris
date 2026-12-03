<p align="center">
  <img src="assets/banner.png" alt="Themis Endocris, Interactive 3D Endocrine System Simulator" width="100%">
</p>

<h1 align="center">Themis Endocris</h1>

<p align="center"><i>Balance through hormones</i></p>

<p align="center"><b><a href="https://themis-endocris.stark-kodex.workers.dev">Launch the Simulator</a></b></p>

<p align="center">
  <a href="#about">About</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#glands">Glands</a> ·
  <a href="#controls">Controls</a> ·
  <a href="#offline-use">Offline Use</a> ·
  <a href="#technology">Technology</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#releases">Releases</a> ·
  <a href="#license">License</a>
</p>

---

## About

Themis Endocris is an interactive endocrine system simulator for biology classrooms. A 3D male or female body shows every gland in place; each gland opens its own page with the hormones it releases, how they are regulated, the disorders they cause and live simulations students can control.

| Section | What it teaches |
|---|---|
| Home | Where each gland sits: a rotatable 3D body with realistic glands seen through the skin |
| Overview | What the gland does, the key point to remember, and its disorders |
| Hormones | Each hormone's target, the effect of too much and too little, and its feedback loop |
| Functions | Simulations: blood glucose, metabolic rate, blood calcium, heart rate, growth, ovulation, breast development, body hair, sperm formation |

It runs in any modern browser on phones, tablets, laptops and classroom smart panels, or offline from a single HTML file.

## Screenshots

<table>
  <tr>
    <td width="50%"><img src="assets/screenshots/screen-1.jpg" alt="Home with the male body and glands seen through the skin"><br><sub><b>1 · Home</b> · male body, glands in place, pancreas highlighted</sub></td>
    <td width="50%"><img src="assets/screenshots/screen-2.jpg" alt="Home with the female body, ovary and uterus"><br><sub><b>2 · Home</b> · female body with ovary and uterus</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/screen-3.jpg" alt="Pituitary growth hormone simulation"><br><sub><b>3 · Pituitary</b> · growth hormone, dwarfism and gigantism</sub></td>
    <td width="50%"><img src="assets/screenshots/screen-4.jpg" alt="Thyroid hormones and negative feedback"><br><sub><b>4 · Thyroid</b> · thyroxine, target, excess, deficiency, feedback</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/screen-5.jpg" alt="Pancreas blood glucose regulation with low insulin"><br><sub><b>5 · Pancreas</b> · low insulin after a meal: diabetes mellitus</sub></td>
    <td width="50%"><img src="assets/screenshots/screen-6.jpg" alt="Adrenal fight-or-flight response with beating heart"><br><sub><b>6 · Adrenal</b> · adrenaline raises the heart rate</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/screen-7.jpg" alt="Ovary breast development during pregnancy"><br><sub><b>7 · Ovary</b> · ovulation and breast development</sub></td>
    <td width="50%"><img src="assets/screenshots/screen-8.jpg" alt="Testis sperm formation in the seminiferous tubule"><br><sub><b>8 · Testis</b> · sperm forming in the seminiferous tubule</sub></td>
  </tr>
</table>

## Glands

| Gland | What You See | Tap to Explore |
|---|---|---|
| Pituitary | Growth hormone and vasopressin; links to every gland it controls | Growth slider on a 3D figure; water reabsorption in the kidney tubule |
| Pineal | Melatonin and the sleep–wake cycle | Day and night switch |
| Thyroid | Thyroxine and metabolic rate; TSH feedback | Thyroxine slider; iodine deficiency and goitre |
| Parathyroid | Parathormone and blood calcium | PTH slider; calcium leaving bone (Haversian system) |
| Adrenal | Adrenaline and the fight-or-flight response | Stress trigger with a beating 3D heart |
| Pancreas | Insulin and glucagon; blood glucose feedback | Insulin and glucagon sliders, meal and fasting, live glucose trace |
| Ovary | Estrogen and progesterone | Ovulation sequence; breast development from puberty to menopause |
| Testis | Testosterone | Puberty switch grows facial, armpit and pubic hair; sperm forming in the tubule; voice change |
| Uterus | Oxytocin from the posterior pituitary; positive feedback | Contractions on and off |

**Concepts:** Endocrine and Exocrine Glands · Hormones as Chemical Messengers · Target Organs · Hypothalamus–Pituitary Control · Negative and Positive Feedback · Homeostasis · Blood Glucose Regulation · Iodine and Goitre · Calcium Balance · Fight-or-Flight Response · Growth Hormone Disorders · Diabetes Mellitus and Insipidus · Secondary Sexual Characters · Ovulation · Spermatogenesis · Puberty, Pregnancy and Menopause

## Controls

| Control | Function |
|---|---|
| Gland tiles beside the body | Hover to light up the gland on the body, tap to open its page |
| Male · Female | Switch the body and its sex-specific glands |
| Drag, pinch, scroll | Rotate and zoom the body |
| Round buttons on the body | Auto-rotate, reset view, X-ray |
| Overview · Hormones · Functions | Switch sections on a gland page |
| Show in simulation | Opens Functions with the disorder already set |
| Tabs | Each gland opens in its own tab; Home stays first |
| Top-right buttons | Save snapshot, save settings, full screen, credits |

## Offline Use

`dist/Themis-Endocris.html` holds the whole app (layout, styles, code, fonts, 3D models and renders) in one file. Open it in a browser from a phone, a laptop or a USB stick. The gland and tissue photographs load from GitHub on first use. Rebuild it after changes with `python3 tools/build_single.py`.

## Technology

HTML · CSS · JavaScript · WebGL · Canvas 2D · glTF · Cloudflare Pages

<details>
<summary><b>Project files</b></summary>

| File | Contents |
|---|---|
| `index.html` | Layout: tab bar, body map, gland tiles, credits |
| `css/style.css` | Theme and responsive layout for phone, tablet and smart panel |
| `js/app.js` | Body renderer, gland pages, hormones, feedback loops, disorders, simulations, snapshot export |
| `js/data/body-mesh.js` · `body-mesh-hi.js` | Male and female bodies (canvas and WebGL detail levels) |
| `js/data/gland-icons.js` | Realistic gland pictures for the body map and tiles |
| `js/data/model-renders.js` | Breast development stages and sperm animation frames |
| `js/data/heart-mesh.js` | Beating heart for the adrenal simulation |
| `js/data/gh-figure-mesh.js` | Figures for the growth hormone simulation |
| `js/data/ovary-image.js` · `tubule-image.js` | Ovary section and seminiferous tubule images |
| `assets/fonts/` | IBM Plex Sans (400, 500, 600, 700) |
| `assets/<Gland>/` | Gland and tissue photographs |
| `tools/build_single.py` | Merges everything into one offline file, `dist/Themis-Endocris.html` |
| `dist/Themis-Endocris.html` | Single-file build: HTML, CSS, JS, fonts and all models in one page |
| `assets/banner.png` · `assets/screenshots/` | Banner and screenshots |

</details>

## Credits

| Contributor | Role |
|---|---|
| Aditya Sai Prasad, M.Sc Agri Entomology (ASRB NET) | Concept and Science |
| Anthropic Claude Opus 5.5 | Development |
| OpenAI Astra 6 | Image Generation |
| Perplexity Sonar 2 | Scientific Reasoning |

<details>
<summary><b>3D models</b></summary>

| Asset | Model | Creator | Licence |
|---|---|---|---|
| Male body | [Male base mesh](https://skfb.ly/op99q) | [bhagath2005](https://sketchfab.com/bhagath2005) | CC BY 4.0 |
| Female body | [Female base mesh](https://skfb.ly/6V8Pz) | [Drazen](https://sketchfab.com/drazenk) | CC BY-SA 4.0 |
| Breast development | [Human Female Breast Anatomy](https://skfb.ly/NOn6) | [Anatomy by Doctor Jana](https://sketchfab.com/docjana) | CC BY 4.0 |
| Body hair | [Male Body](https://sketchfab.com/3d-models/male-body-15a422001834483c9750ce6117d59cc1) | [Alexander Antipov](https://sketchfab.com/Dessen) | CC BY 4.0 |
| Sperm | [Sperm](https://skfb.ly/6sEAS) | [Mercado Tres D](https://sketchfab.com/DavidMercado) | CC BY 4.0 |
| Beating heart | [Realistic Human Heart](https://skfb.ly/oyBCT) | [neshallads](https://sketchfab.com/neshallads) | CC BY 4.0 |
| Growth figure, male | [Free Pack - Male Base Mesh](https://www.fab.com/listings/6ea2f53a-fe66-4c16-8a6b-7ffa2037075c) | [PolyOne Studio](https://www.fab.com/sellers/PolyOne%20Studio) | Free via Fab |
| Growth figure, female | [Free Pack - Female Base Mesh](https://www.fab.com/listings/ed8bc44c-7edb-4ebb-bc10-1f720798b0b8) | [PolyOne Studio](https://www.fab.com/sellers/PolyOne%20Studio) | Free via Fab |

The bodies were scaled to one frame, decimated for the browser and given the glands; the female body was turned to face forward. The breast model was rendered as still views for puberty, adulthood, pregnancy and menopause, with the breast reshaped for each stage. The Male Body model was rendered in 11 stages of puberty, with pubic, armpit and facial hair growing in that order. The sperm model's swimming animation was rendered as frames and placed in the seminiferous tubule. The heart has an animated cardiac cycle, and the growth figures were reshaped to show dwarfism and gigantism. Licences: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

</details>

<details>
<summary><b>Libraries and fonts</b></summary>

| Component | Licence |
|---|---|
| IBM Plex Sans | SIL OFL 1.1 |

</details>

## Releases

| Release | Title | Date |
|---|---|---|
| [RC I](CHANGELOG.md#rc-i) | Themis | 3 Dec 2026 |

## License

Code distributed under the GNU General Public License v3.0 (GPL-3.0). 3D models keep their own Creative Commons licences (see Credits); changes to the female body model are shared under CC BY-SA 4.0.

---

<p align="center"><sub><a href="https://github.com/Dray-Ashcroft/Themis-Endocris">GitHub</a> · <a href="https://codeberg.org/Dray-Ashcroft/Themis-Endocris">Codeberg</a> | Hosted on Cloudflare Pages</sub></p>
