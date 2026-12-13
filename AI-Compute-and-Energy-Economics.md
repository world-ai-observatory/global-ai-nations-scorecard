# ⚡ Global AI Compute, Hardware Bandwidth & Energy Economics (`2026–2027`)

[← Back to `Global AI Nations Scorecard` (`README.md`)](README.md) · [🔬 15-Discipline AI Matrix](AI-Disciplines-by-Nation.md) · [📊 Raw 52-Nation Economics CSV](data/telemetry/ai-compute-and-energy-economics.csv) · [⚙️ Reproducible Builder Script](scripts/build_compute_energy_economics.py)

> **📰 Journalist, Energy Analyst & CTO Quick-Cite (`CC BY 4.0` · Primary EIA / Eurostat / IEA / Green500 Telemetry):**
> - **Interactive Web Edition (`dofollow`):** **[https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Compute-and-Energy-Economics.html](https://world-ai-observatory.github.io/global-ai-nations-scorecard/AI-Compute-and-Energy-Economics.html)**
> - **Core Formula:** A `100 MW` IT-load AI datacenter at standard `PUE = 1.25` consumes **`1.095 TWh/year` (`1,095,000 MWh/yr`)**. Multiplying by each nation's verified industrial electricity tariff (`data/telemetry/robotics-trials-energy-macro.csv`) reveals the hard physics advantage separating cheap clean-baseload hubs (`Norway`, `Sweden`, `Canada`, `France`, `China`, `US`) from high-tariff industrial grids (`Germany`, `UK`, `Italy`, `Singapore`).

![AI Compute, Memory Bandwidth, and Energy Economics by Nation showing 100 MW datacenter annual electricity costs across 18 economies alongside hardware dollar per GB per second bandwidth and cloud versus local verified token cost](images/ai-compute-energy-economics-by-nation.png)

---

## 1. Hardware Memory-Bandwidth (`$/GB/s`) & Cloud vs. Local Verified Token Economics

Autoregressive LLM token generation is **memory-bandwidth bound**, not raw FLOP-bound. Tracking hardware cost per `GB/s` of memory bandwidth alongside **cost per 1 million verified output tokens (`Accuracy ÷ $`)** exposes why compact `800M–32B` neuro-symbolic harnesses (`YPipe`) radically outperform brute-force cloud reasoning retries:

| Compute Tier | Representative Hardware / Service | Memory Bandwidth & Capacity | Hardware / Effective Rate | Best Architectural Role |
| :--- | :--- | :--- | :--- | :--- |
| **Everyday CPU Workstation** | Dual-Channel `DDR5-5600` (`64 GB`) | `~90 GB/s` · `64 GB` | `~$13.3 / GB/s` · **`$0.08–$0.25 / 1M` local verified tok** | Sovereign `800M–8B` local models + `22 ms INT8 ONNX GLiNER` + `YPipe Manifold Engine` |
| **Unified-Memory Workstation** | `Apple M4 Max` / `M3 Ultra` (`LPDDR5X`) | `546–819 GB/s` · `128–512 GB` | `~$7.3 / GB/s` · `~65–140 W` silent draw | On-premise `14B–32B` MoE/dense models + local `KnowledgePipes` & `SmartPipes` |
| **Local Workstation GPU** | `NVIDIA RTX 5090` (`GDDR7`) | `1,792 GB/s` · `32 GB VRAM` | `~$1.1 / GB/s` | High-throughput local `32B` inference & batch extraction |
| **Datacenter AI GPU** | `NVIDIA H100` / `B200` (`HBM3e`) | `3,350–8,000 GB/s` · `80–192 GB` | `$5.0–$9.0 / GB/s` · `$2.00–$3.00 / H100-hr` spot | Pretraining, RLVR, physics/biotech simulation, high-concurrency serving |
| **Frontier Cloud Reasoning API** | `GPT` / `Claude Thinking` / `o3` | Opaque multi-tenant cloud | **`$15–$120 / 1M` verified output tok** *(incl. 3× CoT/retry burn)* | Exploratory prototyping (carries cloud retention & Token Stagflation risk) |

---

## 2. Full 52-Nation AI Datacenter Power Cost & Grid Carbon Matrix (Cheapest → Most Expensive)

| Nation (`ISO`) | Industrial Tariff (`¢/kWh`) | Power (`$/MWh`) | `100 MW` AI Datacenter Power (`$M/yr`, `PUE 1.25`) | Low-Carbon Grid (`%`) | Est. `100 MW` CO₂ (`kt/yr`) | `100M` Local 8B Tokens Power Cost (`$`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Qatar** (`QA`) | `3.6¢` | `$36` | **`$39.4M/yr`** | `4.1%` | `578 kt` | `$2.60` |
| **Saudi Arabia** (`SA`) | `4.8¢` | `$48` | **`$52.6M/yr`** | `2.2%` | `589 kt` | `$3.47` |
| **Egypt** (`EG`) | `4.9¢` | `$49` | **`$53.7M/yr`** | `13.0%` | `527 kt` | `$3.54` |
| **United Arab Emirates** (`AE`) | `5.4¢` | `$54` | **`$59.1M/yr`** | `31.7%` | `418 kt` | `$3.90` |
| **Canada** (`CA`) | `6.9¢` | `$69` | **`$75.6M/yr`** | `77.0%` | `156 kt` | `$4.98` |
| **Indonesia** (`ID`) | `7.4¢` | `$74` | **`$81.0M/yr`** | `18.1%` | `497 kt` | `$5.34` |
| **Ukraine** (`UA`) | `7.6¢` | `$76` | **`$83.2M/yr`** | `72.2%` | `183 kt` | `$5.49` |
| **Vietnam** (`VN`) | `7.8¢` | `$78` | **`$85.4M/yr`** | `45.4%` | `338 kt` | `$5.63` |
| **Turkey** (`TR`) | `8.1¢` | `$81` | **`$88.7M/yr`** | `43.3%` | `352 kt` | `$5.85` |
| **United States** (`US`) | `8.3¢` | `$83` | **`$90.9M/yr`** | `43.0%` | `353 kt` | `$5.99` |
| **China** (`CN`) | `8.8¢` | `$88` | **`$96.4M/yr`** | `41.7%` | `360 kt` | `$6.35` |
| **Argentina** (`AR`) | `9.4¢` | `$94` | **`$102.9M/yr`** | `41.6%` | `361 kt` | `$6.79` |
| **India** (`IN`) | `9.6¢` | `$96` | **`$105.1M/yr`** | `26.7%` | `447 kt` | `$6.93` |
| **Malaysia** (`MY`) | `9.8¢` | `$98` | **`$107.3M/yr`** | `20.7%` | `482 kt` | `$7.08` |
| **South Africa** (`ZA`) | `9.9¢` | `$99` | **`$108.4M/yr`** | `17.8%` | `499 kt` | `$7.15` |
| **New Zealand** (`NZ`) | `11.4¢` | `$114` | **`$124.8M/yr`** | `88.5%` | `89 kt` | `$8.23` |
| **Finland** (`FI`) | `11.5¢` | `$115` | **`$125.9M/yr`** | `96.3%` | `44 kt` | `$8.30` |
| **Thailand** (`TH`) | `11.5¢` | `$115` | **`$125.9M/yr`** | `16.6%` | `506 kt` | `$8.30` |
| **Taiwan** (`TW`) | `11.6¢` | `$116` | **`$127.0M/yr`** | `13.4%` | `524 kt` | `$8.38` |
| **Brazil** (`BR`) | `11.8¢` | `$118` | **`$129.2M/yr`** | `88.7%` | `88 kt` | `$8.52` |
| **Nigeria** (`NG`) | `11.9¢` | `$119` | **`$130.3M/yr`** | `31.3%` | `420 kt` | `$8.59` |
| **Chile** (`CL`) | `12.1¢` | `$121` | **`$132.5M/yr`** | `66.4%` | `217 kt` | `$8.74` |
| **South Korea** (`KR`) | `12.4¢` | `$124` | **`$135.8M/yr`** | `40.0%` | `370 kt` | `$8.95` |
| **Mexico** (`MX`) | `12.6¢` | `$126` | **`$138.0M/yr`** | `25.9%` | `452 kt` | `$9.10` |
| **Israel** (`IL`) | `12.8¢` | `$128` | **`$140.2M/yr`** | `16.9%` | `504 kt` | `$9.24` |
| **Australia** (`AU`) | `13.2¢` | `$132` | **`$144.5M/yr`** | `38.6%` | `378 kt` | `$9.53` |
| **Kenya** (`KE`) | `13.8¢` | `$138` | **`$151.1M/yr`** | `90.0%` | `80 kt` | `$9.96` |
| **Luxembourg** (`LU`) | `14.2¢` | `$142` | **`$155.5M/yr`** | `91.6%` | `71 kt` | `$10.25` |
| **Sweden** (`SE`) | `14.3¢` | `$143` | **`$156.6M/yr`** | `98.8%` | `28 kt` | `$10.32` |
| **Colombia** (`CO`) | `14.4¢` | `$144` | **`$157.7M/yr`** | `77.0%` | `156 kt` | `$10.40` |
| **Norway** (`NO`) | `14.8¢` | `$148` | **`$162.1M/yr`** | `99.0%` | `27 kt` | `$10.69` |
| **Portugal** (`PT`) | `14.9¢` | `$149` | **`$163.2M/yr`** | `81.0%` | `132 kt` | `$10.76` |
| **Spain** (`ES`) | `15.3¢` | `$153` | **`$167.5M/yr`** | `74.6%` | `170 kt` | `$11.05` |
| **France** (`FR`) | `15.9¢` | `$159` | **`$174.1M/yr`** | `94.9%` | `52 kt` | `$11.48` |
| **Philippines** (`PH`) | `16.8¢` | `$168` | **`$184.0M/yr`** | `23.3%` | `468 kt` | `$12.13` |
| **Denmark** (`DK`) | `17.1¢` | `$171` | **`$187.2M/yr`** | `91.2%` | `73 kt` | `$12.35` |
| **Estonia** (`EE`) | `17.3¢` | `$173` | **`$189.4M/yr`** | `59.6%` | `256 kt` | `$12.49` |
| **Singapore** (`SG`) | `17.4¢` | `$174` | **`$190.5M/yr`** | `5.5%` | `570 kt` | `$12.56` |
| **Japan** (`JP`) | `17.9¢` | `$179` | **`$196.0M/yr`** | `32.7%` | `413 kt` | `$12.92` |
| **Greece** (`GR`) | `18.4¢` | `$184` | **`$201.5M/yr`** | `49.7%` | `314 kt` | `$13.28` |
| **Switzerland** (`CH`) | `18.5¢` | `$185` | **`$202.6M/yr`** | `97.7%` | `35 kt` | `$13.36` |
| **Czechia** (`CZ`) | `19.1¢` | `$191` | **`$209.1M/yr`** | `59.2%` | `258 kt` | `$13.79` |
| **United Kingdom** (`UK`) | `19.6¢` | `$196` | **`$214.6M/yr`** | `64.4%` | `229 kt` | `$14.15` |
| **European Union (EU-27 Bloc)** (`EU27`) | `20.1¢` | `$201` | **`$220.1M/yr`** | `71.1%` | `189 kt` | `$14.51` |
| **Belgium** (`BE`) | `20.9¢` | `$209` | **`$228.9M/yr`** | `72.0%` | `184 kt` | `$15.09` |
| **Austria** (`AT`) | `21.9¢` | `$219` | **`$239.8M/yr`** | `83.6%` | `117 kt` | `$15.81` |
| **Romania** (`RO`) | `22.5¢` | `$225` | **`$246.4M/yr`** | `67.5%` | `210 kt` | `$16.25` |
| **Germany** (`DE`) | `23.2¢` | `$232` | **`$254.0M/yr`** | `59.1%` | `260 kt` | `$16.75` |
| **Netherlands** (`NL`) | `23.8¢` | `$238` | **`$260.6M/yr`** | `54.2%` | `288 kt` | `$17.18` |
| **Italy** (`IT`) | `24.0¢` | `$240` | **`$262.8M/yr`** | `48.8%` | `319 kt` | `$17.33` |
| **Poland** (`PL`) | `24.1¢` | `$241` | **`$263.9M/yr`** | `31.5%` | `419 kt` | `$17.40` |
| **Ireland** (`IE`) | `26.8¢` | `$268` | **`$293.5M/yr`** | `48.1%` | `323 kt` | `$19.35` |
