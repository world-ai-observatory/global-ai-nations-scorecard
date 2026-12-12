# Global AI Brain Drain & Researcher Migration Atlas (`2026-12` Live OpenAlex Cohort)

[← Master 51-Nation Leaderboard (`README.md`)](../README.md) · [🌐 Interactive Web Edition (`dofollow`)](https://world-ai-observatory.github.io/global-ai-nations-scorecard/) · [📊 Raw Evidence Matrix (`2,028` Cells)](../data/raw-evidence-matrix.csv) · [🗣️ Global AI Voices](https://world-ai-observatory.github.io/global-ai-voices/) · [🧠 Neuro-Symbolic AI Lab Studies (`iunera`)](https://www.iunera.com/kraken/)

Since the legacy *MacroPolo Global AI Talent Tracker* ceased updates, journalists and science ministries have lacked a live, reproducible dataset tracking **where the world's top-cited AI scientists are moving**. This report audits **`3,200` of the highest-cited active AI researchers worldwide** alongside **`664,988` published AI authors** via the [OpenAlex REST API](https://api.openalex.org/), comparing each scientist's pre-2022 institutional base against their `2025–2026` affiliation.

![Global AI Brain Gain vs. Brain Drain Chart](../images/ai-brain-drain-net-flow.svg)

> **📰 Key Press Findings (`2026-12` Edition · `CC BY 4.0`):**
> - **Top Global Brain-Gain Magnets:** **United States (`+139` net elite researchers)**, **United Kingdom (`+113`)**, **China (`+59`, driven by `92` returnees from US institutions exceeding `71` outbound moves)**, **Switzerland (`+18`)**, **Australia (`+14`)**, **United Arab Emirates (`+12`)**, and **Denmark (`+10`)**.
> - **Sharpest Structural Brain-Drain Losses:** The **EU-27 Bloc shows a `-210` net extra-EU researcher deficit** (`157` to the US, `68` to the UK), led by **Germany (`-85`: `->US 50`, `->UK 16`, `->CH 14`)** and **France (`-49`: `->US 42`)**, alongside **India (`-45`)**, **Canada (`-33`)**, **Japan (`-27`)**, and **Israel (`-26`)**.
> - **Cite This Dataset:** *"World AI Observatory (2026-12): Global AI Brain Drain & Researcher Migration Atlas (OpenAlex 3,200-Scientist Longitudinal Cohort). https://world-ai-observatory.github.io/global-ai-nations-scorecard/reports/ai-brain-drain-and-talent-migration.html"* · Companion Study: [Demographics, Brain Drain & Grid Physics (`iunera.com/kraken`)](https://www.iunera.com/kraken/global-ai-country-scorecard-comparison-demographics-brain-drain-2026-2027/).

## Complete 52-Economy AI Researcher Migration & Density Table (`2026-12`)

| Country / Bloc | Active Published AI Authors (`>10` Works) | AI Authors per `1M` Workers | Elite Cohort Origin (`<=2021`) | Elite Cohort Current (`2026`) | Domestic Retained (`%`) | Inbound / Outbound | **Net Elite Flow** | Primary Migration Corridors (`OpenAlex`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| [United States (`US`)](../countries/us-united-states.md) | `115,399` | `675.6` | `1359` | `1498` | `994` (`73.1%`) | `+504` / `-365` | **`+139` (Net Magnet)** | `->UK (94); ->CN (92); <-CN (71)` |
| [United Kingdom (`UK`)](../countries/uk-united-kingdom.md) | `26,830` | `771.0` | `222` | `335` | `103` (`46.8%`) | `+232` / `-119` | **`+113` (Net Magnet)** | `<-US (94); ->US (62); <-CA (19)` |
| [China (`CN`)](../countries/cn-china.md) | `182,968` | `236.4` | `383` | `442` | `243` (`63.5%`) | `+199` / `-140` | **`+59` (Net Magnet)** | `<-US (92); ->US (71); <-SG (17)` |
| [Switzerland (`CH`)](../countries/ch-switzerland.md) | `7,178` | `1407.5` | `48` | `66` | `19` (`41.9%`) | `+47` / `-29` | **`+18` (Net Magnet)** | `<-DE (14); ->US (14); <-US (13)` |
| [Australia (`AU`)](../countries/au-australia.md) | `10,303` | `705.7` | `60` | `74` | `21` (`37.2%`) | `+53` / `-39` | **`+14` (Net Magnet)** | `<-US (18); ->US (14); <-CN (14)` |
| [United Arab Emirates (`AE`)](../countries/ae-united-arab-emirates.md) | `2,371` | `348.7` | `1` | `13` | `1` (`76.0%`) | `+12` / `-0` | **`+12` (Net Magnet)** | `<-US (4); <-CA (1); <-CN (1)` |
| [Saudi Arabia (`SA`)](../countries/sa-saudi-arabia.md) | `4,635` | `275.9` | `0` | `11` | `0` (`70.0%`) | `+11` / `-0` | **`+11` (Net Magnet)** | `<-US (6); <-JP (2); <-UK (1)` |
| [Denmark (`DK`)](../countries/dk-denmark.md) | `2,574` | `804.4` | `5` | `15` | `4` (`75.6%`) | `+11` / `-1` | **`+10` (Net Magnet)** | `<-US (7); <-ES (1); <-HR (1)` |
| [Taiwan (`TW`)](../countries/tw-taiwan.md) | `7,574` | `631.2` | `17` | `21` | `9` (`56.2%`) | `+12` / `-8` | **`+4` (Net Magnet)** | `->US (4); <-US (4); <-CN (3)` |
| [Sweden (`SE`)](../countries/se-sweden.md) | `4,738` | `831.2` | `12` | `16` | `3` (`36.2%`) | `+13` / `-9` | **`+4` (Net Magnet)** | `<-US (4); ->US (3); <-NL (2)` |
| [Singapore (`SG`)](../countries/sg-singapore.md) | `5,796` | `1525.3` | `36` | `39` | `5` (`19.5%`) | `+34` / `-31` | **`+3` (Net Magnet)** | `->CN (17); <-CN (10); ->US (8)` |
| [Vietnam (`VN`)](../countries/vn-vietnam.md) | `2,913` | `55.2` | `3` | `5` | `0` (`40.0%`) | `+5` / `-3` | **`+2` (Net Magnet)** | `<-US (2); ->US (2); ->NO (1)` |
| [Norway (`NO`)](../countries/no-norway.md) | `2,593` | `864.3` | `6` | `8` | `3` (`58.0%`) | `+5` / `-3` | **`+2` (Net Magnet)** | `<-VN (1); ->US (1); ->SE (1)` |
| [Qatar (`QA`)](../countries/qa-qatar.md) | `520` | `236.4` | `2` | `4` | `1` (`63.3%`) | `+3` / `-1` | **`+2` (Net Magnet)** | `<-US (2); <-AU (1); ->US (1)` |
| [South Korea (`KR`)](../countries/kr-south-korea.md) | `20,857` | `709.4` | `17` | `18` | `5` (`37.1%`) | `+13` / `-12` | **`+1` (Net Magnet)** | `<-US (9); ->US (5); ->CN (5)` |
| [Austria (`AT`)](../countries/at-austria.md) | `3,889` | `810.2` | `15` | `16` | `5` (`41.1%`) | `+11` / `-10` | **`+1` (Net Magnet)** | `->US (6); <-DE (4); <-US (3)` |
| [Finland (`FI`)](../countries/fi-finland.md) | `3,306` | `1140.0` | `14` | `15` | `7` (`54.4%`) | `+8` / `-7` | **`+1` (Net Magnet)** | `<-US (4); ->US (4); ->CA (1)` |
| [Luxembourg (`LU`)](../countries/lu-luxembourg.md) | `536` | `1488.9` | `1` | `2` | `0` (`56.0%`) | `+2` / `-1` | **`+1` (Net Magnet)** | `->KZ (1); <-AR (1); <-IR (1)` |
| [Indonesia (`ID`)](../countries/id-indonesia.md) | `10,893` | `73.1` | `0` | `0` | `0` (`70.0%`) | `+0` / `-0` | `0` (Balanced) | `Balanced / domestic cohort` |
| [Ukraine (`UA`)](../countries/ua-ukraine.md) | `4,164` | `263.5` | `0` | `0` | `0` (`70.0%`) | `+0` / `-0` | `0` (Balanced) | `Balanced / domestic cohort` |
| [Egypt (`EG`)](../countries/eg-egypt.md) | `2,964` | `91.2` | `3` | `3` | `0` (`40.0%`) | `+3` / `-3` | `0` (Balanced) | `<-CA (1); <-JP (1); ->AE (1)` |
| [Thailand (`TH`)](../countries/th-thailand.md) | `2,643` | `65.7` | `0` | `0` | `0` (`70.0%`) | `+0` / `-0` | `0` (Balanced) | `Balanced / domestic cohort` |
| [Colombia (`CO`)](../countries/co-colombia.md) | `1,344` | `51.3` | `1` | `1` | `0` (`56.0%`) | `+1` / `-1` | `0` (Balanced) | `->US (1); <-FR (1)` |
| [Philippines (`PH`)](../countries/ph-philippines.md) | `956` | `18.7` | `0` | `0` | `0` (`70.0%`) | `+0` / `-0` | `0` (Balanced) | `Balanced / domestic cohort` |
| [Estonia (`EE`)](../countries/ee-estonia.md) | `412` | `556.8` | `0` | `0` | `0` (`70.0%`) | `+0` / `-0` | `0` (Balanced) | `Balanced / domestic cohort` |
| [Kenya (`KE`)](../countries/ke-kenya.md) | `208` | `8.2` | `0` | `0` | `0` (`70.0%`) | `+0` / `-0` | `0` (Balanced) | `Balanced / domestic cohort` |
| [Mexico (`MX`)](../countries/mx-mexico.md) | `3,834` | `62.3` | `2` | `1` | `0` (`46.7%`) | `+1` / `-2` | **`-1` (Net Drain)** | `->US (1); <-FR (1); ->CL (1)` |
| [Nigeria (`NG`)](../countries/ng-nigeria.md) | `1,786` | `23.3` | `1` | `0` | `0` (`56.0%`) | `+0` / `-1` | **`-1` (Net Drain)** | `->IT (1)` |
| [Turkey (`TR`)](../countries/tr-turkey.md) | `7,728` | `215.9` | `6` | `4` | `1` (`38.0%`) | `+3` / `-5` | **`-2` (Net Drain)** | `->UK (2); ->US (2); <-JP (1)` |
| [Czechia (`CZ`)](../countries/cz-czechia.md) | `2,989` | `553.5` | `5` | `3` | `1` (`42.2%`) | `+2` / `-4` | **`-2` (Net Drain)** | `->UK (3); <-UK (2); ->US (1)` |
| [Chile (`CL`)](../countries/cl-chile.md) | `945` | `95.5` | `3` | `1` | `0` (`40.0%`) | `+1` / `-3` | **`-2` (Net Drain)** | `->US (1); ->PE (1); <-MX (1)` |
| [Argentina (`AR`)](../countries/ar-argentina.md) | `923` | `42.7` | `3` | `1` | `0` (`40.0%`) | `+1` / `-3` | **`-2` (Net Drain)** | `->ES (1); <-US (1); ->LU (1)` |
| [Romania (`RO`)](../countries/ro-romania.md) | `2,475` | `298.2` | `3` | `0` | `0` (`40.0%`) | `+0` / `-3` | **`-3` (Net Drain)** | `->US (1); ->UK (1); ->SE (1)` |
| [South Africa (`ZA`)](../countries/za-south-africa.md) | `1,155` | `46.6` | `4` | `1` | `0` (`35.0%`) | `+1` / `-4` | **`-3` (Net Drain)** | `->UK (2); ->US (1); ->KW (1)` |
| [Brazil (`BR`)](../countries/br-brazil.md) | `8,621` | `78.7` | `9` | `5` | `2` (`36.9%`) | `+3` / `-7` | **`-4` (Net Drain)** | `->US (4); ->UK (2); <-US (2)` |
| [Poland (`PL`)](../countries/pl-poland.md) | `5,456` | `306.5` | `12` | `8` | `5` (`48.8%`) | `+3` / `-7` | **`-4` (Net Drain)** | `->UK (3); ->US (3); ->MO (1)` |
| [New Zealand (`NZ`)](../countries/nz-new-zealand.md) | `1,290` | `416.1` | `9` | `5` | `3` (`44.6%`) | `+2` / `-6` | **`-4` (Net Drain)** | `->UK (2); ->CA (2); ->US (1)` |
| [Portugal (`PT`)](../countries/pt-portugal.md) | `3,136` | `580.7` | `12` | `7` | `6` (`55.0%`) | `+1` / `-6` | **`-5` (Net Drain)** | `->UK (2); ->US (2); ->CN (1)` |
| [Ireland (`IE`)](../countries/ie-ireland.md) | `1,934` | `690.7` | `6` | `1` | `0` (`28.0%`) | `+1` / `-6` | **`-5` (Net Drain)** | `->US (5); ->CH (1); <-US (1)` |
| [Malaysia (`MY`)](../countries/my-malaysia.md) | `6,367` | `370.2` | `6` | `0` | `0` (`28.0%`) | `+0` / `-6` | **`-6` (Net Drain)** | `->HU (1); ->SG (1); ->VN (1)` |
| [Greece (`GR`)](../countries/gr-greece.md) | `3,421` | `727.9` | `12` | `4` | `2` (`30.0%`) | `+2` / `-10` | **`-8` (Net Drain)** | `->US (6); ->UK (2); ->CN (1)` |
| [Spain (`ES`)](../countries/es-spain.md) | `11,941` | `489.4` | `40` | `29` | `14` (`38.2%`) | `+15` / `-26` | **`-11` (Net Drain)** | `->US (6); <-US (5); ->UK (5)` |
| [Netherlands (`NL`)](../countries/nl-netherlands.md) | `8,603` | `843.4` | `59` | `44` | `29` (`50.5%`) | `+15` / `-30` | **`-15` (Net Drain)** | `->US (12); ->UK (10); <-DE (4)` |
| [Belgium (`BE`)](../countries/be-belgium.md) | `4,607` | `853.1` | `35` | `20` | `16` (`48.2%`) | `+4` / `-19` | **`-15` (Net Drain)** | `->CH (4); ->US (3); ->UK (3)` |
| [Italy (`IT`)](../countries/it-italy.md) | `14,334` | `559.9` | `55` | `37` | `24` (`45.4%`) | `+13` / `-31` | **`-18` (Net Drain)** | `->US (9); ->UK (6); ->CH (4)` |
| [Israel (`IL`)](../countries/il-israel.md) | `2,436` | `529.6` | `52` | `26` | `18` (`37.1%`) | `+8` / `-34` | **`-26` (Net Drain)** | `->US (24); <-US (7); ->UK (4)` |
| [Japan (`JP`)](../countries/jp-japan.md) | `28,543` | `412.5` | `46` | `19` | `12` (`29.6%`) | `+7` / `-34` | **`-27` (Net Drain)** | `->US (14); ->CN (8); <-US (6)` |
| [Canada (`CA`)](../countries/ca-canada.md) | `14,171` | `641.2` | `122` | `89` | `32` (`27.6%`) | `+57` / `-90` | **`-33` (Net Drain)** | `->US (43); <-US (20); ->UK (19)` |
| [India (`IN`)](../countries/in-india.md) | `50,220` | `84.3` | `71` | `26` | `15` (`23.7%`) | `+11` / `-56` | **`-45` (Net Drain)** | `->US (39); <-US (7); ->UK (4)` |
| [France (`FR`)](../countries/fr-france.md) | `18,475` | `584.7` | `115` | `66` | `44` (`39.3%`) | `+22` / `-71` | **`-49` (Net Drain)** | `->US (42); ->UK (13); <-US (8)` |
| [Germany (`DE`)](../countries/de-germany.md) | `31,034` | `692.7` | `184` | `99` | `69` (`38.2%`) | `+30` / `-115` | **`-85` (Net Drain)** | `->US (50); ->UK (16); ->CH (14)` |
| [European Union (EU-27 Bloc) (`EU27`)](../countries/eu27-european-union-eu27.md) | `130,651` | `597.9` | `604` | `394` | `290` (`48.2%`) | `+104` / `-314` | **`-210` (Net Drain)** | `->US (157); ->UK (68); <-US (53)` |

*Raw telemetry CSV: [`../data/telemetry/openalex-research-and-migration.csv`](../data/telemetry/openalex-research-and-migration.csv) · Re-run anytime via `python3 scripts/fetch_openalex_telemetry.py`.*
