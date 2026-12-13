# 🔬 Global AI Disciplines by Nation (`2022–2025`): Who Leads Each of the 15 Branches of AI?

[← Back to `Global AI Nations Scorecard` (`README.md`)](README.md) · [⚡ AI Compute & Energy Economics](AI-Compute-and-Energy-Economics.md) · [📊 Raw Country Matrix CSV (`52` Nations + EU-27)](data/telemetry/ai-disciplines-by-country.csv) · [🏆 Per-Discipline Leaders CSV](data/telemetry/ai-disciplines-global-leaders.csv) · [📈 2010–2025 Global Trend CSV](data/telemetry/openalex-ai-techniques-2010-2025.csv) · [⚙️ Reproducible Fetcher Script](scripts/fetch_ai_disciplines_by_country.py)

> **📰 Journalist, Ministry & Academic Quick-Cite (`CC BY 4.0` · 100% Live OpenAlex Primary Telemetry):**
> - **Interactive Web Edition (`dofollow`):** **[https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Disciplines-by-Nation.html](https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Disciplines-by-Nation.html)**
> - **Methodology:** Queries OpenAlex (`2022–2025`, `2,401,186` CS baseline works) across **15 canonical indexed AI disciplines** (`keywords.id`, `topics.id`, `concepts.id`). Each nation receives a **`0–100` log-normalized scale score** (`100.0` = `#1` single nation on that discipline) plus its **Revealed Comparative Advantage (`RCA`)** specialization index (`country discipline share ÷ world discipline share`).
> - **Headline Finding:** While the **US** and **China** lead raw Generative LLM, Computer Vision, and GNN volume, **Germany (`#2` globally)** and **France (`#3` globally)** both outrank China in **Symbolic & Formal Verification**, Germany ranks `#3` in **Ontologies & Knowledge Graphs** and `#5` in **AI for Science/Biotech**, **Medical AI**, and **Explainable AI & Security**, and the **EU-27 Bloc** ranks `#1` globally in **Symbolic Verification**, **Ontologies**, and **Causal Inference**.

![Global AI Disciplines by Nation Heatmap showing 0 to 100 OpenAlex scores across all 15 AI disciplines for the Top 20 nations and EU-27 Bloc](images/global-ai-disciplines-by-nation-heatmap.png)

---

## 1. Full 52-Nation & EU-27 15-Discipline Scoring Matrix (`0–100` Scale)

| # | Nation / Bloc | Avg | LLMs | NLP | Vision | Robot. | Symbol. | Ontol. | TimeS. | Optim. | Causal | RL | GNNs | Sci/Bio | Medical | XAI/Sec | Edge/N. | Top Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `1` | **[China](countries/cn-china.md)** (`CN`) | **`98.7`** | `99.1` | `100.0` | `100.0` | `100.0` | `89.7` | `100.0` | `100.0` | `100.0` | `92.9` | `100.0` | `100.0` | `100.0` | `100.0` | `99.2` | `100.0` | `Graph Neural Networks` (`2.66×`) |
| `2` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | **`95.3`** | `96.8` | `96.1` | `89.6` | `93.9` | `100.0` | `100.0` | `94.4` | `93.6` | `100.0` | `91.4` | `85.3` | `96.4` | `97.1` | `100.0` | `94.6` | `Symbolic & Formal Verification` (`2.50×`) |
| `3` | **[United States](countries/us-united-states.md)** (`US`) | **`94.2`** | `100.0` | `96.4` | `87.2` | `93.3` | `100.0` | `94.4` | `87.9` | `91.1` | `100.0` | `93.4` | `86.6` | `97.7` | `94.4` | `100.0` | `91.1` | `Generative LLMs` (`2.17×`) |
| `4` | **[India](countries/in-india.md)** (`IN`) | **`82.6`** | `81.3` | `89.0` | `87.7` | `75.8` | `77.1` | `90.2` | `80.1` | `84.8` | `64.8` | `83.2` | `70.0` | `86.3` | `92.7` | `88.3` | `87.9` | `Medical & Clinical AI` (`1.34×`) |
| `5` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | **`82.1`** | `84.2` | `83.1` | `78.2` | `81.1` | `92.3` | `86.1` | `75.0` | `78.9` | `87.5` | `81.0` | `72.3` | `81.6` | `83.4` | `86.7` | `79.8` | `Causal Inference` (`2.61×`) |
| `6` | **[Germany](countries/de-germany.md)** (`DE`) | **`81.5`** | `82.6` | `82.3` | `77.5` | `80.2` | `93.3` | `94.1` | `75.9` | `77.6` | `87.2` | `75.7` | `70.7` | `80.2` | `82.4` | `85.9` | `77.0` | `Symbolic & Formal Verification` (`2.70×`) |
| `7` | **[France](countries/fr-france.md)** (`FR`) | **`77.5`** | `73.5` | `78.3` | `73.3` | `74.1` | `93.2` | `89.2` | `74.7` | `77.9` | `81.9` | `70.8` | `68.3` | `73.8` | `79.1` | `80.0` | `73.9` | `Symbolic & Formal Verification` (`3.69×`) |
| `8` | **[Canada](countries/ca-canada.md)** (`CA`) | **`75.5`** | `79.4` | `77.9` | `73.2` | `76.9` | `79.8` | `75.5` | `68.2` | `74.5` | `75.1` | `77.8` | `66.3` | `73.3` | `78.5` | `80.8` | `76.0` | `Reinforcement Learning` (`2.08×`) |
| `9` | **[Japan](countries/jp-japan.md)** (`JP`) | **`75.1`** | `76.7` | `78.7` | `78.3` | `79.3` | `78.9` | `71.1` | `69.8` | `75.2` | `71.5` | `73.5` | `65.1` | `75.5` | `78.3` | `77.4` | `76.6` | `Robotics & Control` (`1.89×`) |
| `10` | **[Italy](countries/it-italy.md)** (`IT`) | **`75.0`** | `76.0` | `74.9` | `71.0` | `71.9` | `84.2` | `87.6` | `67.7` | `71.3` | `78.9` | `67.9` | `65.6` | `72.5` | `79.3` | `80.0` | `76.4` | `Ontologies & Knowledge Graphs` (`2.79×`) |
| `11` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | **`73.5`** | `77.8` | `78.4` | `79.2` | `77.9` | `65.8` | `65.4` | `72.7` | `71.5` | `57.1` | `75.9` | `67.1` | `75.2` | `78.4` | `79.0` | `80.8` | `Edge & Neuromorphic AI` (`2.24×`) |
| `12` | **[Australia](countries/au-australia.md)** (`AU`) | **`73.2`** | `77.0` | `75.3` | `72.8` | `72.3` | `71.3` | `70.4` | `71.7` | `72.9` | `72.0` | `71.5` | `74.4` | `68.0` | `74.6` | `80.7` | `73.4` | `Graph Neural Networks` (`2.75×`) |
| `13` | **[Spain](countries/es-spain.md)** (`ES`) | **`70.2`** | `72.0` | `72.8` | `67.8` | `69.4` | `72.4` | `79.5` | `67.9` | `67.8` | `71.7` | `64.8` | `57.7` | `70.5` | `72.9` | `73.6` | `71.8` | `Ontologies & Knowledge Graphs` (`1.87×`) |
| `14` | **[Netherlands](countries/nl-netherlands.md)** (`NL`) | **`69.0`** | `70.9` | `71.7` | `64.3` | `67.0` | `81.7` | `78.5` | `59.2` | `65.6` | `76.1` | `64.5` | `57.6` | `63.8` | `75.5` | `74.0` | `64.7` | `Causal Inference` (`3.70×`) |
| `15` | **[Singapore](countries/sg-singapore.md)** (`SG`) | **`68.5`** | `77.3` | `75.1` | `70.7` | `71.3` | `65.1` | `58.5` | `63.7` | `66.6` | `61.8` | `70.8` | `68.4` | `63.4` | `64.8` | `77.2` | `72.1` | `Generative LLMs` (`2.66×`) |
| `16` | **[Brazil](countries/br-brazil.md)** (`BR`) | **`67.6`** | `71.5` | `71.1` | `66.1` | `66.1` | `72.7` | `80.8` | `66.3` | `67.5` | `63.3` | `62.0` | `55.4` | `66.1` | `70.6` | `69.5` | `64.3` | `Ontologies & Knowledge Graphs` (`1.96×`) |
| `17` | **[Switzerland](countries/ch-switzerland.md)** (`CH`) | **`67.2`** | `69.8` | `70.6` | `66.2` | `68.0` | `73.9` | `67.5` | `56.6` | `65.1` | `70.3` | `61.8` | `57.3` | `71.3` | `72.5` | `72.2` | `65.6` | `Causal Inference` (`2.93×`) |
| `18` | **[Sweden](countries/se-sweden.md)** (`SE`) | **`63.7`** | `64.2` | `63.5` | `61.1` | `64.5` | `74.3` | `68.0` | `56.0` | `64.2` | `64.7` | `62.2` | `50.1` | `66.1` | `66.1` | `67.8` | `63.1` | `Symbolic & Formal Verification` (`2.78×`) |
| `19` | **[Indonesia](countries/id-indonesia.md)** (`ID`) | **`62.3`** | `62.7` | `78.1` | `72.7` | `59.1` | `50.7` | `72.9` | `80.8` | `63.0` | `44.8` | `54.7` | `45.1` | `61.9` | `70.8` | `61.8` | `54.9` | `Time-Series & Forecasting` (`1.02×`) |
| `20` | **[Saudi Arabia](countries/sa-saudi-arabia.md)** (`SA`) | **`62.1`** | `62.8` | `68.9` | `67.3` | `55.1` | `45.5` | `64.6` | `55.9` | `69.8` | `41.7` | `63.8` | `50.5` | `69.1` | `73.0` | `71.4` | `71.6` | `Edge & Neuromorphic AI` (`1.86×`) |
| `21` | **[Austria](countries/at-austria.md)** (`AT`) | **`61.9`** | `62.4` | `61.8` | `59.7` | `59.6` | `76.7` | `71.4` | `55.7` | `60.2` | `63.7` | `55.1` | `53.8` | `59.0` | `65.2` | `65.4` | `58.3` | `Symbolic & Formal Verification` (`3.96×`) |
| `22` | **[Turkey](countries/tr-turkey.md)** (`TR`) | **`61.8`** | `62.8` | `68.4` | `68.0` | `62.2` | `51.3` | `58.9` | `61.5` | `69.7` | `45.7` | `59.0` | `51.5` | `63.7` | `75.2` | `66.9` | `61.5` | `Medical & Clinical AI` (`1.79×`) |
| `23` | **[Taiwan](countries/tw-taiwan.md)** (`TW`) | **`60.3`** | `63.6` | `65.2` | `70.0` | `63.3` | `51.3` | `55.2` | `53.5` | `66.6` | `34.1` | `62.4` | `52.5` | `62.5` | `69.5` | `65.9` | `68.9` | `Edge & Neuromorphic AI` (`1.95×`) |
| `24` | **[Poland](countries/pl-poland.md)** (`PL`) | **`59.8`** | `59.6` | `62.7` | `62.3` | `59.0` | `66.5` | `66.6` | `58.5` | `62.4` | `50.3` | `52.9` | `48.1` | `60.9` | `65.2` | `65.1` | `56.9` | `Ontologies & Knowledge Graphs` (`1.77×`) |
| `25` | **[Belgium](countries/be-belgium.md)** (`BE`) | **`59.3`** | `57.8` | `61.0` | `59.3` | `57.3` | `68.5` | `66.8` | `49.4` | `59.5` | `61.6` | `54.7` | `46.9` | `58.0` | `65.0` | `64.1` | `59.6` | `Causal Inference` (`2.73×`) |
| `26` | **[Greece](countries/gr-greece.md)** (`GR`) | **`59.3`** | `60.8` | `62.5` | `59.2` | `57.4` | `55.0` | `74.0` | `56.7` | `56.5` | `53.3` | `55.8` | `50.4` | `55.9` | `61.4` | `63.9` | `66.6` | `Ontologies & Knowledge Graphs` (`3.48×`) |
| `27` | **[Norway](countries/no-norway.md)** (`NO`) | **`58.7`** | `60.9` | `60.8` | `60.1` | `57.5` | `63.0` | `67.8` | `56.4` | `55.4` | `54.9` | `55.9` | `49.8` | `51.4` | `63.0` | `65.5` | `57.4` | `Ontologies & Knowledge Graphs` (`2.47×`) |
| `28` | **[Denmark](countries/dk-denmark.md)** (`DK`) | **`58.6`** | `59.0` | `62.0` | `56.9` | `54.4` | `75.0` | `59.2` | `58.9` | `55.5` | `56.3` | `50.5` | `51.0` | `59.0` | `63.7` | `62.7` | `54.6` | `Symbolic & Formal Verification` (`4.71×`) |
| `29` | **[United Arab Emirates](countries/ae-united-arab-emirates.md)** (`AE`) | **`57.9`** | `66.1` | `66.1` | `62.4` | `56.7` | `43.6` | `46.3` | `49.7` | `61.7` | `56.9` | `59.9` | `48.8` | `53.1` | `63.3` | `68.7` | `65.9` | `Edge & Neuromorphic AI` (`2.22×`) |
| `30` | **[Portugal](countries/pt-portugal.md)** (`PT`) | **`57.9`** | `60.7` | `62.1` | `58.9` | `57.0` | `70.3` | `65.7` | `53.5` | `55.4` | `52.0` | `53.1` | `37.6` | `56.6` | `62.8` | `63.5` | `59.2` | `Symbolic & Formal Verification` (`2.50×`) |
| `31` | **[Finland](countries/fi-finland.md)** (`FI`) | **`57.3`** | `64.1` | `62.7` | `59.8` | `60.6` | `54.3` | `58.9` | `48.4` | `57.6` | `55.1` | `58.2` | `41.6` | `56.6` | `58.1` | `63.1` | `60.4` | `Causal Inference` (`1.40×`) |
| `32` | **[Czechia](countries/cz-czechia.md)** (`CZ`) | **`56.9`** | `57.9` | `64.2` | `60.1` | `59.4` | `72.5` | `64.4` | `49.4` | `61.5` | `56.1` | `47.2` | `41.3` | `54.6` | `57.1` | `56.7` | `50.6` | `Symbolic & Formal Verification` (`3.40×`) |
| `33` | **[Ukraine](countries/ua-ukraine.md)** (`UA`) | **`56.7`** | `61.8` | `65.0` | `63.1` | `55.5` | `64.1` | `74.1` | `57.3` | `59.5` | `46.5` | `49.0` | `36.7` | `48.5` | `57.2` | `60.7` | `51.8` | `Ontologies & Knowledge Graphs` (`1.95×`) |
| `34` | **[Vietnam](countries/vn-vietnam.md)** (`VN`) | **`56.6`** | `59.4` | `65.7` | `63.5` | `56.6` | `41.7` | `59.4` | `56.4` | `65.6` | `34.1` | `55.1` | `54.9` | `55.0` | `62.9` | `61.7` | `56.8` | `Combinatorial Optimization` (`2.21×`) |
| `35` | **[Malaysia](countries/my-malaysia.md)** (`MY`) | **`56.5`** | `55.8` | `64.9` | `67.6` | `56.9` | `29.4` | `64.1` | `56.0` | `64.8` | `31.9` | `59.1` | `47.6` | `56.9` | `68.2` | `63.7` | `60.8` | `Combinatorial Optimization` (`0.95×`) |
| `36` | **[Israel](countries/il-israel.md)** (`IL`) | **`56.4`** | `62.2` | `63.7` | `58.1` | `56.5` | `66.3` | `47.9` | `47.7` | `63.3` | `47.7` | `52.8` | `48.7` | `56.0` | `57.2` | `66.6` | `50.7` | `Symbolic & Formal Verification` (`2.33×`) |
| `37` | **[Ireland](countries/ie-ireland.md)** (`IE`) | **`54.7`** | `59.6` | `62.3` | `56.0` | `51.3` | `52.6` | `63.7` | `49.2` | `51.1` | `43.8` | `56.0` | `47.3` | `48.5` | `58.1` | `64.8` | `56.9` | `Ontologies & Knowledge Graphs` (`2.60×`) |
| `38` | **[Mexico](countries/mx-mexico.md)** (`MX`) | **`52.4`** | `52.5` | `59.8` | `58.6` | `53.6` | `50.9` | `55.0` | `47.1` | `62.9` | `46.9` | `45.3` | `38.3` | `54.0` | `60.7` | `50.0` | `50.0` | `Combinatorial Optimization` (`2.02×`) |
| `39` | **[Egypt](countries/eg-egypt.md)** (`EG`) | **`52.1`** | `54.5` | `62.1` | `62.5` | `50.5` | `31.2` | `56.1` | `50.0` | `65.1` | `21.4` | `51.7` | `36.5` | `57.0` | `67.9` | `57.8` | `57.4` | `Combinatorial Optimization` (`1.87×`) |
| `40` | **[South Africa](countries/za-south-africa.md)** (`ZA`) | **`50.2`** | `47.3` | `56.0` | `51.6` | `49.4` | `47.4` | `57.1` | `44.0` | `59.1` | `51.8` | `50.0` | `31.7` | `51.0` | `51.7` | `54.9` | `49.3` | `Causal Inference` (`1.98×`) |
| `41` | **[Thailand](countries/th-thailand.md)** (`TH`) | **`49.8`** | `51.6` | `59.9` | `59.9` | `47.0` | `35.4` | `58.2` | `45.4` | `60.6` | `36.0` | `45.0` | `34.2` | `54.4` | `60.5` | `51.2` | `47.7` | `Combinatorial Optimization` (`1.40×`) |
| `42` | **[Romania](countries/ro-romania.md)** (`RO`) | **`49.5`** | `55.8` | `57.2` | `55.9` | `47.3` | `57.8` | `53.0` | `44.2` | `58.7` | `34.1` | `44.4` | `29.1` | `43.7` | `60.0` | `54.4` | `47.4` | `Combinatorial Optimization` (`1.74×`) |
| `43` | **[New Zealand](countries/nz-new-zealand.md)** (`NZ`) | **`49.0`** | `55.8` | `52.8` | `54.5` | `45.3` | `55.8` | `39.0` | `45.9` | `50.5` | `44.3` | `45.7` | `44.5` | `44.5` | `53.2` | `54.5` | `48.4` | `Symbolic & Formal Verification` (`1.69×`) |
| `44` | **[Nigeria](countries/ng-nigeria.md)** (`NG`) | **`45.9`** | `42.6` | `55.0` | `51.5` | `37.5` | `37.6` | `52.2` | `47.5` | `56.7` | `27.7` | `45.0` | `24.6` | `51.2` | `52.9` | `57.2` | `48.7` | `Combinatorial Optimization` (`1.19×`) |
| `45` | **[Chile](countries/cl-chile.md)** (`CL`) | **`45.0`** | `47.6` | `48.9` | `46.7` | `46.8` | `46.2` | `48.7` | `35.7` | `54.4` | `36.0` | `45.5` | `33.4` | `45.3` | `50.1` | `49.5` | `40.4` | `Combinatorial Optimization` (`2.14×`) |
| `46` | **[Colombia](countries/co-colombia.md)** (`CO`) | **`44.5`** | `48.6` | `50.6` | `51.1` | `47.7` | `45.8` | `51.0` | `41.4` | `44.0` | `31.9` | `42.3` | `22.5` | `46.2` | `56.6` | `47.0` | `40.2` | `Ontologies & Knowledge Graphs` (`1.08×`) |
| `47` | **[Luxembourg](countries/lu-luxembourg.md)** (`LU`) | **`41.6`** | `50.7` | `48.4` | `42.8` | `45.6` | `47.8` | `42.8` | `31.3` | `41.7` | `23.8` | `42.8` | `36.2` | `38.0` | `35.1` | `53.4` | `44.2` | `Explainable AI & Security` (`2.01×`) |
| `48` | **[Argentina](countries/ar-argentina.md)** (`AR`) | **`41.6`** | `48.0` | `48.0` | `42.4` | `37.9` | `60.1` | `50.1` | `31.3` | `40.5` | `30.6` | `32.8` | `20.0` | `49.8` | `47.5` | `44.9` | `39.4` | `Symbolic & Formal Verification` (`3.99×`) |
| `49` | **[Qatar](countries/qa-qatar.md)** (`QA`) | **`39.5`** | `49.2` | `51.8` | `46.8` | `32.1` | `13.0` | `32.3` | `35.2` | `46.5` | `18.4` | `44.7` | `27.1` | `39.3` | `52.8` | `51.6` | `51.5` | `Edge & Neuromorphic AI` (`2.54×`) |
| `50` | **[Philippines](countries/ph-philippines.md)** (`PH`) | **`39.2`** | `44.9` | `53.6` | `55.0` | `41.3` | `24.6` | `26.2` | `37.2` | `42.3` | `21.4` | `38.8` | `27.8` | `40.0` | `47.8` | `43.4` | `43.4` | `Computer Vision` (`0.86×`) |
| `51` | **[Estonia](countries/ee-estonia.md)** (`EE`) | **`36.3`** | `43.2` | `44.8` | `37.7` | `32.8` | `57.4` | `43.4` | `25.4` | `31.8` | `27.7` | `28.3` | `20.0` | `33.2` | `32.8` | `48.0` | `38.0` | `Symbolic & Formal Verification` (`5.39×`) |
| `52` | **[Kenya](countries/ke-kenya.md)** (`KE`) | **`27.1`** | `26.0` | `40.8` | `37.1` | `17.9` | `16.4` | `39.0` | `30.5` | `31.5` | `0.0` | `26.8` | `14.2` | `24.3` | `37.5` | `36.3` | `28.8` | `Ontologies & Knowledge Graphs` (`2.13×`) |

---

## 2. Top 10 Nations (+ EU-27 Bloc) per AI Discipline (`2022–2025` OpenAlex Volumes)

### Generative LLMs

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[United States](countries/us-united-states.md)** (`US`) | `19,273` | **`100.0`** | `2.17×` |
| `2` | **[China](countries/cn-china.md)** (`CN`) | `17,577` | **`99.1`** | `1.06×` |
| `3` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `4,065` | **`84.2`** | `1.51×` |
| `4` | **[Germany](countries/de-germany.md)** (`DE`) | `3,459` | **`82.6`** | `1.29×` |
| `5` | **[India](countries/in-india.md)** (`IN`) | `3,054` | **`81.3`** | `0.43×` |
| `6` | **[Canada](countries/ca-canada.md)** (`CA`) | `2,520` | **`79.4`** | `1.61×` |
| `7` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `2,155` | **`77.8`** | `1.18×` |
| `8` | **[Singapore](countries/sg-singapore.md)** (`SG`) | `2,059` | **`77.3`** | `2.66×` |
| `9` | **[Australia](countries/au-australia.md)** (`AU`) | `1,997` | **`77.0`** | `1.51×` |
| `10` | **[Japan](countries/jp-japan.md)** (`JP`) | `1,928` | **`76.7`** | `1.10×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `14,087` | **`96.8`** | `1.07×` |

---

### Natural Language Processing

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `41,586` | **`100.0`** | `1.18×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `28,219` | **`96.4`** | `1.50×` |
| `3` | **[India](countries/in-india.md)** (`IN`) | `12,946` | **`89.0`** | `0.85×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `6,911` | **`83.1`** | `1.21×` |
| `5` | **[Germany](countries/de-germany.md)** (`DE`) | `6,296` | **`82.3`** | `1.11×` |
| `6` | **[Japan](countries/jp-japan.md)** (`JP`) | `4,296` | **`78.7`** | `1.15×` |
| `7` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `4,167` | **`78.4`** | `1.08×` |
| `8` | **[France](countries/fr-france.md)** (`FR`) | `4,115` | **`78.3`** | `1.00×` |
| `9` | **[Indonesia](countries/id-indonesia.md)** (`ID`) | `4,040` | **`78.1`** | `0.42×` |
| `10` | **[Canada](countries/ca-canada.md)** (`CA`) | `3,979` | **`77.9`** | `1.20×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `27,475` | **`96.1`** | `0.98×` |

---

### Computer Vision

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `124,731` | **`100.0`** | `1.94×` |
| `2` | **[India](countries/in-india.md)** (`IN`) | `29,541` | **`87.7`** | `1.07×` |
| `3` | **[United States](countries/us-united-states.md)** (`US`) | `27,782` | **`87.2`** | `0.81×` |
| `4` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `10,908` | **`79.2`** | `1.55×` |
| `5` | **[Japan](countries/jp-japan.md)** (`JP`) | `9,825` | **`78.3`** | `1.45×` |
| `6` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `9,686` | **`78.2`** | `0.93×` |
| `7` | **[Germany](countries/de-germany.md)** (`DE`) | `8,913` | **`77.5`** | `0.86×` |
| `8` | **[France](countries/fr-france.md)** (`FR`) | `5,447` | **`73.3`** | `0.73×` |
| `9` | **[Canada](countries/ca-canada.md)** (`CA`) | `5,346` | **`73.2`** | `0.89×` |
| `10` | **[Australia](countries/au-australia.md)** (`AU`) | `5,135` | **`72.8`** | `1.01×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `36,906` | **`89.6`** | `0.72×` |

---

### Robotics & Control

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `22,820` | **`100.0`** | `1.60×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `11,645` | **`93.3`** | `1.53×` |
| `3` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `3,426` | **`81.1`** | `1.48×` |
| `4` | **[Germany](countries/de-germany.md)** (`DE`) | `3,114` | **`80.2`** | `1.36×` |
| `5` | **[Japan](countries/jp-japan.md)** (`JP`) | `2,855` | **`79.3`** | `1.89×` |
| `6` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `2,486` | **`77.9`** | `1.59×` |
| `7` | **[Canada](countries/ca-canada.md)** (`CA`) | `2,256` | **`76.9`** | `1.68×` |
| `8` | **[India](countries/in-india.md)** (`IN`) | `2,010` | **`75.8`** | `0.33×` |
| `9` | **[France](countries/fr-france.md)** (`FR`) | `1,693` | **`74.1`** | `1.02×` |
| `10` | **[Australia](countries/au-australia.md)** (`AU`) | `1,413` | **`72.3`** | `1.25×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `12,403` | **`93.9`** | `1.10×` |

---

### Symbolic & Formal Verification

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[United States](countries/us-united-states.md)** (`US`) | `4,725` | **`100.0`** | `1.43×` |
| `2` | **[Germany](countries/de-germany.md)** (`DE`) | `2,683` | **`93.3`** | `2.70×` |
| `3` | **[France](countries/fr-france.md)** (`FR`) | `2,650` | **`93.2`** | `3.69×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `2,454` | **`92.3`** | `2.45×` |
| `5` | **[China](countries/cn-china.md)** (`CN`) | `1,984` | **`89.7`** | `0.32×` |
| `6` | **[Italy](countries/it-italy.md)** (`IT`) | `1,245` | **`84.2`** | `2.30×` |
| `7` | **[Netherlands](countries/nl-netherlands.md)** (`NL`) | `1,006` | **`81.7`** | `3.37×` |
| `8` | **[Canada](countries/ca-canada.md)** (`CA`) | `851` | **`79.8`** | `1.47×` |
| `9` | **[Japan](countries/jp-japan.md)** (`JP`) | `791` | **`78.9`** | `1.21×` |
| `10` | **[India](countries/in-india.md)** (`IN`) | `682` | **`77.1`** | `0.26×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `12,249` | **`100.0`** | `2.50×` |

---

### Ontologies & Knowledge Graphs

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `1,667` | **`100.0`** | `0.62×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `1,097` | **`94.4`** | `0.76×` |
| `3` | **[Germany](countries/de-germany.md)** (`DE`) | `1,076` | **`94.1`** | `2.47×` |
| `4` | **[India](countries/in-india.md)** (`IN`) | `807` | **`90.2`** | `0.69×` |
| `5` | **[France](countries/fr-france.md)** (`FR`) | `750` | **`89.2`** | `2.38×` |
| `6` | **[Italy](countries/it-italy.md)** (`IT`) | `663` | **`87.6`** | `2.79×` |
| `7` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `594` | **`86.1`** | `1.35×` |
| `8` | **[Brazil](countries/br-brazil.md)** (`BR`) | `399` | **`80.8`** | `1.96×` |
| `9` | **[Spain](countries/es-spain.md)** (`ES`) | `363` | **`79.5`** | `1.87×` |
| `10` | **[Netherlands](countries/nl-netherlands.md)** (`NL`) | `338` | **`78.5`** | `2.58×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `4,894` | **`100.0`** | `2.28×` |

---

### Time-Series & Forecasting

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `5,751` | **`100.0`** | `1.47×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `2,016` | **`87.9`** | `0.96×` |
| `3` | **[Indonesia](countries/id-indonesia.md)** (`ID`) | `1,087` | **`80.8`** | `1.02×` |
| `4` | **[India](countries/in-india.md)** (`IN`) | `1,022` | **`80.1`** | `0.61×` |
| `5` | **[Germany](countries/de-germany.md)** (`DE`) | `713` | **`75.9`** | `1.13×` |
| `6` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `660` | **`75.0`** | `1.04×` |
| `7` | **[France](countries/fr-france.md)** (`FR`) | `644` | **`74.7`** | `1.41×` |
| `8` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `538` | **`72.7`** | `1.25×` |
| `9` | **[Australia](countries/au-australia.md)** (`AU`) | `497` | **`71.7`** | `1.60×` |
| `10` | **[Japan](countries/jp-japan.md)** (`JP`) | `420` | **`69.8`** | `1.01×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `3,528` | **`94.4`** | `1.13×` |

---

### Combinatorial Optimization

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `27,809` | **`100.0`** | `1.69×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `11,140` | **`91.1`** | `1.27×` |
| `3` | **[India](countries/in-india.md)** (`IN`) | `5,873` | **`84.8`** | `0.83×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `3,215` | **`78.9`** | `1.21×` |
| `5` | **[France](countries/fr-france.md)** (`FR`) | `2,910` | **`77.9`** | `1.52×` |
| `6` | **[Germany](countries/de-germany.md)** (`DE`) | `2,799` | **`77.6`** | `1.06×` |
| `7` | **[Japan](countries/jp-japan.md)** (`JP`) | `2,190` | **`75.2`** | `1.26×` |
| `8` | **[Canada](countries/ca-canada.md)** (`CA`) | `2,042` | **`74.5`** | `1.32×` |
| `9` | **[Australia](countries/au-australia.md)** (`AU`) | `1,743` | **`72.9`** | `1.33×` |
| `10` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `1,497` | **`71.5`** | `0.83×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `14,443` | **`93.6`** | `1.11×` |

---

### Causal Inference

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[United States](countries/us-united-states.md)** (`US`) | `1,844` | **`100.0`** | `2.03×` |
| `2` | **[China](countries/cn-china.md)** (`CN`) | `1,079` | **`92.9`** | `0.63×` |
| `3` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `719` | **`87.5`** | `2.61×` |
| `4` | **[Germany](countries/de-germany.md)** (`DE`) | `705` | **`87.2`** | `2.57×` |
| `5` | **[France](countries/fr-france.md)** (`FR`) | `471` | **`81.9`** | `2.38×` |
| `6` | **[Italy](countries/it-italy.md)** (`IT`) | `376` | **`78.9`** | `2.52×` |
| `7` | **[Netherlands](countries/nl-netherlands.md)** (`NL`) | `304` | **`76.1`** | `3.70×` |
| `8` | **[Canada](countries/ca-canada.md)** (`CA`) | `282` | **`75.1`** | `1.76×` |
| `9` | **[Australia](countries/au-australia.md)** (`AU`) | `223` | **`72.0`** | `1.65×` |
| `10` | **[Spain](countries/es-spain.md)** (`ES`) | `218` | **`71.7`** | `1.79×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `2,875` | **`100.0`** | `2.13×` |

---

### Reinforcement Learning

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `14,254` | **`100.0`** | `1.64×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `7,573` | **`93.4`** | `1.63×` |
| `3` | **[India](countries/in-india.md)** (`IN`) | `2,845` | **`83.2`** | `0.76×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `2,315` | **`81.0`** | `1.64×` |
| `5` | **[Canada](countries/ca-canada.md)** (`CA`) | `1,699` | **`77.8`** | `2.08×` |
| `6` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `1,417` | **`75.9`** | `1.49×` |
| `7` | **[Germany](countries/de-germany.md)** (`DE`) | `1,391` | **`75.7`** | `0.99×` |
| `8` | **[Japan](countries/jp-japan.md)** (`JP`) | `1,126` | **`73.5`** | `1.22×` |
| `9` | **[Australia](countries/au-australia.md)** (`AU`) | `932` | **`71.5`** | `1.35×` |
| `10` | **[Singapore](countries/sg-singapore.md)** (`SG`) | `872` | **`70.8`** | `2.16×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `6,239` | **`91.4`** | `0.90×` |

---

### Graph Neural Networks

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `17,172` | **`100.0`** | `2.66×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `4,638` | **`86.6`** | `1.34×` |
| `3` | **[Australia](countries/au-australia.md)** (`AU`) | `1,413` | **`74.4`** | `2.75×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `1,155` | **`72.3`** | `1.10×` |
| `5` | **[Germany](countries/de-germany.md)** (`DE`) | `985` | **`70.7`** | `0.95×` |
| `6` | **[India](countries/in-india.md)** (`IN`) | `918` | **`70.0`** | `0.33×` |
| `7` | **[Singapore](countries/sg-singapore.md)** (`SG`) | `791` | **`68.4`** | `2.63×` |
| `8` | **[France](countries/fr-france.md)** (`FR`) | `781` | **`68.3`** | `1.04×` |
| `9` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `692` | **`67.1`** | `0.98×` |
| `10` | **[Canada](countries/ca-canada.md)** (`CA`) | `642` | **`66.3`** | `1.06×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `4,103` | **`85.3`** | `0.80×` |

---

### AI for Science & Biotech

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `8,401` | **`100.0`** | `1.23×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `6,817` | **`97.7`** | `1.86×` |
| `3` | **[India](countries/in-india.md)** (`IN`) | `2,429` | **`86.3`** | `0.83×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `1,586` | **`81.6`** | `1.43×` |
| `5` | **[Germany](countries/de-germany.md)** (`DE`) | `1,404` | **`80.2`** | `1.27×` |
| `6` | **[Japan](countries/jp-japan.md)** (`JP`) | `920` | **`75.5`** | `1.27×` |
| `7` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `889` | **`75.2`** | `1.19×` |
| `8` | **[France](countries/fr-france.md)** (`FR`) | `783` | **`73.8`** | `0.98×` |
| `9` | **[Canada](countries/ca-canada.md)** (`CA`) | `749` | **`73.3`** | `1.16×` |
| `10` | **[Italy](countries/it-italy.md)** (`IT`) | `699` | **`72.5`** | `1.16×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `6,055` | **`96.4`** | `1.11×` |

---

### Medical & Clinical AI

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `42,117` | **`100.0`** | `1.26×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `23,078` | **`94.4`** | `1.29×` |
| `3` | **[India](countries/in-india.md)** (`IN`) | `19,284` | **`92.7`** | `1.34×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `7,189` | **`83.4`** | `1.32×` |
| `5` | **[Germany](countries/de-germany.md)** (`DE`) | `6,460` | **`82.4`** | `1.20×` |
| `6` | **[Italy](countries/it-italy.md)** (`IT`) | `4,632` | **`79.3`** | `1.58×` |
| `7` | **[France](countries/fr-france.md)** (`FR`) | `4,565` | **`79.1`** | `1.17×` |
| `8` | **[Canada](countries/ca-canada.md)** (`CA`) | `4,288` | **`78.5`** | `1.36×` |
| `9` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `4,206` | **`78.4`** | `1.15×` |
| `10` | **[Japan](countries/jp-japan.md)** (`JP`) | `4,159` | **`78.3`** | `1.17×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `31,079` | **`97.1`** | `1.17×` |

---

### Explainable AI & Security

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[United States](countries/us-united-states.md)** (`US`) | `20,766` | **`100.0`** | `1.96×` |
| `2` | **[China](countries/cn-china.md)** (`CN`) | `19,144` | **`99.2`** | `0.97×` |
| `3` | **[India](countries/in-india.md)** (`IN`) | `6,486` | **`88.3`** | `0.76×` |
| `4` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `5,552` | **`86.7`** | `1.73×` |
| `5` | **[Germany](countries/de-germany.md)** (`DE`) | `5,095` | **`85.9`** | `1.60×` |
| `6` | **[Canada](countries/ca-canada.md)** (`CA`) | `3,083` | **`80.8`** | `1.65×` |
| `7` | **[Australia](countries/au-australia.md)** (`AU`) | `3,047` | **`80.7`** | `1.93×` |
| `8` | **[France](countries/fr-france.md)** (`FR`) | `2,853` | **`80.0`** | `1.24×` |
| `9` | **[Italy](countries/it-italy.md)** (`IT`) | `2,829` | **`80.0`** | `1.63×` |
| `10` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `2,565` | **`79.0`** | `1.18×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `20,887` | **`100.0`** | `1.33×` |

---

### Edge & Neuromorphic AI

| Global Rank | Nation / Bloc | `2022–2025` Papers | Discipline Score (`0–100`) | Specialization (`RCA`) |
| :---: | :--- | :---: | :---: | :---: |
| `1` | **[China](countries/cn-china.md)** (`CN`) | `18,640` | **`100.0`** | `1.61×` |
| `2` | **[United States](countries/us-united-states.md)** (`US`) | `7,767` | **`91.1`** | `1.26×` |
| `3` | **[India](countries/in-india.md)** (`IN`) | `5,676` | **`87.9`** | `1.14×` |
| `4` | **[South Korea](countries/kr-south-korea.md)** (`KR`) | `2,829` | **`80.8`** | `2.24×` |
| `5` | **[United Kingdom](countries/uk-united-kingdom.md)** (`UK`) | `2,549` | **`79.8`** | `1.36×` |
| `6` | **[Germany](countries/de-germany.md)** (`DE`) | `1,932` | **`77.0`** | `1.04×` |
| `7` | **[Japan](countries/jp-japan.md)** (`JP`) | `1,875` | **`76.6`** | `1.53×` |
| `8` | **[Italy](countries/it-italy.md)** (`IT`) | `1,837` | **`76.4`** | `1.81×` |
| `9` | **[Canada](countries/ca-canada.md)** (`CA`) | `1,767` | **`76.0`** | `1.63×` |
| `10` | **[France](countries/fr-france.md)** (`FR`) | `1,431` | **`73.9`** | `1.06×` |
| `EU-27` | **[European Union (EU-27 Bloc)](countries/eu27-european-union-eu27.md)** (`EU27`) | `10,951` | **`94.6`** | `1.19×` |
