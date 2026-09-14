# Site pages — Bioē project website

Text published on the project's Google Sites (https://sites.google.com/unicamp.br/bioe),
under Experiments › PlatePrep and its User manual subpage. Written 2026-09-13, from
README.md and docs/Manual_PlatePrep_EN.pdf at v1.1.2.

---

## Experiments › PlatePrep

PlatePrep turns field photographs of settlement plates into annotation-ready imagery. It is a
single HTML file that runs in the browser — no installation, no server, and the photographs never
leave the computer. It was built for the Bioē coating experiment and is general enough for any
campaign of flat, approximately square plates.

### What it does

In five guided steps PlatePrep collects the campaign metadata — much of it read from the
photographs' EXIF and GPS, with an optional weather lookup — groups the photographs by plate, and
rectifies each plate through a four-corner homography at a fixed physical scale. The output folder
receives the named crops, a metadata table ready to import into CoralNet, the triage map, a crop
manifest recording the four source corners of every crop, the physical scale embedded in each JPEG
and an ImageJ calibration macro. Because the manifest records the corners, any crop can be
re-derived and between-operator variability measured without re-inspecting the images.

### How to cite

Galembeck, E. & Schlosser, C. F. (2026). PlatePrep: browser-based preparation of settlement-plate
imagery for annotation platforms (v1.1.2) [Software]. Zenodo. https://doi.org/10.5281/zenodo.21960482

The concept DOI, https://doi.org/10.5281/zenodo.21959574, always resolves to the latest version;
machine-readable metadata is in the repository's CITATION.cff file, behind GitHub's "Cite this
repository" button.

The validation data, the analysis code and the regression fixture are archived separately:
Galembeck, E. & Schlosser, C. F. (2026). PlatePrep — validation data, analysis code and regression
fixture. Zenodo. https://doi.org/10.5281/zenodo.21960679

A methods paper describing and validating the pipeline is under submission; this section will be
updated with the reference.

### Buttons

- Open PlatePrep → https://www.projetobioe.com/plateprep.html
- Source code on GitHub → https://github.com/The-Bioe-Project/plateprep
- User manual → site page (Experiments › PlatePrep › User manual)

---

## Experiments › PlatePrep › User manual

(Condensed from docs/Manual_PlatePrep_EN.pdf, v1.1.2.)

PlatePrep prepares settlement-plate campaign photographs for annotation in CoralNet and other
platforms, in a single five-step browser workflow: campaign metadata, per-plate triage, selection,
perspective-corrected cropping at fixed scale, and the writing of named images and CSVs into an
output folder. The interface is bilingual — the PT/EN toggle sits in the header. Photos never leave
your computer; the only external call is the optional weather lookup.

### Before you start

A Chromium-based desktop browser (Chrome or Edge). Direct folder access uses the File System Access
API; in browsers without it, the results are downloaded as a .zip at the end. The photographs must
be available on the computer — in Google Drive, mark the folder as Available offline. The weather
lookup needs internet at the moment you click it, but every field can also be filled in by hand.

Open PlatePrep in Chrome, click Choose folders and start, and pick the input folder (the campaign
photographs, JPG or PNG) and an output folder. The program reads the EXIF of every photo and moves
to step 1.

### The five-step workflow

Step 1 — Set up. Campaign metadata, typed once, composes each crop's file name and the metadata
table; date, camera and coordinates arrive pre-filled from EXIF/GPS. Plate count, triage numbering,
plate size (which fixes the crop scale) and the plate → treatment map are set here; one click
fetches the day's weather from Open-Meteo.

Step 2 — Triage (optional). Click the first photo of each plate; the program groups the rest and
numbers the plates. Produces triage_mapping.csv. Can be skipped.

Step 3 — Selection. Gallery of every photograph, tagged with its triage plate; check the ones to
crop. Already-cropped photographs start unchecked.

Step 4 — Crop. Click the plate's four corners, clockwise from the top left; fixed-scale homography,
native resolution, exact per-pixel rectification. Enter saves and advances.

Keyboard: Enter saves and advances; Backspace undoes a point, Esc clears them; S skips; Ctrl+wheel
zooms; Alt+drag pans; C centres, R rotates 90°; arrows nudge a point (Shift = 5 px).

Step 5 — Finish. Summary, then Write final files.

### What PlatePrep writes

Plate##_T?_EXP_YYYY_MM_DD_##.JPG (scale in the JFIF header) · metadata_coralnet.csv ·
triage_mapping.csv · crop_manifest.csv/.json · PlatePrep_ImageJ_scale.ijm.

### Tips and troubleshooting

Photo will not load (make it available offline) · no GPS (type lat/lon in step 1) · empty weather
(ERA5 lags a few days) · photograph on its side (R) · crop already exists (replace / new / discard,
shortcuts 1-2-3) · measuring in ImageJ (run the macro) · re-deriving crops (welcome screen).

### Buttons

- Manual (English, PDF) → https://github.com/The-Bioe-Project/plateprep/blob/main/docs/Manual_PlatePrep_EN.pdf
- Manual (PDF, em portugues) → https://github.com/The-Bioe-Project/plateprep/blob/main/docs/Manual_PlatePrep_PT.pdf

---

## Devices & Tools (pagina introdutoria) — 14/09/2026

> O PlatePrep passou de Experiments para **Devices & Tools**; a entrada em Experiments foi removida.

Devices & Tools gathers what the project builds in order to do its own work: the instruments that
go into the sea, the electronics that keep them running, and the software that turns what they
bring back into usable data. Each entry below has its own page — the measurements these devices
collect in operation are presented under Experiments.

**Monitoring and Signaling Buoys** — Autonomous platforms for maritime signaling and environmental
monitoring, built for remote sites where servicing is expensive and infrequent: the Wi-Fi TS buoys,
the current long-range LoRa network with its shore base stations, the T1 instrument buoy, and a
large oceanographic buoy under refit.

**DC–DC Converters** — Low-power boost converters developed to raise and stabilise the electrical
output of bioelectrochemical systems, so that it can be put to use in autonomous devices.

**PlatePrep** — Browser-based preparation of settlement-plate photographs for annotation in CoralNet
and other platforms: campaign metadata, per-plate triage, fixed-scale cropping and a crop manifest
that makes every crop reproducible. Published software, with its own DOI and a user manual.
