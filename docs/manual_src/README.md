# Manual sources

`build_manual.py` holds the text of both manuals (English and Portuguese) and writes
`manual_en.html`, `manual_pt.html` and the PDFs in `docs/`. It needs Python with Playwright
(Chromium).

The screenshots come from `shots.js`, which drives `PlatePrep.html` in headless Chromium over a
small demonstration campaign: eight source photographs of experiment UB1, 2026-07-07, taken from
the companion dataset (https://doi.org/10.5281/zenodo.21960679) and renamed `GOPR0731.JPG` …
`GOPR0738.JPG`; the corners clicked are those recorded in the dataset's manifest. `shots.js`
writes PNGs; `build_manual.py` expects them as JPEGs in `img/` (`<name>_en.jpg`, `<name>_pt.jpg`),
which is not versioned. The English PNGs, scaled to 1440 px, are the screenshots in `docs/assets/`.
