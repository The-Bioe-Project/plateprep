<p align="center"><img src="docs/assets/banner.png" alt="PlatePrep — from field photographs to rectified settlement-plate imagery" width="100%"></p>

<p align="center"><a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.2.1-176578?style=flat-square&labelColor=0A2F3A" alt="Version"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-4E9346?style=flat-square&labelColor=0A2F3A" alt="License: CC BY 4.0"></a> <a href="https://www.projetobioe.com/plateprep.html"><img src="https://img.shields.io/badge/live%20app-projetobioe.com-1E7D91?style=flat-square&labelColor=0A2F3A" alt="Live app"></a> <a href="#"><img src="https://img.shields.io/badge/interface-EN%20%2F%20PT-84BFCC?style=flat-square&labelColor=0A2F3A" alt="Bilingual"></a> <a href="https://doi.org/10.5281/zenodo.21959574"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.21959574.svg" alt="DOI"></a> <a href="CITATION.cff"><img src="https://img.shields.io/badge/cite-CITATION.cff-DCEEF2?style=flat-square&labelColor=0A2F3A" alt="Cite"></a></p>

**From field photographs to rectified, fixed-scale settlement-plate imagery — in the browser.**

*[Versão em português → README.pt.md](README.pt.md)*

PlatePrep prepares **settlement-plate** campaign photographs for annotation in
[CoralNet](https://coralnet.ucsd.edu) and other platforms, in a single guided browser workflow:
campaign metadata → per-plate triage → selection → cropping corrected for perspective and, under
water, for refraction, at fixed physical scale → named images + ready-to-import CSVs + a
crop-geometry manifest + optional iFDO metadata.

- **Single file, no installation** — `PlatePrep.html` runs in any Chromium-based desktop browser.
- **Bilingual** interface (English / Portuguese), switchable at any time.
- **Photos never leave your computer** — all image processing is local. The only optional network
  call is the weather lookup (Open-Meteo).
- **Corrects flat-port refraction** — photographs taken under water are corrected before the plate
  is rectified, from the field of view the camera records in each file; no calibration target.
- **Reproducible by design** — every crop's four source corners and the correction applied are
  recorded in a manifest, so any crop can be re-derived and operator error can be screened without
  re-inspecting images.

**Try it now:** <https://www.projetobioe.com/plateprep.html> (hosted instance, HTTPS)

## The 5-step workflow

| Step | What happens |
|---|---|
| **1 · Set up** | Experiment, site, photographer, depth, number of plates, plate size and the plate → treatment map. **Date, camera and GPS are read from the photos' EXIF**; without GPS (e.g. GoPro HERO12), type coordinates or pick a **saved site**. **The medium is required** (in air, or under water — sea, fresh or another refractive index): under water PlatePrep corrects the refraction at the camera's flat port. One click fetches the day's **weather from Open-Meteo** (air temperature and conditions from its historical service, based on the ERA5 reanalysis; water temperature from its marine service). Everything is editable. |
| **2 · Triage** *(optional)* | The campaign photos in sequence with EXIF time; click the **first photo of each plate** and the program groups and numbers the rest. Can be skipped. |
| **3 · Selection** | Thumbnail gallery; each photo shows its triage plate; check the ones to crop (already-cropped photos start unchecked). |
| **4 · Crop** | Click the plate's 4 corners → refraction correction (when on) and exact per-pixel homography rectification at **fixed scale** (image side = plate side), from the photograph at native resolution. A hidden corner can be placed from **two points on each of the edges that meet at it** (`E`). The plate is pre-filled from triage; treatment, file name and sequence are automatic. `Enter` saves and advances. |
| **5 · Finish** | The output folder receives the crops (`Plate##_T?_EXP_YYYY_MM_DD_##.JPG`, scale embedded in the JFIF header), **`metadata_coralnet.csv`** (import-ready), **`triage_mapping.csv`**, **`crop_manifest.csv/.json`** (the 4 corners and the correction of every crop), **`PlatePrep_ImageJ_scale.ijm`** (ImageJ calibration macro) and, optionally, an **iFDO** metadata file for the image set. |

### The workflow, in pictures

<table><tr><td width="50%"><img src="docs/assets/step1-setup.png" alt="Step 1 — Set up"><br><sub><b>1 · Set up</b> — campaign metadata pre-filled from EXIF/GPS; the medium the photographs were taken in; one-click weather (Open-Meteo).</sub></td><td width="50%"><img src="docs/assets/step2-triage.png" alt="Step 2 — Triage"><br><sub><b>2 · Triage</b> — click the first photo of each plate; the rest is grouped and numbered.</sub></td></tr><tr><td><img src="docs/assets/step4-crop.png" alt="Step 4 — Crop"><br><sub><b>4 · Crop</b> — four corners → refraction correction and fixed-scale homography; the outline follows the bowed plate edges; plate inherited from triage; name and notes automatic.</sub></td><td><img src="docs/assets/step4-edges.png" alt="Step 4 — Corner from edges"><br><sub><b>4 · Corner from edges</b> — a hidden corner placed at the intersection of the two edges that meet at it.</sub></td></tr><tr><td><img src="docs/assets/step5-finish.png" alt="Step 5 — Finish"><br><sub><b>5 · Finish</b> — crops, metadata CSV, triage map and crop manifest written to the output folder.</sub></td><td><img src="docs/assets/step5-ifdo.png" alt="Step 5 — iFDO"><br><sub><b>5 · iFDO</b> — FAIR metadata for the image set, pre-filled from the campaign.</sub></td></tr></table>

Full instructions, with screenshots, in the manuals: [`docs/Manual_PlatePrep_EN.pdf`](docs/Manual_PlatePrep_EN.pdf) · [`docs/Manual_PlatePrep_PT.pdf`](docs/Manual_PlatePrep_PT.pdf).

## Getting started

**Use the hosted instance** (recommended): open <https://www.projetobioe.com/plateprep.html> in
Google Chrome or Microsoft Edge, click *Choose folders and start*, and pick the input folder
(campaign photos, JPG/PNG) and an output folder.

**Or run it yourself:** download [`PlatePrep.html`](PlatePrep.html) and open it in Chrome. Direct
folder access uses the File System Access API, which needs a secure context (HTTPS or
`localhost`); opened from `file://` the browser may restrict folder access, in which case
PlatePrep falls back to packaging its results into a downloadable `.zip`. To self-host, serve the
single file statically over HTTPS — no build step, no backend.

### Requirements

- Chromium-based **desktop** browser (Chrome, Edge). Other browsers fall back to `.zip` output.
- Photos available on the local disk (in Google Drive, mark the folder *Available offline*).
- Internet only for the optional weather lookup (and for the `.zip` fallback, which loads JSZip
  from a CDN); all fields can be filled in manually.

## Outputs

| File | Contents |
|---|---|
| `Plate##_T<letter>_<EXP>_<YYYY>_<MM>_<DD>_<seq>.JPG` | Square, fixed-scale crops, corrected for perspective and (when on) refraction (`Placa`/`Plate` prefix configurable). Self-describing, machine-parseable names; an optional suffix after the sequence marks laboratory captures (`_LF` single photograph, `_LM` mosaic). **The physical scale (px/cm) is embedded in the JPEG's JFIF header** — nothing is drawn on the image; Photoshop, GIMP, QGIS, Python/PIL etc. open the crop already calibrated. Each file carries in its EXIF a unique identifier (`ImageUniqueID`), the date and camera of the source photograph and the software version. |
| `metadata_coralnet.csv` | One record per image with the columns CoralNet imports: `Name, Date, Experiment, Site, Treatment, Exposure_Days, Plate, Height (cm), Latitude, Longitude, Depth, Camera, Photographer, Water quality, Strobes, Framing gear used, White balance card, Comments`. `Exposure_Days` is computed from the deployment date; `Comments` carries the day's weather. |
| `triage_mapping.csv` | Original photo → plate / treatment / sequence — a permanent record of the campaign photo log. |
| `crop_manifest.csv` / `.json` | For every crop: the four source-image corner coordinates, working-canvas and source-file dimensions, output size, plate size and px/cm; the correction model and its parameters (`refr_model`, `medium`, `n`, `fov_diag_deg`, `fov_source`, `f_px`, `cx`, `cy`, `k1`, `k2`, `lens_mode`); how each corner was obtained (`corner_src`); camera and time of the source photograph; the crop's `image_uuid` and `sha256`. Re-derive any crop; quantify between-operator variability from the manifests alone. |
| `<image-set-name>_iFDO.yaml` | Optional. [iFDO](https://ifdo-schema.org) v2.1.0 metadata for the image set (Schoening et al., 2022): PlatePrep fills in campaign, position, depth, camera, capture fields, per-image identity and the calibration of the source photograph, and asks for context, people, licence and abstract. Required fields still empty are listed on screen and at the top of the file. |
| `rederive_log.csv` / `render_audit.csv` | Written by the *Re-derive crops from a manifest* mode (welcome screen): per-crop source-resolution log and mesh-seam audit — the executable form of the manifest's reproducibility promise. The mode repeats the correction recorded in each manifest or, for manifests written before v1.2, applies one chosen in the dialog, so a dataset cropped with an earlier version reaches the corrected geometry without re-clicking a corner. |
| `PlatePrep_ImageJ_scale.ijm` | ImageJ/Fiji macro that sets the global spatial calibration of the campaign's crops (`Set Scale… distance=<px> known=<cm> unit=cm global`). ImageJ's built-in JPEG reader ignores JFIF density, so run this once per session (*Plugins › Macros › Run…*). |

The plate → treatment map of the Bioē coating experiment (30 plates, treatments A–F) is built in
as a template and fully editable — including the treatment legend — for any other experiment.

## Refraction correction

A camera behind a flat port under water does not image as a pinhole: magnification grows away from
the image centre (pincushion distortion). Rectilinear camera modes (GoPro *Linear*) are calibrated
for air and do not remove it, so after a four-corner rectification the plate edges stay bowed and
part of the crop falls outside the plate. From v1.2.0, step 1 asks where the photographs were taken
and, under water, PlatePrep undoes the refraction before the homography. For a rectilinear camera
of focal length *f* (pixels) close behind a thin flat port, a point at radius *r<sub>d</sub>* from
the image centre belongs at

<p align="center"><i>r<sub>u</sub> = n f tan(asin(sin(atan(r<sub>d</sub> / f)) / n))</i></p>

with *n* the refractive index of the water (1.34 sea water, 1.333 fresh water, or typed). Nothing
is fitted: *f* follows from the diagonal field of view that GoPro cameras record in each file, or
from a field of view or 35 mm-equivalent focal length typed by the operator. For lenses that are
not rectilinear, a two-term radial polynomial (*k1*, *k2*) can be entered instead. Clicked corners
and output pixels pass through the same correction, and its parameters are written to the manifest.
The model is for a rectilinear lens: PlatePrep checks the lens mode that GoPro cameras record, and a
photograph that was not taken in Linear mode is not corrected and not saved under water.
Plate edges are straight, so they are a check that needs no target: in a corrected crop they run
along the image border.

## Known limitations (v1.2.1)

- Assumes flat, approximately square plates. Corner marking is manual: each corner must be visible,
  or the two edges that meet at it. Plates fouled to their margins, with neither visible, cannot be
  rectified reliably (automatic corner detection is on the roadmap).
- The refraction model is for a rectilinear camera close behind a thin flat port, with the optical
  axis at the image centre. Thick ports or a large gap between lens and port are not modelled; a
  well-centred dome port needs no correction (choose *In air*).
- The field of view and the lens mode are read from GoPro files only. For other cameras the field of
  view is typed, applies to every photograph of the campaign, and cannot be checked by the program;
  keep photographs from different cameras in separate campaigns.
- Weather data lag real time by a few days (ERA5); recent campaigns are filled in manually.
- Crops made before v1.2.0 carry no refraction correction, and crops made before v1.1.0 were
  decoded at up to 3600 px wide and rendered through a 26 × 26 mesh (see CHANGELOG). The manifest
  tells which version and which correction produced a crop, and the re-derive mode regenerates it.

## Citing

If you use PlatePrep, please cite the archived software version:

> Galembeck, E. & Schlosser, C. F. (2026). *PlatePrep: browser-based preparation of settlement-plate imagery for annotation platforms* (v1.2.1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.24805955

Concept DOI (always resolves to the latest version): https://doi.org/10.5281/zenodo.21959574 · Machine-readable
metadata in [`CITATION.cff`](CITATION.cff) (GitHub's *Cite this repository* button). A methods paper
describing and validating the pipeline is under submission; this section will be updated with the
reference.

## Contributing

Issues and pull requests are welcome. PlatePrep is a single self-contained HTML file; the
rectification (`solveH`, `warpTo`), refraction correction (`makeCorr`, `corrUnd`, `corrDis`), EXIF, CSV, iFDO and manifest logic are plain JavaScript with no
dependencies. Please describe your browser and a minimal photo set when reporting a bug.

## License and credits

**CC BY 4.0** — see [`LICENSE`](LICENSE).

**Bioē Project** — Institute of Biology, University of Campinas (Unicamp), Department of
Biochemistry and Molecular Biology, with the Centre for Marine Biology (CEBIMar/USP).
Funding: FAPESP — *Technological Innovation Programs / PROASA – Program for the South Atlantic
Ocean and Antarctic Sciences*, Research Project – Regular, Call for Proposals (2025), 1st Cycle,
grant **#2025/0787809**.

Weather data: [Open-Meteo](https://open-meteo.com) (historical service based on the ERA5
reanalysis; marine service).

<p align="center"><img src="docs/assets/footer.png" alt="Bioē · Institute of Biology · Unicamp · FAPESP #2025/0787809 · CC BY 4.0" width="100%"></p>
