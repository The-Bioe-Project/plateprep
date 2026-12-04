<p align="center"><img src="docs/assets/banner.png" alt="PlatePrep — das fotos de campo à imagem retificada da placa de assentamento" width="100%"></p>

<p align="center"><a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.2.1-176578?style=flat-square&labelColor=0A2F3A" alt="Version"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-4E9346?style=flat-square&labelColor=0A2F3A" alt="License: CC BY 4.0"></a> <a href="https://www.projetobioe.com/plateprep.html"><img src="https://img.shields.io/badge/live%20app-projetobioe.com-1E7D91?style=flat-square&labelColor=0A2F3A" alt="Live app"></a> <a href="#"><img src="https://img.shields.io/badge/interface-EN%20%2F%20PT-84BFCC?style=flat-square&labelColor=0A2F3A" alt="Bilingual"></a> <a href="https://doi.org/10.5281/zenodo.21959574"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.21959574.svg" alt="DOI"></a> <a href="CITATION.cff"><img src="https://img.shields.io/badge/cite-CITATION.cff-DCEEF2?style=flat-square&labelColor=0A2F3A" alt="Cite"></a></p>

**Das fotos de campo à imagem retificada, em escala fixa, da placa de assentamento — no navegador.**

*[English version → README.md](README.md)*

O PlatePrep prepara as fotos de uma campanha de **placas de assentamento** para anotação no
[CoralNet](https://coralnet.ucsd.edu) e em outras plataformas, num único fluxo guiado de
navegador: metadados da campanha → triagem por placa → seleção → recorte com correção de
perspectiva e, debaixo d'água, de refração, em escala fixa → imagens nomeadas + CSVs prontos para
importar + manifesto com a geometria de cada recorte + metadados iFDO opcionais.

- **Arquivo único, sem instalação** — `PlatePrep.html` roda em qualquer navegador desktop baseado
  em Chromium.
- Interface **bilíngue** (português / inglês), alternável a qualquer momento.
- **As fotos não saem do seu computador** — todo o processamento é local. A única chamada externa
  opcional é a busca de clima (Open-Meteo).
- **Corrige a refração da janela plana** — fotos feitas debaixo d'água são corrigidas antes da
  retificação da placa, a partir do campo de visão que a câmera grava em cada arquivo; sem alvo de
  calibração.
- **Reprodutível por construção** — os 4 cantos-fonte de cada recorte e a correção aplicada ficam
  registrados num manifesto; qualquer recorte pode ser re-derivado e erros de operador podem ser
  triados sem reinspecionar imagens.

**Experimente agora:** <https://www.projetobioe.com/plateprep.html> (instância hospedada, HTTPS)

## O fluxo em 5 etapas

| Etapa | O que acontece |
|---|---|
| **1 · Configurar** | Experimento, local, fotógrafo, profundidade, nº de placas, tamanho da placa e mapa placa → tratamento. **Data, câmera e GPS vêm do EXIF** das fotos; sem GPS (ex.: GoPro HERO12), digite as coordenadas ou escolha um **sítio salvo**. **O meio é obrigatório** (no ar, ou debaixo d'água — mar, água doce ou outro índice de refração): debaixo d'água o PlatePrep corrige a refração na janela plana da câmera. Um clique busca o **clima no Open-Meteo** (ar e condições do serviço histórico, baseado na reanálise ERA5; temperatura da água do serviço marinho). Tudo editável. |
| **2 · Triagem** *(opcional)* | As fotos da campanha em sequência, com a hora do EXIF; clique na **primeira foto de cada placa** e o programa agrupa e numera o resto. Pode ser pulada. |
| **3 · Seleção** | Galeria de miniaturas; cada foto mostra a placa da triagem; marque as que serão recortadas (as já cortadas vêm desmarcadas). |
| **4 · Recorte** | Clique os 4 cantos da placa → correção de refração (quando ligada) e retificação por homografia exata, pixel a pixel, com **escala fixa** (lado da imagem = lado da placa), a partir da foto em resolução nativa. Um canto escondido pode ser obtido de **dois pontos em cada uma das arestas que chegam a ele** (`E`). A placa vem preenchida pela triagem; tratamento, nome e sequência são automáticos. `Enter` salva e avança. |
| **5 · Finalizar** | A pasta de saída recebe os recortes (`Placa##_T?_EXP_AAAA_MM_DD_##.JPG`, escala embutida no cabeçalho JFIF), **`metadata_coralnet.csv`** (pronto para importar), **`triage_mapping.csv`**, **`crop_manifest.csv/.json`** (os 4 cantos e a correção de cada recorte), **`PlatePrep_ImageJ_scale.ijm`** (macro de calibração do ImageJ) e, opcionalmente, um arquivo de metadados **iFDO** do conjunto de imagens. |

### O fluxo, em imagens

<table><tr><td width="50%"><img src="docs/assets/step1-setup.png" alt="Etapa 1 — Configurar"><br><sub><b>1 · Configurar</b> — metadados da campanha pré-preenchidos do EXIF/GPS; o meio em que as fotos foram feitas; clima com um clique (Open-Meteo).</sub></td><td width="50%"><img src="docs/assets/step2-triage.png" alt="Etapa 2 — Triagem"><br><sub><b>2 · Triagem</b> — clique na primeira foto de cada placa; o resto é agrupado e numerado.</sub></td></tr><tr><td><img src="docs/assets/step4-crop.png" alt="Etapa 4 — Recorte"><br><sub><b>4 · Recorte</b> — quatro cantos → correção de refração e homografia em escala fixa; o contorno acompanha as arestas arqueadas da placa; placa herdada da triagem; nome e notas automáticos.</sub></td><td><img src="docs/assets/step4-edges.png" alt="Etapa 4 — Canto por arestas"><br><sub><b>4 · Canto por arestas</b> — um canto escondido colocado na interseção das duas arestas que chegam a ele.</sub></td></tr><tr><td><img src="docs/assets/step5-finish.png" alt="Etapa 5 — Finalizar"><br><sub><b>5 · Finalizar</b> — recortes, CSV de metadados, mapa da triagem e manifesto gravados na pasta de saída.</sub></td><td><img src="docs/assets/step5-ifdo.png" alt="Etapa 5 — iFDO"><br><sub><b>5 · iFDO</b> — metadados FAIR do conjunto de imagens, pré-preenchidos com a campanha.</sub></td></tr></table>

*(Capturas de tela com a interface em inglês; o manual em português traz as telas em português.)*

Instruções completas, com capturas de tela, nos manuais: [`docs/Manual_PlatePrep_PT.pdf`](docs/Manual_PlatePrep_PT.pdf) · [`docs/Manual_PlatePrep_EN.pdf`](docs/Manual_PlatePrep_EN.pdf).

## Começando

**Use a instância hospedada** (recomendado): abra <https://www.projetobioe.com/plateprep.html> no
Google Chrome ou Microsoft Edge, clique em *Escolher pastas e começar* e selecione a pasta de
entrada (fotos da campanha, JPG/PNG) e uma pasta de saída.

**Ou rode você mesmo:** baixe [`PlatePrep.html`](PlatePrep.html) e abra no Chrome. O acesso direto
às pastas usa a API File System Access, que exige contexto seguro (HTTPS ou `localhost`); aberto
por `file://` o navegador pode restringir o acesso a pastas — nesse caso o PlatePrep empacota os
resultados num `.zip` para download. Para hospedar, sirva o arquivo único como estático em HTTPS —
sem build, sem backend.

### Requisitos

- Navegador **desktop** baseado em Chromium (Chrome, Edge). Outros caem no modo `.zip`.
- Fotos disponíveis no disco local (no Google Drive, marque *Disponível off-line*).
- Internet só para a busca opcional de clima (e para o modo `.zip`, que carrega o JSZip de um CDN);
  todos os campos podem ser preenchidos à mão.

## Saídas

| Arquivo | Conteúdo |
|---|---|
| `Placa##_T<letra>_<EXP>_<AAAA>_<MM>_<DD>_<seq>.JPG` | Recortes quadrados, em escala fixa, corrigidos de perspectiva e (quando ligada) de refração (prefixo `Placa`/`Plate` configurável). Nomes autoexplicativos e parseáveis; um sufixo opcional depois da sequência marca capturas de laboratório (`_LF` foto simples, `_LM` mosaico). **A escala física (px/cm) vai embutida no cabeçalho JFIF do JPEG** — nada é desenhado sobre a imagem; Photoshop, GIMP, QGIS, Python/PIL etc. abrem o recorte já calibrado. Cada arquivo leva no EXIF um identificador único (`ImageUniqueID`), a data e a câmera da foto original e a versão do programa. |
| `metadata_coralnet.csv` | Um registro por imagem com as colunas que o CoralNet importa: `Name, Date, Experiment, Site, Treatment, Exposure_Days, Plate, Height (cm), Latitude, Longitude, Depth, Camera, Photographer, Water quality, Strobes, Framing gear used, White balance card, Comments`. `Exposure_Days` calculado da data de instalação; `Comments` traz o clima do dia. |
| `triage_mapping.csv` | Foto original → placa / tratamento / sequência — registro permanente do log fotográfico da campanha. |
| `crop_manifest.csv` / `.json` | Para cada recorte: os 4 cantos na imagem-fonte, dimensões da tela de trabalho e do arquivo-fonte, tamanho da saída, tamanho da placa e px/cm; o modelo de correção e seus parâmetros (`refr_model`, `medium`, `n`, `fov_diag_deg`, `fov_source`, `f_px`, `cx`, `cy`, `k1`, `k2`, `lens_mode`); como cada canto foi obtido (`corner_src`); câmera e horário da foto original; `image_uuid` e `sha256` do recorte. Re-derive qualquer recorte; quantifique variabilidade entre operadores só com os manifestos. |
| `<nome-do-conjunto>_iFDO.yaml` | Opcional. Metadados [iFDO](https://ifdo-schema.org) v2.1.0 do conjunto de imagens (Schoening et al., 2022): o PlatePrep preenche campanha, posição, profundidade, câmera, campos de captura, identidade de cada imagem e calibração da foto original, e pede contexto, pessoas, licença e resumo. Os campos obrigatórios ainda vazios são listados na tela e no topo do arquivo. |
| `rederive_log.csv` / `render_audit.csv` | Gravados pelo modo *Re-derivar recortes de um manifesto* (tela inicial): log de resolução-fonte por recorte e auditoria de costuras — a forma executável da promessa de reprodutibilidade do manifesto. O modo repete a correção registrada em cada manifesto ou, para manifestos anteriores à v1.2, aplica a que for escolhida na janela; assim um conjunto recortado com uma versão anterior passa para a geometria corrigida sem clicar de novo em nenhum canto. |
| `PlatePrep_ImageJ_scale.ijm` | Macro do ImageJ/Fiji que define a calibração espacial global dos recortes da campanha (`Set Scale… distance=<px> known=<cm> unit=cm global`). O leitor JPEG do ImageJ ignora a densidade JFIF; rode uma vez por sessão (*Plugins › Macros › Run…*). |

O mapa placa → tratamento do experimento de revestimentos do Bioē (30 placas, tratamentos A–F) vem
embutido como modelo e é totalmente editável — inclusive a legenda — para qualquer outro experimento.

## Correção de refração

Uma câmera atrás de uma janela plana debaixo d'água não forma a imagem como uma câmera estenopeica:
a ampliação cresce do centro para as bordas (distorção em almofada). Os modos retilíneos das
câmeras (o *Linear* da GoPro) são calibrados para o ar e não removem esse efeito; depois da
retificação por quatro cantos, as arestas da placa continuam arqueadas e parte do recorte cai fora
da placa. A partir da v1.2.0, a etapa 1 pergunta onde as fotos foram feitas e, debaixo d'água, o
PlatePrep desfaz a refração antes da homografia. Para uma câmera retilínea de distância focal *f*
(pixels) logo atrás de uma janela plana fina, um ponto à distância *r<sub>d</sub>* do centro da
imagem pertence a

<p align="center"><i>r<sub>u</sub> = n f tan(asin(sen(atan(r<sub>d</sub> / f)) / n))</i></p>

em que *n* é o índice de refração da água (1,34 no mar, 1,333 em água doce, ou digitado). Nada é
ajustado: *f* sai do campo de visão diagonal que as câmeras GoPro gravam em cada arquivo, ou de um
campo de visão ou focal equivalente 35 mm digitados. Para lentes que não são retilíneas, pode-se
informar um polinômio radial de dois termos (*k1*, *k2*). Os cantos clicados e os pixels de saída
passam pela mesma correção, e os parâmetros vão para o manifesto. O modelo vale para lente
retilínea: o PlatePrep confere o modo da lente que as câmeras GoPro gravam, e foto que não foi feita
em modo Linear não é corrigida nem salva debaixo d'água. As arestas da placa são retas e
servem de conferência sem alvo: num recorte corrigido elas correm junto à borda da imagem.

## Limitações conhecidas (v1.2.1)

- Pressupõe placas planas, aproximadamente quadradas. A marcação dos cantos é manual: cada canto
  precisa estar visível, ou então as duas arestas que chegam a ele. Placas incrustadas até a
  margem, sem uns nem outras, não podem ser retificadas com confiança (detecção automática de
  cantos está no roadmap).
- O modelo de refração vale para câmera retilínea logo atrás de uma janela plana fina, com o eixo
  óptico no centro da imagem. Janelas espessas ou grande distância entre lente e janela não são
  modeladas; um domo bem centrado dispensa correção (escolha *No ar*).
- O campo de visão e o modo da lente só são lidos de arquivos GoPro. Para outras câmeras o campo de
  visão é digitado, vale para todas as fotos da campanha e não pode ser conferido pelo programa;
  fotos de câmeras diferentes devem ficar em campanhas separadas.
- Os dados de clima atrasam alguns dias (ERA5); campanhas recentes preenchem-se à mão.
- Recortes anteriores à v1.2.0 não têm correção de refração, e os anteriores à v1.1.0 foram
  decodificados com até 3600 px de largura e renderizados por uma malha 26 × 26 (ver CHANGELOG).
  O manifesto diz qual versão e qual correção geraram cada recorte, e o modo de re-derivação o
  refaz.

## Como citar

Se usar o PlatePrep, cite a versão arquivada do software:

> Galembeck, E. & Schlosser, C. F. (2026). *PlatePrep: browser-based preparation of settlement-plate imagery for annotation platforms* (v1.2.1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.24805955

DOI conceitual (sempre resolve para a versão mais recente): https://doi.org/10.5281/zenodo.21959574 · Metadados
legíveis por máquina em [`CITATION.cff`](CITATION.cff) (botão *Cite this repository* do GitHub). Um
artigo de métodos descrevendo e validando o pipeline está em submissão; esta seção será atualizada
com a referência.

## Contribuindo

Issues e pull requests são bem-vindos. O PlatePrep é um único arquivo HTML autocontido; a
retificação (`solveH`, `warpTo`), a correção de refração (`makeCorr`, `corrUnd`, `corrDis`), o EXIF, o CSV, o iFDO e o manifesto são JavaScript puro, sem
dependências. Ao relatar um bug, descreva o navegador e anexe um conjunto mínimo de fotos.

## Licença e créditos

**CC BY 4.0** — ver [`LICENSE`](LICENSE).

**Projeto Bioē** — Instituto de Biologia da Unicamp, Departamento de Bioquímica e Biologia
Molecular, com o Centro de Biologia Marinha (CEBIMar/USP). Financiamento: FAPESP — *Technological
Innovation Programs / PROASA – Program for the South Atlantic Ocean and Antarctic Sciences*,
Research Project – Regular, Call for Proposals (2025), 1st Cycle, processo **#2025/0787809**.

Dados de clima: [Open-Meteo](https://open-meteo.com) (serviço histórico baseado na reanálise ERA5;
serviço marinho).

<p align="center"><img src="docs/assets/footer.png" alt="Bioē · Institute of Biology · Unicamp · FAPESP #2025/0787809 · CC BY 4.0" width="100%"></p>
