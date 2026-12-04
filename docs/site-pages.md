# Site pages — Bioē project website

Text published on the project's Google Sites (https://sites.google.com/unicamp.br/bioe), under
Devices & Tools › PlatePrep and its User manual subpage. First written 2026-09-13 at v1.1.2;
updated 2026-12-03 for v1.2.0 (text, the six screenshots of the manual, the carousel and the flow
diagram) and 2026-12-04 for v1.2.1 (citation, optics paragraph, two tips, screenshots). The screenshots are inserted by URL from `docs/assets/` (Google Sites keeps its own copy,
so a new screenshot has to be re-inserted); the flow diagram is `docs/assets/flow-diagram.svg`
pasted as embedded code.

---

## Devices & Tools › PlatePrep

PlatePrep turns field photographs of settlement plates into rectified, fixed-scale imagery for
annotation. It is a single HTML file that runs in the browser — no installation, no server, and the
photographs never leave the computer. It was built for the Bioē coating experiment and is general
enough for any campaign of flat, approximately square plates.

### What it does

In five guided steps PlatePrep collects the campaign metadata — much of it read from the
photographs' EXIF and GPS, with an optional weather lookup — groups the photographs by plate, and
rectifies each plate through a four-corner homography at a fixed physical scale. For photographs
taken under water, it first corrects the refraction at the camera's flat port, from the field of
view the camera records in each file. The output folder receives the named crops, a metadata table
ready to import into CoralNet, the triage map, a crop manifest recording the four source corners
and the correction of every crop, the physical scale embedded in each JPEG, an ImageJ calibration
macro and, optionally, iFDO metadata for the image set. Because the manifest records the corners,
any crop can be re-derived and between-operator variability measured without re-inspecting the
images.

(Flow diagram; carousel: step1-setup, step2-triage, step4-crop, step4-edges, step5-finish.)

### How to cite

Galembeck, E. & Schlosser, C. F. (2026). PlatePrep: browser-based preparation of settlement-plate
imagery for annotation platforms (v1.2.1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.24805955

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
- User manual → site page (Devices & Tools › PlatePrep › User manual)

---

## Devices & Tools › PlatePrep › User manual

PlatePrep prepares settlement-plate campaign photographs for annotation in CoralNet and other
platforms, in a single five-step browser workflow: campaign metadata, per-plate triage, selection,
cropping corrected for perspective and, under water, for refraction, at fixed scale, and the
writing of named images, tables and metadata into an output folder. The interface is bilingual —
the PT/EN toggle sits in the header. Photos never leave your computer; the only external call is
the optional weather lookup. This page follows the manual shipped with version 1.2.1.

### Before you start

A Chromium-based desktop browser (Chrome or Edge). Direct folder access uses the File System Access
API; in browsers without it, the results are downloaded as a .zip at the end. The photographs must
be available on the computer — in Google Drive, mark the folder as Available offline. The weather
lookup needs internet at the moment you click it, but every field can also be filled in by hand.

Open PlatePrep in Chrome, click Choose folders and start, and pick the input folder (the campaign
photographs, JPG or PNG) and an output folder. The program reads the EXIF of every photo and moves
to step 1.

### Step 1 — Set up

The campaign metadata, typed once, composes each crop's file name and the metadata table. Campaign
date, camera and coordinates arrive pre-filled from the photographs' EXIF and GPS; without GPS,
type the coordinates or pick a saved site. The deployment date (day 0) is what turns into exposure
days. Under Plates you set the number of plates, the triage numbering direction, the plate size —
which fixes the crop scale — and the plate → treatment map, built in for the Bioē coating
experiment and editable for any other. One click fetches the day's weather from Open-Meteo (air
temperature and conditions from its historical service, based on the ERA5 reanalysis; water
temperature from its marine service); the three fields are editable and go into each image's notes.

Under Optics you state where the photographs were taken — a required choice, with no default,
asked again in every campaign. In air there is no correction. Under water (sea water, fresh water or another refractive index),
PlatePrep corrects the refraction at the camera's flat port before rectifying the plate: the
camera's rectilinear mode is calibrated for air and leaves the plate edges bowed. Nothing is
fitted — the focal length comes from the field of view that GoPro cameras record in each file, or
from a value you type. The correction is for a rectilinear lens: a photograph that was not taken in
Linear mode is not corrected and cannot be saved under water, and one whose file records no field of
view is not cropped until a value is typed. For lenses that are not rectilinear, radial coefficients
k1 and k2 can be entered instead.

### Step 2 — Triage (optional)

The photographs appear in sequence with their EXIF time. Click the first photo of each plate to
mark the start of a group; the program groups the rest and numbers the plates. The counter turns
green when the number of groups matches the number of plates, and Suggest uniform split gives a
starting point. Triage feeds the crop step — each photo arrives with its plate pre-filled — and
produces triage_mapping.csv. The step can also be skipped, and the plates picked by hand while
cropping.

### Step 3 — Selection

A gallery of every photograph, each thumbnail tagged with the plate assigned in triage. Check the
ones to crop; photographs already cropped, found in the output folder, start unchecked.

### Step 4 — Crop

For each photograph, click the plate's four corners. The preview shows the rectified crop; a loupe
helps with precision, and the points can be dragged or nudged with the arrow keys. The plate comes
pre-filled from triage — verify it — while treatment, file name and sequence are automatic, and the
notes already carry the weather. Enter saves and advances. The crop has a fixed scale: the whole
image corresponds to the plate side, which is what makes the crops measurable. The photograph is
read at native resolution and every output pixel is computed through the refraction correction,
when it is on, and the exact homography; the outline drawn between the corners then follows the
bowed plate edges.

When a corner is hidden but the two plate edges that meet at it are visible, press E and click two
points on each edge: the corner is placed where the two edges cross. The Capture field adds an
optional suffix to the file name for laboratory photographs (_LF for a single photograph, _LM for a
mosaic).

Keyboard: Enter saves and advances; Backspace undoes a point and Esc clears them; S skips the
photograph; E places a corner from two edges; Ctrl and the wheel zoom, the wheel alone scrolls
(Shift for horizontal); Alt and drag pans; C centres and R rotates 90°; the arrow keys nudge a
point (Shift moves it by 5 px).

### Step 5 — Finish

The summary shows what the session produced, and Write final files writes everything into the
output folder — or downloads a .zip in fallback mode. Opening the iFDO box, PlatePrep also writes
an iFDO file (format v2.1.0), a standard description of the image set: it fills in what it knows —
campaign, position, camera, the identity of each file — and asks for the rest, such as people,
licence and abstract.

### What PlatePrep writes

Plate##_T?_EXP_YYYY_MM_DD_##.JPG — square crops at fixed scale, corrected for perspective and, when
it is on, for refraction, with self-describing, machine-parseable names. The physical scale in
pixels per centimetre is written into the JPEG's JFIF header, so Photoshop, GIMP, QGIS or Python
open the crop already calibrated; nothing is drawn on the image itself. Each file also carries in
its EXIF a unique identifier and the date and camera of the source photograph.

metadata_coralnet.csv — one record per image, with the columns CoralNet imports: name, date,
experiment, site, treatment, exposure days, plate, height, latitude, longitude, depth, camera,
photographer and comments, which carry the day's weather.

triage_mapping.csv — original photograph to plate, treatment and sequence: a permanent record of
the campaign photo log.

crop_manifest.csv and .json — for every crop, the four source-image corner coordinates, the
working-canvas and source-file dimensions, the output size, the plate size and the scale, the
correction model and its parameters, how each corner was obtained, and the crop's identifier and
SHA-256. Any crop can be re-derived from it, and between-operator variability measured from the
manifests alone.

<image-set-name>_iFDO.yaml — optional iFDO v2.1.0 metadata for the image set.

PlatePrep_ImageJ_scale.ijm — an ImageJ/Fiji macro that sets the global spatial calibration of the
campaign's crops. ImageJ's JPEG reader ignores the JFIF density, so this macro is run once per
session.

### Tips and troubleshooting

A photograph will not load — check that the file is available offline, if it lives in Google Drive.

The camera has no GPS — type latitude and longitude in step 1; the weather lookup and the metadata
table use those values.

The weather comes back empty — Open-Meteo's historical data (ERA5 reanalysis) can lag a few days
behind; for a recent campaign, fill the three fields in by hand.

The photograph is on its side — press R to rotate 90° before marking the corners.

The crop already exists — the program asks whether to replace it, create a new one or discard it
(shortcuts 1, 2 and 3).

Measuring in ImageJ or Fiji — ImageJ ignores the JFIF density, so run PlatePrep_ImageJ_scale.ijm
from the output folder, or set the scale by hand with the image side in pixels and the plate side
in centimetres. Photoshop, GIMP, QGIS and Python read the scale straight from the JPEG.

Re-deriving crops — on the welcome screen, Re-derive crops from a manifest reproduces earlier crops
from the source photographs and the manifest, with the corners rescaled to the current resolution,
and writes a log and a rendering audit. It repeats the correction recorded in each manifest or, for
manifests written before v1.2, applies one chosen in the dialog, so older crops reach the corrected
geometry without clicking a corner again.

This file records no field of view — cameras other than GoPro, or edited copies; in step 1, type the
diagonal field of view or the 35 mm-equivalent focal length. The typed value applies to every
photograph of the campaign, so keep photographs from different cameras in separate campaigns.

Photograph not in Linear mode — the flat-port correction does not apply to wide modes. Photograph
plates in Linear mode; for photographs already taken, crop in air or enter radial coefficients from
your own calibration.

Checking the correction — plate edges are straight, so in a corrected crop they run along the image
border; edges that still bow point to a wrong medium or field of view.

### The PDF manuals

The same instructions, illustrated with screenshots of every step, are distributed with the program
in English and in Portuguese. PlatePrep is released under a CC BY 4.0 licence.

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
