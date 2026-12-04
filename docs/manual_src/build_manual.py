#!/usr/bin/env python3
"""Builds docs/Manual_PlatePrep_EN.pdf and docs/Manual_PlatePrep_PT.pdf.

    python3 build_manual.py            # writes manual_en.html, manual_pt.html and the two PDFs

The text of both manuals is in this file. The screenshots are read from img/ (step*_en.jpg,
step*_pt.jpg), produced by shots.js from PlatePrep.html and eight photographs of the companion
dataset (campaign UB1, 2026-07-07); img/ is not versioned. PDF rendering uses Playwright (Chromium).
"""
import asyncio, base64, html, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VERSION = 'v1.2.1 · 2026-12-04'

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm; }
* { box-sizing: border-box; }
body { font-family: 'DejaVu Sans', Verdana, Arial, sans-serif; font-size: 9.6pt; line-height: 1.42; color: #1B2A2C; margin: 0; }
.band { background: #0A2F3A; color: #fff; padding: 16px 22px 14px; border-radius: 4px; }
.band h1 { font-size: 23pt; margin: 0; letter-spacing: -0.01em; }
.band h1 span { color: #84BFCC; }
.band .sub { font-size: 11pt; color: #DCEEF2; margin-top: 2px; }
.meta { font-size: 8pt; color: #5A6E70; margin: 6px 2px 0; }
h2 { font-size: 14pt; color: #176578; margin: 16px 0 4px; break-after: avoid; }
h3 { font-size: 10.8pt; color: #12505F; margin: 11px 0 3px; break-after: avoid; }
p { margin: 0 0 6px; }
ul { margin: 2px 0 6px; padding-left: 18px; }
li { margin-bottom: 3px; }
li::marker { color: #1E7D91; }
code { font-family: 'DejaVu Sans Mono', Menlo, monospace; font-size: 8.6pt; background: #EFF7F9; padding: 0 2px; border-radius: 2px; }
figure { margin: 6px 0 10px; break-inside: avoid; text-align: center; }
figure img { width: 86%; margin: 0 auto; border: 1px solid #D8D0BE; border-radius: 3px; display: block; }
figure.narrow img { width: 68%; }
figcaption { font-size: 8pt; color: #5A6E70; margin-top: 3px; text-align: center; }
table { border-collapse: collapse; width: 100%; margin: 4px 0 10px; font-size: 8.8pt; break-inside: avoid; }
th { text-align: left; color: #176578; border-bottom: 1.5px solid #1E7D91; padding: 3px 6px; }
td { border-bottom: 1px solid #D8D0BE; padding: 4px 6px; vertical-align: top; }
td:first-child { white-space: nowrap; }
table.files td:first-child { white-space: normal; width: 34%; }
.formula { font-family: 'DejaVu Serif', Georgia, serif; font-style: italic; text-align: center; margin: 4px 0 6px; }
.foot { font-size: 8pt; color: #5A6E70; border-top: 1px solid #D8D0BE; margin-top: 14px; padding-top: 6px; }
"""

T = {}

T['en'] = dict(
    lang='en', out='Manual_PlatePrep_EN.pdf', title='PlatePrep — User manual',
    sub='User manual — from field photos to rectified plate images',
    meta='Bioē Project — Institute of Biology, University of Campinas (Unicamp), Dept. of Biochemistry and Molecular Biology. Program version: ' + VERSION + '.',
    header='PlatePrep — user manual', page='Page',
    body=[
        ('h2', 'What it is'),
        ('p', '<b>PlatePrep</b> prepares <b>settlement-plate</b> campaign photos for annotation in CoralNet and other platforms, in a single 5-step browser workflow: campaign metadata, per-plate triage, selection, cropping with perspective and refraction correction at fixed scale, and generation of named images, tables and metadata in the output folder. Interface in Portuguese and English (PT/EN toggle in the header). Photos never leave your computer; the only external call is the optional weather lookup (Open-Meteo).'),
        ('h2', 'Requirements'),
        ('ul', ['<b>Google Chrome</b> or Microsoft Edge (desktop). Direct folder access uses the <i>File System Access</i> API; in browsers without it, results are downloaded as a .zip at the end.',
                'Photos must be <b>available on the computer</b> (in Google Drive, mark the folder as <i>Available offline</i>).',
                'The weather lookup needs internet at click time; all fields can be filled in manually.']),
        ('h2', 'Getting started'),
        ('p', 'Open PlatePrep in Chrome (the hosted address, or the <code>PlatePrep.html</code> file). On the start screen, click <b>"Choose folders and start"</b> and select the <b>input folder</b> (the campaign photos, JPG/PNG) and the <b>output folder</b>. The program reads the metadata of all photos and moves to step 1.'),
        ('fig', 'step0-start', 'Start screen, with the PT/EN language toggle in the header and, at the bottom of the card, the link to the re-derive mode.', 'narrow'),
        ('h2', 'Step 1 — Set up'),
        ('p', 'The campaign metadata, typed once, composes each crop\'s file name and the metadata table. <b>Campaign date</b>, <b>camera</b> and <b>latitude/longitude</b> arrive pre-filled from the photos\' EXIF/GPS ("from EXIF" / "from photo GPS" tags); if the camera has no GPS, type the coordinates or pick a <b>saved site</b> (the program stores named sites in the browser). The <b>deployment date (day 0)</b> is used to compute exposure days. Under <b>Plates</b> you set the number of plates, triage numbering direction, plate size (which fixes the crop scale) and the <b>plate → treatment map</b> — the Bioē experiment map is built in and editable for other experiments. Under <b>Position &amp; weather</b>, one click fetches the day\'s weather from <b>Open-Meteo</b> (air temperature and conditions from its historical service, based on the ERA5 reanalysis; water temperature from its marine service). The three weather fields are editable and go into each image\'s notes.'),
        ('fig', 'step1-setup', 'Step 1: campaign, plates, optics, position and weather. Fields read from the files are tagged.'),
        ('h3', 'Optics: where the photographs were taken'),
        ('p', 'The <b>medium</b> is required: PlatePrep does not assume one, and step 1 cannot be left without it. It is asked again in every campaign; the choice of the previous one is offered beside the field ("use again").'),
        ('ul', ['<b>In air</b> — no refraction correction. Also the choice for a camera behind a well-centred dome port.',
                '<b>Under water</b> — sea water (n = 1.34), fresh water (n = 1.333) or another index that you type. A camera behind a flat port under water magnifies the image progressively from the centre outwards (pincushion distortion). The camera\'s rectilinear mode (GoPro "Linear") is calibrated for air and does not remove it; left uncorrected, the plate edges stay bowed in the crop and part of the crop falls outside the plate. PlatePrep undoes the refraction before rectifying the plate.']),
        ('p', 'Nothing is fitted and no calibration target is needed. For a rectilinear camera close behind a thin flat port, a point at radius <i>r<sub>d</sub></i> from the image centre belongs at'),
        ('formula', 'r<sub>u</sub> = n f tan( asin( sin( atan( r<sub>d</sub> / f ) ) / n ) )'),
        ('p', 'where <i>n</i> is the refractive index of the water and <i>f</i> the focal length in pixels. <i>f</i> follows from the diagonal <b>field of view</b> of the camera in air. GoPro cameras record it in every file, and PlatePrep reads it ("from file: 108.58°"). For other cameras choose <b>"Type the diagonal field of view (°)"</b> or <b>"Type the 35 mm-equivalent focal length"</b>. For a <b>lens</b> that is not rectilinear, choose <b>"Other: radial polynomial k1, k2"</b> and enter the coefficients of your own calibration (<i>r<sub>u</sub> = r<sub>d</sub> (1 + k1 q² + k2 q⁴)</i>, with <i>q</i> = <i>r<sub>d</sub></i> / half-diagonal of the image).'),
        ('p', 'The flat-port correction is for a rectilinear lens. GoPro cameras also record the lens mode of each photograph, and PlatePrep checks it: a photograph that was not taken in <b>Linear</b> mode is not corrected and cannot be saved under water — crop it "in air", or with a radial polynomial of your own. A photograph whose file records no field of view is not cropped until a value is typed; step 1 lists what the files of the campaign record.'),
        ('p', 'The model and its parameters are written to the manifest for every crop.'),
        ('h2', 'Step 2 — Triage (optional)'),
        ('p', 'Photos appear in sequence with their EXIF time. Click the <b>first photo of each plate</b> to mark a group start (click again to unmark); the program groups the rest and numbers the plates (descending by default). The counter turns <b>green</b> when the number of groups matches the number of plates. <b>"Suggest uniform split"</b> gives a starting point. Triage feeds the crop step — each photo\'s plate arrives pre-filled — and produces <code>triage_mapping.csv</code>. You can also <b>skip</b> this step (button in the header) and pick plates manually while cropping.'),
        ('fig', 'step2-triage', 'Step 2: one group per plate; each group shows plate, treatment and photo count.'),
        ('h2', 'Step 3 — Selection'),
        ('p', 'A gallery of all photos; the blue tag shows the plate assigned in triage. Check the photos to be cropped — photos already cropped (present in the output folder) start unchecked.'),
        ('fig', 'step3-selection', 'Step 3: photo selection, with each thumbnail\'s triage plate.'),
        ('h2', 'Step 4 — Crop'),
        ('p', 'For each photo, click the plate\'s <b>4 corners</b>. The preview shows the rectified crop; the <b>loupe</b> helps with precision, and points can be dragged or nudged with the arrow keys. In the top bar, the <b>plate comes pre-filled from triage</b> (verify!); treatment, file name and sequence are automatic, and the notes already carry the weather. <b>Enter</b> saves and advances.'),
        ('p', 'The crop has <b>fixed scale</b>: the whole image corresponds to the plate side (10, 20 or another value in cm), which enables measurements. The photo is read at native resolution and every crop pixel is computed through the refraction correction (when on) and the exact perspective transform. With the correction on, the outline drawn between the corners follows the bowed plate edges, and the side panel states what is being applied, e.g. "optics: refraction corrected · n = 1.34 · field of view 108.58° (from this file)".'),
        ('fig', 'step4-crop', 'Step 4: 4 corners set, preview on the right, automatic name and notes in the top bar. The outline follows the plate edges, which are bowed by refraction.'),
        ('h3', 'Corner from edges'),
        ('p', 'When a corner is hidden — by growth, a cable tie, a hand — but the two plate edges that meet at it are visible, press <b>E</b> (or the <b>"Corner from edges (E)"</b> button) and click <b>two points on each edge</b>, well apart. The corner is placed at the intersection of the two edges, computed in the corrected geometry, where the edges are straight. The other corners are clicked as usual. The manifest records which corners were obtained this way, and their edge points.'),
        ('fig', 'step4-edges', 'Corner 1 obtained from two points on the top edge and two on the left edge (orange squares).'),
        ('h3', 'Capture type'),
        ('p', 'The <b>Capture</b> field adds an optional suffix after the sequence number: none for photographs taken in the water (every older name stays valid), <code>_LF</code> for a single photograph in the laboratory, <code>_LM</code> for a laboratory mosaic. It is written to the "Framing gear used" column of the metadata table.'),
        ('table', ['Action', 'How'], [
            ['<b>Save &amp; next</b>', 'Enter'], ['<b>Undo point / clear</b>', 'Backspace / Esc'], ['<b>Skip photo</b>', 's'],
            ['<b>Corner from edges</b>', 'E (again to cancel)'], ['<b>Zoom / scroll</b>', 'Ctrl+wheel / wheel (Shift = horizontal)'],
            ['<b>Pan the image</b>', 'Alt + drag, or scrollbars'], ['<b>Center / rotate 90°</b>', 'C / R'], ['<b>Fine-tune a point</b>', 'arrows (Shift = 5 px)']], ''),
        ('h2', 'Step 5 — Finish'),
        ('p', 'The summary shows what was produced; <b>"Write final files"</b> writes everything to the output folder (or downloads a .zip in fallback mode).'),
        ('fig', 'step5-finish', 'Step 5: summary and final file writing.', 'narrow'),
        ('h3', 'iFDO — FAIR metadata for the image set'),
        ('p', 'Opening the <b>iFDO</b> box, PlatePrep can also write an iFDO file (image FAIR Digital Object, format v2.1.0), a standard description of an image set readable by people and machines. PlatePrep fills in what it knows — campaign, position, depth, camera, how the images were acquired, the identity of every file (UUID and SHA-256) and the geometry of the source photograph — and asks for the rest: context and project, people and their ORCID, licence, the abstract (a draft is generated) and, when they exist, the persistent link of the set and the address of the image files. Required fields still empty are listed on screen and at the top of the file. Personal and licence fields are remembered in the browser.'),
        ('fig', 'step5-ifdo', 'The iFDO form on the Finish screen.', 'narrow'),
        ('h2', 'What is generated'),
        ('table', ['File', 'Contents'], [
            ['<code>Plate##_T?_EXP_YYYY_MM_DD_##.JPG</code>', 'Square crops, corrected for perspective (and refraction, when on), fixed scale. The physical scale (px/cm) is written into the JPG\'s JFIF header — nothing is drawn on the image. Each file carries in its EXIF a unique identifier, the date and camera of the source photograph and the program version.'],
            ['<code>metadata_coralnet.csv</code>', 'One record per image, with the columns CoralNet recognizes (Name, Date, Experiment, Site, Treatment, Exposure_Days, Plate, Height (cm), Latitude, Longitude, Depth, Camera, Photographer, …, Comments).'],
            ['<code>triage_mapping.csv</code>', 'Original photo → plate/treatment/sequence (triage record).'],
            ['<code>crop_manifest.csv / .json</code>', 'For every crop: the 4 corners in the source photograph, source-file and working-canvas dimensions, plate size and px/cm; the correction model and its parameters (medium, n, field of view and its origin, lens mode, focal length, centre, k1, k2); how each corner was obtained; camera and time of the source photograph; the crop\'s UUID and SHA-256. Enough to re-derive any crop and to measure between-operator variability.'],
            ['<code>&lt;set name&gt;_iFDO.yaml</code>', 'iFDO v2.1.0 metadata for the image set (optional).'],
            ['<code>PlatePrep_ImageJ_scale.ijm</code>', 'ImageJ/Fiji macro that sets the global scale of the crops (Set Scale: px = plate cm). Run once per session (Plugins &gt; Macros &gt; Run…).']], 'files'),
        ('h2', 'Re-deriving crops from a manifest'),
        ('p', 'On the start screen, <b>"Re-derive crops from a manifest…"</b> reproduces earlier crops from the source photographs and their manifests, without clicking any corner again. Choose the source-photo folder, add one or more manifests, choose the output folder and press <b>Start</b>. The corners are rescaled if the photograph is now read at a different resolution. Under <b>Refraction</b>, "as recorded in each manifest" repeats the correction each crop was made with; for manifests written before v1.2, which carry none, "apply now — sea water" or "fresh water" applies the correction, with the field of view read from each source file (or the value typed in the dialog when the file has none). This is how a dataset cropped with an earlier version is brought to the corrected geometry. The output folder receives the crops, a new manifest, <code>rederive_log.csv</code> and <code>render_audit.csv</code>.'),
        ('fig', 'rederive', 'The re-derive dialog.', 'narrow'),
        ('h2', 'Tips'),
        ('ul', ['<b>"Photo won\'t load":</b> check that the file is available offline (Google Drive).',
                '<b>No GPS on the camera:</b> type latitude/longitude in step 1 or pick a saved site — weather and the tables use those values.',
                '<b>Recent date:</b> Open-Meteo historical data (ERA5 reanalysis) can lag a few days; if the lookup comes back empty, fill the weather in manually.',
                '<b>Wrong orientation:</b> use Rotate 90° (R) before marking corners.',
                '<b>Crop already exists:</b> the program asks whether to replace, create new or discard (shortcuts 1/2/3).',
                '<b>"This file records no field of view":</b> cameras other than GoPro, or edited copies. In step 1 choose to type the diagonal field of view of the mode you photographed in, or the 35 mm-equivalent focal length. The typed value applies to every photograph of the campaign, so keep photographs from different cameras in separate campaigns.',
                '<b>"Photograph not in Linear mode":</b> the flat-port correction does not apply to wide or fisheye modes. Photograph plates in Linear mode; for photographs already taken, crop "in air" (no correction) or enter radial coefficients from your own calibration.',
                '<b>Checking the correction:</b> the plate edges are straight, so in a corrected crop they should run along the image border. Edges that still bow point to a wrong medium or field of view, or to a camera mode that is not rectilinear.',
                '<b>Plates fouled to the margins:</b> PlatePrep needs the four corners, or the two edges that meet at each hidden corner. Where neither is visible, the plate cannot be rectified reliably.',
                '<b>Measuring in ImageJ/Fiji:</b> ImageJ\'s JPEG reader ignores JFIF density; run the <code>PlatePrep_ImageJ_scale.ijm</code> macro from the output folder (or Analyze &gt; Set Scale: distance = image side in px, known = plate side in cm, Global). Photoshop, GIMP, QGIS and Python/PIL read the scale straight from the JPG.']),
        ('foot', 'Bioē Project — Institute of Biology, University of Campinas (Unicamp), Department of Biochemistry and Molecular Biology. Funding: FAPESP — Technological Innovation Programs / PROASA – Program for the South Atlantic Ocean and Antarctic Sciences, grant #2025/0787809. License: CC BY 4.0. Source code and updates: https://github.com/The-Bioe-Project/plateprep'),
    ])

T['pt'] = dict(
    lang='pt', out='Manual_PlatePrep_PT.pdf', title='PlatePrep — Manual do usuário',
    sub='Manual do usuário — das fotos de campo à imagem retificada da placa',
    meta='Projeto Bioē — Instituto de Biologia da Unicamp, Depto. de Bioquímica e Biologia Molecular. Versão do programa: ' + VERSION + '.',
    header='PlatePrep — manual do usuário', page='Página',
    body=[
        ('h2', 'O que é'),
        ('p', 'O <b>PlatePrep</b> prepara as fotos de uma campanha de <b>placas de assentamento</b> para anotação no CoralNet e em outras plataformas, num único fluxo de 5 etapas no navegador: metadados da campanha, triagem por placa, seleção, recorte com correção de perspectiva e de refração em escala fixa, e geração de imagens nomeadas, tabelas e metadados na pasta de saída. Interface em português e inglês (botões PT/EN no cabeçalho). As fotos não saem do seu computador; a única chamada externa é a busca opcional de clima (Open-Meteo).'),
        ('h2', 'Requisitos'),
        ('ul', ['<b>Google Chrome</b> ou Microsoft Edge (desktop). O acesso direto às pastas usa a API <i>File System Access</i>; em navegadores sem ela, os resultados são baixados num .zip ao final.',
                'As fotos precisam estar <b>disponíveis no computador</b> (no Google Drive, marque a pasta como <i>Disponível off-line</i>).',
                'A busca de clima precisa de internet na hora do clique; todos os campos podem ser preenchidos à mão.']),
        ('h2', 'Começando'),
        ('p', 'Abra o PlatePrep no Chrome (o endereço hospedado, ou o arquivo <code>PlatePrep.html</code>). Na tela inicial, clique em <b>"Escolher pastas e começar"</b> e selecione a <b>pasta de entrada</b> (as fotos da campanha, JPG/PNG) e a <b>pasta de saída</b>. O programa lê os metadados de todas as fotos e segue para a etapa 1.'),
        ('fig', 'step0-start', 'Tela inicial, com os botões de idioma PT/EN no cabeçalho e, na base do cartão, o link para o modo de re-derivação.', 'narrow'),
        ('h2', 'Etapa 1 — Configurar'),
        ('p', 'Os metadados da campanha, digitados uma vez, compõem o nome de cada recorte e a tabela de metadados. <b>Data da campanha</b>, <b>câmera</b> e <b>latitude/longitude</b> chegam preenchidos a partir do EXIF/GPS das fotos (etiquetas "do EXIF" / "do GPS da foto"); se a câmera não tem GPS, digite as coordenadas ou escolha um <b>sítio salvo</b> (o programa guarda sítios nomeados no navegador). A <b>data de instalação (dia 0)</b> serve para calcular os dias de exposição. Em <b>Placas</b> ficam o número de placas, o sentido da numeração na triagem, o tamanho da placa (que fixa a escala do recorte) e o <b>mapa placa → tratamento</b> — o mapa do experimento do Bioē vem embutido e é editável para outros experimentos. Em <b>Posição e clima</b>, um clique busca o clima do dia no <b>Open-Meteo</b> (temperatura do ar e condições do serviço histórico, baseado na reanálise ERA5; temperatura da água do serviço marinho). Os três campos de clima são editáveis e vão para as notas de cada imagem.'),
        ('fig', 'step1-setup', 'Etapa 1: campanha, placas, óptica, posição e clima. Os campos lidos dos arquivos vêm etiquetados.'),
        ('h3', 'Óptica: onde as fotos foram feitas'),
        ('p', 'O <b>meio</b> é obrigatório: o PlatePrep não presume nenhum, e não se sai da etapa 1 sem informá-lo. Ele é perguntado de novo a cada campanha; o da campanha anterior aparece ao lado do campo como oferta ("usar de novo").'),
        ('ul', ['<b>No ar</b> — sem correção de refração. É também a escolha para câmera atrás de um domo bem centrado.',
                '<b>Debaixo d\'água</b> — mar (n = 1,34), água doce (n = 1,333) ou outro índice, digitado. Uma câmera atrás de uma janela plana debaixo d\'água amplia a imagem progressivamente do centro para as bordas (distorção em almofada). O modo retilíneo da câmera (o "Linear" da GoPro) é calibrado para o ar e não remove esse efeito; sem correção, as arestas da placa ficam arqueadas no recorte e parte do recorte cai fora da placa. O PlatePrep desfaz a refração antes de retificar a placa.']),
        ('p', 'Nada é ajustado e não é preciso alvo de calibração. Para uma câmera retilínea logo atrás de uma janela plana fina, um ponto à distância <i>r<sub>d</sub></i> do centro da imagem pertence a'),
        ('formula', 'r<sub>u</sub> = n f tan( asin( sen( atan( r<sub>d</sub> / f ) ) / n ) )'),
        ('p', 'em que <i>n</i> é o índice de refração da água e <i>f</i> a distância focal em pixels. <i>f</i> sai do <b>campo de visão</b> diagonal da câmera no ar. As câmeras GoPro gravam esse valor em cada arquivo, e o PlatePrep o lê ("do arquivo: 108.58°"). Para outras câmeras, escolha <b>"Digitar o campo diagonal (°)"</b> ou <b>"Digitar a focal equivalente 35 mm"</b>. Para uma <b>lente</b> que não é retilínea, escolha <b>"Outra: polinômio radial k1, k2"</b> e informe os coeficientes da sua própria calibração (<i>r<sub>u</sub> = r<sub>d</sub> (1 + k1 q² + k2 q⁴)</i>, com <i>q</i> = <i>r<sub>d</sub></i> / meia diagonal da imagem).'),
        ('p', 'A correção de janela plana vale para lente retilínea. As câmeras GoPro também gravam o modo da lente de cada foto, e o PlatePrep confere: foto que não foi feita em modo <b>Linear</b> não é corrigida e não pode ser salva debaixo d\'água — recorte "no ar", ou com um polinômio radial seu. Foto cujo arquivo não traz o campo de visão não é recortada enquanto um valor não for digitado; a etapa 1 lista o que os arquivos da campanha trazem.'),
        ('p', 'O modelo e seus parâmetros são gravados no manifesto, recorte por recorte.'),
        ('h2', 'Etapa 2 — Triagem (opcional)'),
        ('p', 'As fotos aparecem em sequência, com a hora do EXIF. Clique na <b>primeira foto de cada placa</b> para marcar o início de um grupo (clique de novo para desmarcar); o programa agrupa as demais e numera as placas (em ordem decrescente, por padrão). O contador fica <b>verde</b> quando o número de grupos bate com o número de placas. <b>"Sugerir divisão uniforme"</b> dá um ponto de partida. A triagem alimenta o recorte — a placa de cada foto já chega preenchida — e gera o <code>triage_mapping.csv</code>. Também é possível <b>pular</b> esta etapa (botão no cabeçalho) e escolher a placa à mão durante o recorte.'),
        ('fig', 'step2-triage', 'Etapa 2: um grupo por placa; cada grupo mostra placa, tratamento e número de fotos.'),
        ('h2', 'Etapa 3 — Seleção'),
        ('p', 'Uma galeria com todas as fotos; a etiqueta azul mostra a placa atribuída na triagem. Marque as fotos que serão recortadas — as já recortadas (presentes na pasta de saída) vêm desmarcadas.'),
        ('fig', 'step3-selection', 'Etapa 3: seleção das fotos, com a placa da triagem em cada miniatura.'),
        ('h2', 'Etapa 4 — Recorte'),
        ('p', 'Em cada foto, clique nos <b>4 cantos</b> da placa. A prévia mostra o recorte retificado; a <b>lupa</b> ajuda na precisão, e os pontos podem ser arrastados ou ajustados com as setas. Na barra superior, a <b>placa vem preenchida pela triagem</b> (confira!); tratamento, nome do arquivo e sequência são automáticos, e as notas já trazem o clima. <b>Enter</b> salva e avança.'),
        ('p', 'O recorte tem <b>escala fixa</b>: a imagem inteira corresponde ao lado da placa (10, 20 ou outro valor em cm), o que permite medir. A foto é lida em resolução nativa e cada pixel do recorte é calculado pela correção de refração (quando ligada) e pela transformação de perspectiva exata. Com a correção ligada, o contorno desenhado entre os cantos acompanha as arestas arqueadas da placa, e o painel lateral informa o que está sendo aplicado, por exemplo "óptica: refração corrigida · n = 1.34 · campo 108.58° (deste arquivo)".'),
        ('fig', 'step4-crop', 'Etapa 4: 4 cantos marcados, prévia à direita, nome e notas automáticos na barra superior. O contorno acompanha as arestas da placa, arqueadas pela refração.'),
        ('h3', 'Canto por arestas'),
        ('p', 'Quando um canto está escondido — por incrustação, uma abraçadeira, a mão — mas as duas arestas da placa que chegam a ele estão visíveis, aperte <b>E</b> (ou o botão <b>"Canto por arestas (E)"</b>) e clique em <b>dois pontos sobre cada aresta</b>, bem afastados. O canto é colocado na interseção das duas arestas, calculada na geometria corrigida, em que as arestas são retas. Os outros cantos são clicados normalmente. O manifesto registra quais cantos foram obtidos assim, com os pontos das arestas.'),
        ('fig', 'step4-edges', 'Canto 1 obtido de dois pontos na aresta de cima e dois na aresta da esquerda (quadrados laranja).'),
        ('h3', 'Tipo de captura'),
        ('p', 'O campo <b>Captura</b> acrescenta um sufixo opcional depois do número de sequência: nenhum para fotos feitas na água (todos os nomes antigos continuam válidos), <code>_LF</code> para foto simples no laboratório, <code>_LM</code> para mosaico de laboratório. O valor vai para a coluna "Framing gear used" da tabela de metadados.'),
        ('table', ['Ação', 'Como'], [
            ['<b>Salvar e avançar</b>', 'Enter'], ['<b>Desfazer ponto / limpar</b>', 'Backspace / Esc'], ['<b>Pular a foto</b>', 's'],
            ['<b>Canto por arestas</b>', 'E (de novo para cancelar)'], ['<b>Zoom / rolar</b>', 'Ctrl+roda / roda (Shift = horizontal)'],
            ['<b>Mover a imagem</b>', 'Alt + arrastar, ou barras de rolagem'], ['<b>Centralizar / girar 90°</b>', 'C / R'], ['<b>Ajuste fino de um ponto</b>', 'setas (Shift = 5 px)']], ''),
        ('h2', 'Etapa 5 — Finalizar'),
        ('p', 'O resumo mostra o que foi produzido; <b>"Gravar arquivos finais"</b> grava tudo na pasta de saída (ou baixa um .zip, no modo alternativo).'),
        ('fig', 'step5-finish', 'Etapa 5: resumo e gravação dos arquivos finais.', 'narrow'),
        ('h3', 'iFDO — metadados FAIR do conjunto de imagens'),
        ('p', 'Abrindo a caixa <b>iFDO</b>, o PlatePrep grava também um arquivo iFDO (image FAIR Digital Object, formato v2.1.0), uma descrição padronizada do conjunto de imagens, legível por pessoas e por máquinas. O PlatePrep preenche o que sabe — campanha, posição, profundidade, câmera, como as imagens foram obtidas, a identidade de cada arquivo (UUID e SHA-256) e a geometria da foto original — e pede o restante: contexto e projeto, pessoas e seus ORCID, licença, o resumo (um rascunho é gerado) e, quando existirem, o link permanente do conjunto e o endereço dos arquivos de imagem. Os campos obrigatórios ainda vazios são listados na tela e no topo do arquivo. Campos pessoais e de licença ficam lembrados no navegador.'),
        ('fig', 'step5-ifdo', 'O formulário do iFDO na tela Finalizar.', 'narrow'),
        ('h2', 'O que é gerado'),
        ('table', ['Arquivo', 'Conteúdo'], [
            ['<code>Placa##_T?_EXP_AAAA_MM_DD_##.JPG</code>', 'Recortes quadrados, corrigidos de perspectiva (e de refração, quando ligada), em escala fixa. A escala física (px/cm) vai no cabeçalho JFIF do JPG — nada é desenhado sobre a imagem. Cada arquivo leva no EXIF um identificador único, a data e a câmera da foto original e a versão do programa.'],
            ['<code>metadata_coralnet.csv</code>', 'Um registro por imagem, com as colunas que o CoralNet reconhece (Name, Date, Experiment, Site, Treatment, Exposure_Days, Plate, Height (cm), Latitude, Longitude, Depth, Camera, Photographer, …, Comments).'],
            ['<code>triage_mapping.csv</code>', 'Foto original → placa/tratamento/sequência (registro da triagem).'],
            ['<code>crop_manifest.csv / .json</code>', 'Para cada recorte: os 4 cantos na foto original, dimensões do arquivo e da tela de trabalho, tamanho da placa e px/cm; o modelo de correção e seus parâmetros (meio, n, campo de visão e sua origem, modo da lente, distância focal, centro, k1, k2); como cada canto foi obtido; câmera e horário da foto original; UUID e SHA-256 do recorte. O suficiente para re-derivar qualquer recorte e medir a variabilidade entre operadores.'],
            ['<code>&lt;nome do conjunto&gt;_iFDO.yaml</code>', 'Metadados iFDO v2.1.0 do conjunto de imagens (opcional).'],
            ['<code>PlatePrep_ImageJ_scale.ijm</code>', 'Macro do ImageJ/Fiji que define a escala global dos recortes (Set Scale: px = cm da placa). Rode uma vez por sessão (Plugins &gt; Macros &gt; Run…).']], 'files'),
        ('h2', 'Re-derivar recortes de um manifesto'),
        ('p', 'Na tela inicial, <b>"Re-derivar recortes a partir de um manifesto…"</b> reproduz recortes anteriores a partir das fotos originais e dos manifestos, sem clicar de novo em nenhum canto. Escolha a pasta das fotos originais, adicione um ou mais manifestos, escolha a pasta de saída e clique em <b>Iniciar</b>. Os cantos são reescalados se a foto agora for lida em outra resolução. Em <b>Refração</b>, "como está em cada manifesto" repete a correção com que cada recorte foi feito; para manifestos anteriores à v1.2, que não trazem nenhuma, "aplicar agora — mar" ou "água doce" aplica a correção, com o campo de visão lido de cada foto original (ou o valor digitado na janela, quando o arquivo não traz). É assim que um conjunto recortado com uma versão anterior passa para a geometria corrigida. A pasta de saída recebe os recortes, um manifesto novo, o <code>rederive_log.csv</code> e o <code>render_audit.csv</code>.'),
        ('fig', 'rederive', 'A janela de re-derivação.', 'narrow'),
        ('h2', 'Dicas'),
        ('ul', ['<b>"A foto não carrega":</b> confira se o arquivo está disponível off-line (Google Drive).',
                '<b>Câmera sem GPS:</b> digite latitude/longitude na etapa 1 ou escolha um sítio salvo — o clima e as tabelas usam esses valores.',
                '<b>Data recente:</b> os dados históricos do Open-Meteo (reanálise ERA5) podem atrasar alguns dias; se a busca voltar vazia, preencha o clima à mão.',
                '<b>Orientação errada:</b> use Girar 90° (R) antes de marcar os cantos.',
                '<b>O recorte já existe:</b> o programa pergunta se deve substituir, criar outro ou descartar (atalhos 1/2/3).',
                '<b>"Este arquivo não traz o campo de visão":</b> câmeras que não são GoPro, ou cópias editadas. Na etapa 1, escolha digitar o campo diagonal do modo em que fotografou, ou a focal equivalente 35 mm. O valor digitado vale para todas as fotos da campanha; fotos de câmeras diferentes devem ficar em campanhas separadas.',
                '<b>"Foto fora do modo Linear":</b> a correção de janela plana não se aplica a modos grande-angulares. Fotografe as placas em modo Linear; para fotos já feitas, recorte "no ar" (sem correção) ou informe coeficientes radiais da sua própria calibração.',
                '<b>Conferir a correção:</b> as arestas da placa são retas; num recorte corrigido elas devem correr junto à borda da imagem. Arestas ainda arqueadas indicam meio ou campo de visão errados, ou um modo de câmera que não é retilíneo.',
                '<b>Placas incrustadas até a margem:</b> o PlatePrep precisa dos quatro cantos, ou das duas arestas que chegam a cada canto escondido. Onde nem uns nem outras aparecem, a placa não pode ser retificada com confiança.',
                '<b>Medir no ImageJ/Fiji:</b> o leitor de JPEG do ImageJ ignora a densidade JFIF; rode a macro <code>PlatePrep_ImageJ_scale.ijm</code> da pasta de saída (ou Analyze &gt; Set Scale: distance = lado da imagem em px, known = lado da placa em cm, Global). Photoshop, GIMP, QGIS e Python/PIL leem a escala direto do JPG.']),
        ('foot', 'Projeto Bioē — Instituto de Biologia da Universidade Estadual de Campinas (Unicamp), Departamento de Bioquímica e Biologia Molecular. Financiamento: FAPESP — Technological Innovation Programs / PROASA – Program for the South Atlantic Ocean and Antarctic Sciences, processo #2025/0787809. Licença: CC BY 4.0. Código-fonte e atualizações: https://github.com/The-Bioe-Project/plateprep'),
    ])


def render(d, embed):
    out = ['<!doctype html><html lang="%s"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head><body>' % (d['lang'], html.escape(d['title']), CSS),
           '<div class="band"><h1>Plate<span>Prep</span></h1><div class="sub">%s</div></div><p class="meta">%s</p>' % (d['sub'], d['meta'])]
    for b in d['body']:
        k = b[0]
        if k in ('h2', 'h3', 'p'):
            out.append('<%s>%s</%s>' % (k, b[1], k))
        elif k == 'formula':
            out.append('<p class="formula">%s</p>' % b[1])
        elif k == 'ul':
            out.append('<ul>' + ''.join('<li>%s</li>' % x for x in b[1]) + '</ul>')
        elif k == 'fig':
            f = 'img/%s_%s.jpg' % (b[1], d['lang'])
            src = f
            if embed:
                src = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(HERE, f), 'rb').read()).decode()
            out.append('<figure class="%s"><img src="%s" alt=""><figcaption>%s</figcaption></figure>' % (b[3] if len(b) > 3 else '', src, b[2]))
        elif k == 'table':
            out.append('<table class="%s"><tr>%s</tr>%s</table>' % (b[3], ''.join('<th>%s</th>' % h for h in b[1]),
                       ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>' for r in b[2])))
        elif k == 'foot':
            out.append('<p class="foot">%s</p>' % b[1])
    out.append('</body></html>')
    return '\n'.join(out)


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        br = await p.chromium.launch()
        for lang in ('en', 'pt'):
            d = T[lang]
            open(os.path.join(HERE, 'manual_%s.html' % lang), 'w', encoding='utf-8').write(render(d, False))
            pg = await br.new_page()
            await pg.set_content(render(d, True), wait_until='load')
            foot = ('<div style="font-size:7pt;color:#5A6E70;width:100%%;padding:0 15mm;display:flex;justify-content:space-between">'
                    '<span>%s · %s</span><span>%s <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>') % (d['header'], VERSION.split(' ')[0], d['page'])
            dest = os.path.join(HERE, '..', d['out'])
            await pg.pdf(path=dest, format='A4', print_background=True, display_header_footer=True,
                         header_template='<span></span>', footer_template=foot,
                         margin={'top': '16mm', 'bottom': '18mm', 'left': '15mm', 'right': '15mm'})
            print('wrote', os.path.normpath(dest), os.path.getsize(dest))
        await br.close()

if __name__ == '__main__':
    asyncio.run(main())
