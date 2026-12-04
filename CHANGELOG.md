# Changelog

All notable changes to PlatePrep are documented here. Versions follow the build tag shown in the
application header.

## [1.2.1] — 2026-12-04

Three corrections to the refraction correction introduced in v1.2.0. Crops that v1.2.0 made from
Linear-mode photographs are unchanged, pixel for pixel.

- **Lens mode is checked.** GoPro cameras record the lens mode of each photograph. The flat-port
  correction assumes a rectilinear lens, so it is now refused for a photograph that was not taken
  in Linear mode: the crop panel says so and the crop is not saved. The operator can still crop it
  "in air", or with a radial polynomial of their own. Step 1 reports how many photographs of the
  campaign are in another mode. v1.2.0 read the mode and did not use it.
- **The field of view is not inherited.** A photograph whose file records no field of view used to
  take the value of the first file of the campaign that had one, which could belong to another
  camera or lens mode. It now gets no correction and cannot be saved until a value is typed in
  step 1. Step 1 lists every field of view found in the campaign and counts the files without one.
- **The medium is asked in every campaign.** The last choice is offered beside the field ("Previous
  campaign: … — use again") and no longer applied on its own.
- **Manifest:** new column `lens_mode` (the GoPro mode letter, `L` for Linear). Manifests written
  by v1.2.0 are read unchanged.
- **Re-derive mode**, when a correction is applied now, skips source photographs that are not in
  Linear mode and records them in `rederive_log.csv` as `lens-mode-not-linear-skipped`.

Verified in headless Chromium with a GoPro HERO12 photograph, a copy of it with the lens mode
changed to Wide, and a photograph without camera metadata: 21 checks of the three corrections and of
re-derivation, the five test sets of v1.2.0, and identical pixels between v1.2.0 and v1.2.1 for the
same photograph "in air" and "under water — sea water".

## [1.2.0] — 2026-12-03

- **Refraction correction for photographs taken under water.** A camera behind a flat port under
  water does not image as a pinhole: magnification grows away from the image centre (pincushion
  distortion), and rectilinear camera modes, calibrated for air, do not remove it. After four-corner
  rectification the plate edges stay bowed and part of the crop falls outside the plate. PlatePrep
  can now undo this before the homography. For a rectilinear camera of focal length *f* close behind
  a thin flat port, a point at radius *r_d* from the image centre moves to
  *r_u = n f tan(asin(sin(atan(r_d / f)) / n))*, with *n* the refractive index of the water.
  Nothing is fitted: *f* follows from the diagonal field of view the camera records in each file
  (GoPro GPMF `ZFOV`) or from a value typed by the operator (field of view, or 35 mm-equivalent
  focal length); *n* is 1.34 for sea water, 1.333 for fresh water, or typed. For lenses that are
  not rectilinear a two-term radial polynomial (*k1*, *k2*) can be entered instead. Clicked corners
  and output pixels pass through the same correction, and the plate outline drawn over the
  photograph follows the bowed edges.
- **Step 1 asks for the medium.** "In air", "under water — sea water", "fresh water" or another
  index must be chosen before going on; there is no silent default. The choice is remembered for
  the next campaign.
- **Corner from edges.** When a corner is hidden but the two plate edges that meet at it are
  visible, press <kbd>E</kbd> (or the button) and click two points on each edge: the corner is
  placed at their intersection, computed in the corrected geometry. The manifest records which
  corners were derived this way and their edge points.
- **iFDO export.** The Finish screen can write an iFDO file (image FAIR Digital Object, format
  v2.1.0; Schoening et al., 2022) for the image set: `<image-set-name>_iFDO.yaml`. PlatePrep fills
  what it knows (campaign, position, depth, camera, capture fields, per-image identity, calibration
  of the source photograph) and asks for the rest (context, people, licence, abstract, where the
  data will be published). Required fields still empty are listed on screen and at the top of the
  file.
- **File identity.** Every crop receives a random UUID, written to its EXIF (`ImageUniqueID`)
  together with the date and camera of the source photograph and the software version, and a
  SHA-256 of the finished file. Both are recorded in the manifest.
- **Capture type in the file name.** Optional suffix after the sequence: none = photographed in the
  water (every older name stays valid), `_LF` = single photograph in the laboratory, `_LM` =
  laboratory mosaic. Pre-selected from the file's metadata, confirmed in the crop bar, and written
  to the "Framing gear used" column of the platform table.
- **Manifest.** New columns: `src`, `refr_model`, `medium`, `n`, `fov_diag_deg`, `fov_source`,
  `f_px`, `cx`, `cy`, `k1`, `k2`, `corner_src`, `camera`, `src_datetime`, `image_uuid`, `sha256`.
  Older manifests are read unchanged. Corners are now snapped to whole source pixels *before*
  rendering, so the integer corners in the manifest reproduce the crop exactly.
- **Re-derive mode** applies the correction recorded in each manifest, or — for manifests written
  before v1.2 — a correction chosen in the dialog, with the field of view read from each source
  file. This is how a dataset cropped with an earlier version is brought to the corrected geometry
  without re-clicking a single corner.
- The tagline no longer says "annotation-ready". Manuals rebuilt, with their source in
  `docs/manual_src/`.

Verified (headless Chromium, real GoPro HERO12 and HERO13 photographs and a synthetic photograph
with known distortion): with "in air" the output is pixel-identical to v1.1.2; with the correction
the crop agrees with an independent implementation to the JPEG noise floor (MAE 0.6/255, against
3.4/255 for the uncorrected crop); a crop re-derived from its own manifest is pixel-identical to
the interactive one; a corner placed from edges falls within 4 px of the true corner with the
correction and 34 px without; the iFDO validates against the required fields, types and vocabularies
of the v2.1.0 schema.

## [1.1.2] — 2026-08-16
- Re-derive mode now **skips and flags** a crop when the source photograph's aspect ratio no longer
  matches the frame its manifest was recorded in (an EXIF-orientation drift a single scale factor
  cannot undo) instead of writing a distorted crop. Flagged rows appear in `rederive_log.csv` as
  `orientation-mismatch-skipped`.

## [1.1.1] — 2026-08-16
- **Re-derive crops from a manifest** (link on the welcome screen). Given a folder of source
  photographs, one or more manifests (`crop_manifest.csv/.json`, or the older
  `manifesto_recortes.*`) and an output folder, PlatePrep re-produces every crop from its recorded
  four corners with the current renderer — rescaling the corners exactly if the photograph is now
  read at a different resolution — and writes a new manifest in native coordinates,
  `rederive_log.csv` (source found / missing per crop) and `render_audit.csv` (mesh-line gradient
  ratio per crop). This is the executable form of the manifest's reproducibility promise, and it
  is how the dataset of the methods paper was regenerated with the release renderer.

## [1.1.0] — 2026-08-16
- **Native-resolution decoding.** Up to v1.0.5 photographs wider than 3600 px were decoded at
  3600 px (`MAX_DECODE_W`, a memory economy inherited from the prototype), so 27-MP GoPro frames
  (5568 × 4872) were rectified from a 0.65× working canvas — the "source-resolution discrepancy"
  reported in the methods paper (Section 3.3). Photographs are now decoded at full size (guard
  raised to 12 000 px); the manifest records the source file's own pixel dimensions (`file_w`,
  `file_h`) next to the working-canvas dimensions (`natW`, `natH`) so any downsampling is visible.
- **Per-pixel exact-homography rendering.** The 26 × 26 piecewise-affine mesh (canvas
  clip + drawImage) left faint periodic seams at the mesh pitch (paper, Section 3.4). Every output
  pixel is now mapped through the exact homography and sampled bilinearly (2 × 2 supersampled when
  the source is denser than the output grid), reading only the bounding box of the clicked
  quadrilateral. Regression fixture: v1.1.0 crops agree with the independent reimplementation to
  MAE ≤ 1.2/255, r ≥ 0.998, mesh-line gradient ratio 0.9–1.0× (no seam).
- Source-pixel cache so the live 300-px preview stays fluid while panning/zooming.

## [1.0.5] — 2026-08-16
- **Physical scale embedded in every crop.** The output density (px/cm = output size ÷ plate
  size, 200 px/cm by default) is written into the JPEG's JFIF header (APP0 density, dots/cm or
  dpi, whichever rounds exactly), so tools that honour it (Photoshop, GIMP, QGIS, Python/PIL,
  Bio-Formats…) open the crop already calibrated. Nothing is drawn on the image.
- **ImageJ/Fiji companion macro** `PlatePrep_ImageJ_scale.ijm` written to the output folder
  (ImageJ's built-in JPEG reader ignores JFIF density): one run sets the global scale
  (`Set Scale… distance=<px> known=<cm> unit=cm global`).
- `crop_manifest.csv/.json` gain `plate_cm` and `px_per_cm` per crop.
- Finish screen lists the density and the macro.

## [1.0.4] — 2026-08-15
- Weather source explicitly attributed to Open-Meteo (historical service, ERA5-based; marine
  service) in the interface, manuals and READMEs.
- Manuals (EN/PT) regenerated with current screenshots.

## [1.0.3] — 2026-08-14
- Clear notice when photographs carry no GPS in their EXIF (e.g. GoPro HERO12 Black).
- **Saved sites**: named coordinate presets (two project sites built in) stored in the browser;
  "Save this site" button; last position used is remembered and pre-filled when photos lack GPS.

## [1.0.2] — 2026-08-14
- Camera field became an explicit selector: *Automatic (each photo's EXIF)* / *Other — type the
  model*, with the detected model shown as a hint.
- Depth now has a unit selector (cm / m); the CSV records the value with its unit.

## [1.0.1] — 2026-08-14
- Experiment is validated before leaving step 1; the step bar is navigable backwards; Experiment
  is editable in the crop bar; `Enter` saves even with focus on the plate selector; EXIF reading
  progress shown for large campaigns.

## [1.0.0] — 2026-08-14
- First unified release: 5-step workflow (Set up → Triage → Selection → Crop → Finish), bilingual
  EN/PT interface, EXIF/GPS pre-fill, Open-Meteo weather lookup, editable plate → treatment map,
  optional triage feeding the crop step, fixed-scale homography cropping, `metadata_coralnet.csv`,
  `triage_mapping.csv` and `crop_manifest.csv/.json` outputs, `.zip` fallback for browsers without
  the File System Access API. Supersedes the two standalone components (Segmentador de Placas,
  Clicador de Placas) it was built from.

## Planned — 1.1
- Decode photographs at native resolution (remove the 3600 px working-canvas cap).
- Per-pixel exact-homography rendering (remove the 26 × 26 mesh seams).
- Numeric `Depth`; drop or document the four always-empty CSV columns.
- Automatic corner detection (later).
