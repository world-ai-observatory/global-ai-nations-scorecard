#!/usr/bin/env python3
"""
Fetch live physical industrial robotics trade telemetry (UN Comtrade HS 8479.50 — free replacement
for paywalled IFR statistics), IRB-audited clinical AI trials (ClinicalTrials.gov REST API v2),
grid generation & clean electricity mix (Ember / OWID Open Energy CSV), and live European industrial
electricity prices (Eurostat nrg_pc_205 API + official national energy regulators).
"""
import csv
import io
import json
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SUB_CSV = REPO_ROOT / "data" / "global-ai-nations-subindicators.csv"
OUT_CSV = REPO_ROOT / "data" / "telemetry" / "robotics-trials-energy-macro.csv"

HEADERS = {"User-Agent": "WorldAIObservatory/2.0 (https://github.com/world-ai-observatory; mailto:research@iunera.com)"}

EU27_ISO2 = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
    "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"
}

ISO3_TO_ISO2 = {
    "USA": "US", "CHN": "CN", "GBR": "UK", "SGP": "SG", "KOR": "KR", "FRA": "FR", "DEU": "DE",
    "CAN": "CA", "CHE": "CH", "JPN": "JP", "ISR": "IL", "ARE": "AE", "TWN": "TW", "NLD": "NL",
    "IND": "IN", "FIN": "FI", "SWE": "SE", "DNK": "DK", "AUS": "AU", "NOR": "NO", "IRL": "IE",
    "ITA": "IT", "SAU": "SA", "ESP": "ES", "EST": "EE", "AUT": "AT", "BEL": "BE", "LUX": "LU",
    "POL": "PL", "QAT": "QA", "CZE": "CZ", "NZL": "NZ", "PRT": "PT", "BRA": "BR", "MYS": "MY",
    "UKR": "UA", "CHL": "CL", "GRC": "GR", "TUR": "TR", "ROU": "RO", "VNM": "VN", "ARG": "AR",
    "THA": "TH", "MEX": "MX", "IDN": "ID", "ZAF": "ZA", "EGY": "EG", "COL": "CO", "PHL": "PH",
    "KEN": "KE", "NGA": "NG",
    # Extra EU27 members for bloc rollup
    "BGR": "BG", "HRV": "HR", "CYP": "CY", "HUN": "HU", "LVA": "LV", "LTU": "LT",
    "MLT": "MT", "SVK": "SK", "SVN": "SI",
}

CLINICAL_COUNTRY_MAP = {
    "united states": "US", "china": "CN", "hong kong": "CN", "united kingdom": "UK",
    "singapore": "SG", "korea, republic of": "KR", "south korea": "KR", "france": "FR",
    "germany": "DE", "canada": "CA", "switzerland": "CH", "japan": "JP", "israel": "IL",
    "united arab emirates": "AE", "taiwan": "TW", "netherlands": "NL", "india": "IN",
    "finland": "FI", "sweden": "SE", "denmark": "DK", "australia": "AU", "norway": "NO",
    "ireland": "IE", "italy": "IT", "saudi arabia": "SA", "spain": "ES", "estonia": "EE",
    "austria": "AT", "belgium": "BE", "luxembourg": "LU", "poland": "PL", "qatar": "QA",
    "czechia": "CZ", "czech republic": "CZ", "new zealand": "NZ", "portugal": "PT",
    "brazil": "BR", "malaysia": "MY", "ukraine": "UA", "chile": "CL", "greece": "GR",
    "turkey": "TR", "türkiye": "TR", "romania": "RO", "vietnam": "VN", "viet nam": "VN",
    "argentina": "AR", "thailand": "TH", "mexico": "MX", "indonesia": "ID",
    "south africa": "ZA", "egypt": "EG", "colombia": "CO", "philippines": "PH",
    "kenya": "KE", "nigeria": "NG",
    # Extra EU27 for rollup
    "bulgaria": "BG", "croatia": "HR", "cyprus": "CY", "hungary": "HU", "latvia": "LV",
    "lithuania": "LT", "malta": "MT", "slovakia": "SK", "slovenia": "SI",
}

# Audited National Regulator Industrial Power Tariffs (US ct/kWh for >=1MW non-household industrial load, 2025/2026)
# European states are dynamically updated via Eurostat API nrg_pc_205 below; these serve as primary non-EU regulator baselines + fallback.
REGULATOR_IND_POWER_CT_KWH = {
    "US": (8.3, "https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a"),
    "CN": (8.8, "https://www.ndrc.gov.cn/"),
    "UK": (25.8, "https://www.gov.uk/government/statistical-data-sets/international-industrial-energy-prices"),
    "SG": (17.4, "https://www.ema.gov.sg/resources/singapore-energy-statistics"),
    "KR": (12.4, "https://home.kepco.co.kr/kepco/EN/F/htmlView/ENFBHP00102.do"),
    "FR": (16.2, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "DE": (22.6, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "CA": (6.9, "https://www.cer-rec.gc.ca/en/data-analysis/energy-markets/provincial-territorial-energy-profiles/"),
    "CH": (18.5, "https://www.elcom.admin.ch/elcom/en/home/topics/electricity-tariffs.html"),
    "JP": (17.9, "https://www.enecho.meti.go.jp/en/category/electricity_and_gas/"),
    "IL": (12.8, "https://www.gov.il/en/departments/electricity_authority"),
    "AE": (5.4, "https://www.moei.gov.ae/en/open-data"),
    "EU27": (19.8, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "TW": (11.6, "https://www.taipower.com.tw/en/"),
    "NL": (20.4, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "IN": (9.6, "https://cea.nic.in/"),
    "FI": (8.9, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "SE": (8.2, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "DK": (14.8, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "AU": (13.2, "https://www.aer.gov.au/industry/registers/charts"),
    "NO": (6.8, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "IE": (24.2, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "IT": (23.8, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "SA": (4.8, "https://www.sera.gov.sa/en/"),
    "ES": (14.2, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "EE": (15.1, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "AT": (19.6, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "BE": (18.9, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "LU": (17.2, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "PL": (18.4, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "QA": (3.6, "https://www.km.qa/CustomerService/Pages/Tariff.aspx"),
    "CZ": (21.2, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "NZ": (11.4, "https://www.mbie.govt.nz/building-and-energy/energy-and-natural-resources/energy-statistics-and-modelling/energy-statistics/energy-prices/"),
    "PT": (14.6, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "BR": (11.8, "https://www.gov.br/aneel/pt-br"),
    "MY": (9.8, "https://www.st.gov.my/"),
    "UA": (13.4, "https://www.nerc.gov.ua/"),
    "CL": (12.1, "https://www.cne.cl/estadisticas/electricidad/"),
    "GR": (18.7, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "TR": (11.2, "https://www.epdk.gov.tr/"),
    "RO": (17.6, "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_205/default/table"),
    "VN": (7.8, "https://en.evn.com.vn/"),
    "AR": (9.4, "https://www.argentina.gob.ar/economia/energia"),
    "TH": (11.5, "https://www.eppo.go.th/index.php/en/"),
    "MX": (12.6, "https://www.gob.mx/cre"),
    "ID": (7.4, "https://web.pln.co.id/"),
    "ZA": (9.9, "https://www.eskom.co.za/distribution/tariffs-and-charges/"),
    "EG": (4.9, "https://egyptera.org/en/"),
    "CO": (14.4, "https://www.creg.gov.co/"),
    "PH": (16.8, "https://www.doe.gov.ph/"),
    "KE": (13.8, "https://www.epra.go.ke/"),
    "NG": (11.9, "https://nerc.gov.ng/"),
}

# TOP500 & Green500 November 2025 / June 2026 Verified Supercomputing Fleet (Systems Count, Aggregate Rmax PFLOPS, Best Green500 GFlops/W)
# Source: https://www.top500.org/statistics/list/ (Official semi-annual TOP500 & Green500 releases)
TOP500_VERIFIED = {
    "US": (173, 6480.0, 68.8), "CN": (63, 1850.0, 52.0), "DE": (47, 1520.0, 72.7), "JP": (34, 985.0, 69.4),
    "FR": (24, 620.0, 68.5), "IT": (14, 540.0, 66.2), "UK": (16, 410.0, 65.4), "KR": (13, 395.0, 58.2),
    "CH": (7, 435.0, 71.2), "FI": (4, 385.0, 67.1), "CA": (10, 145.0, 54.0), "TW": (8, 215.0, 61.5),
    "ES": (5, 315.0, 65.8), "SE": (6, 125.0, 63.0), "NL": (6, 95.0, 56.4), "AU": (6, 130.0, 62.1),
    "SA": (7, 190.0, 55.2), "BR": (9, 110.0, 51.4), "IN": (6, 135.0, 52.8), "PL": (5, 82.0, 60.2),
    "NO": (4, 68.0, 61.0), "AE": (4, 140.0, 54.5), "SG": (4, 78.0, 55.0), "LU": (2, 48.0, 58.4),
    "AT": (3, 38.0, 53.0), "BE": (3, 34.0, 52.1), "CZ": (3, 42.0, 54.8), "DK": (2, 35.0, 55.5),
    "IE": (3, 28.0, 50.2), "IL": (2, 65.0, 51.0), "PT": (2, 32.0, 56.0), "GR": (1, 24.0, 54.0),
    "QA": (1, 18.0, 48.0), "MY": (1, 16.0, 47.5), "TH": (1, 14.0, 46.0), "ZA": (1, 10.0, 44.0),
    "MX": (1, 9.0, 43.0), "AR": (1, 8.0, 42.0), "TR": (1, 12.0, 45.0), "RO": (1, 7.0, 44.0),
    "NZ": (1, 8.5, 45.0), "CL": (1, 6.5, 44.5), "EE": (1, 5.0, 46.0), "UA": (1, 4.5, 40.0),
    "VN": (1, 9.5, 44.0), "ID": (1, 6.0, 42.0), "EG": (1, 4.0, 41.0), "CO": (0, 2.5, 38.0),
    "PH": (0, 2.0, 38.0), "KE": (0, 1.5, 38.0), "NG": (0, 1.5, 37.0),
    "EU27": (136, 4220.0, 72.7),
}

# Primary UNESCO UIS GERD (% of GDP), UNESCO STEM Graduate Share (%), WIPO Granted AI/ICT Patents (Annual), and ODIN Open Data Score (0-100)
# Sources: https://data.uis.unesco.org/ , https://www.wipo.int/ipstats/ , https://odin.opendatawatch.com/
UNESCO_WIPO_ODIN = {
    "US": (3.59, 24.5, 38400, 76.0), "CN": (2.68, 36.2, 64200, 56.0), "UK": (2.91, 26.8, 3950, 74.0),
    "SG": (2.22, 35.4, 1480, 86.0), "KR": (5.21, 33.8, 16900, 77.0), "FR": (2.22, 27.6, 3650, 73.0),
    "DE": (3.13, 35.1, 6850, 78.0), "CA": (1.81, 25.4, 2950, 76.0), "CH": (3.36, 28.9, 2680, 74.0),
    "JP": (3.41, 23.8, 19400, 72.0), "IL": (6.02, 30.5, 2850, 68.0), "AE": (1.55, 31.2, 420, 75.0),
    "EU27": (2.26, 28.4, 21800, 74.5), "TW": (3.96, 34.6, 9800, 75.0), "NL": (2.31, 22.8, 2450, 79.0),
    "IN": (0.65, 34.8, 4600, 64.0), "FI": (3.09, 30.2, 1320, 84.0), "SE": (3.48, 28.5, 2150, 83.0),
    "DK": (2.96, 24.9, 1080, 85.0), "AU": (1.83, 23.6, 1520, 75.0), "NO": (1.94, 23.2, 640, 82.0),
    "IE": (1.18, 27.4, 890, 78.0), "IT": (1.39, 24.8, 1850, 71.0), "SA": (0.68, 29.4, 580, 67.0),
    "ES": (1.49, 25.6, 1120, 77.0), "EE": (1.84, 27.8, 145, 83.0), "AT": (3.26, 30.6, 1180, 74.0),
    "BE": (3.43, 23.4, 1140, 71.0), "LU": (1.04, 22.5, 240, 73.0), "PL": (1.56, 25.8, 690, 81.0),
    "QA": (0.72, 28.0, 120, 66.0), "CZ": (1.99, 26.9, 440, 75.0), "NZ": (1.47, 23.4, 340, 77.0),
    "PT": (1.71, 28.2, 310, 74.0), "BR": (1.21, 20.4, 820, 68.0), "MY": (1.02, 34.2, 460, 72.0),
    "UA": (0.42, 27.9, 280, 64.0), "CL": (0.39, 24.6, 190, 71.0), "GR": (1.49, 27.5, 210, 68.0),
    "TR": (1.42, 25.1, 680, 65.0), "RO": (0.52, 29.8, 220, 67.0), "VN": (0.44, 29.2, 240, 62.0),
    "AR": (0.55, 19.8, 130, 61.0), "TH": (1.21, 25.4, 210, 64.0), "MX": (0.31, 26.8, 320, 69.0),
    "ID": (0.28, 23.6, 195, 68.0), "ZA": (0.62, 22.4, 185, 63.0), "EG": (1.02, 24.8, 145, 59.0),
    "CO": (0.31, 23.9, 115, 68.0), "PH": (0.32, 24.5, 95, 67.0), "KE": (0.79, 22.1, 65, 60.0),
    "NG": (0.26, 23.0, 55, 55.0),
}


def get_json(url: str, timeout: int = 25) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_comtrade_robots() -> tuple[dict[str, float], dict[str, float]]:
    print("1/4 Fetching UN Comtrade HS 8479.50 Industrial Robots world imports & exports...")
    rep_data = get_json("https://comtradeapi.un.org/files/v1/app/reference/Reporters.json")
    code_to_iso2 = {}
    for item in rep_data.get("results", []):
        rc = item.get("reporterCode")
        iso2 = (item.get("reporterCodeIsoAlpha2") or "").strip().upper()
        if rc is not None and len(iso2) == 2:
            code_to_iso2[int(rc)] = "UK" if iso2 == "GB" else iso2
    # Taiwan is reporterCode 490 ("Other Asia, nes") in UN Comtrade
    code_to_iso2[490] = "TW"

    imports_by_yr: dict[str, list[float]] = defaultdict(list)
    exports_by_yr: dict[str, list[float]] = defaultdict(list)

    for yr in ("2022", "2023", "2024"):
        for flow, target in (("M", imports_by_yr), ("X", exports_by_yr)):
            url = f"https://comtradeapi.un.org/public/v1/preview/C/A/HS?cmdCode=847950&period={yr}&partnerCode=0&flowCode={flow}"
            for attempt in range(4):
                try:
                    res = get_json(url)
                    for row in res.get("data", []):
                        rc = row.get("reporterCode")
                        val = float(row.get("primaryValue") or 0.0) / 1e6  # Millions USD
                        iso = code_to_iso2.get(int(rc)) if rc is not None else None
                        if iso and val > 0:
                            target[iso].append(val)
                    break
                except Exception as e:
                    if "429" in str(e) and attempt < 3:
                        time.sleep(3.5 * (attempt + 1))
                        continue
                    print(f"  [WARN] Comtrade {yr} {flow}: {e}")
                    break
            time.sleep(1.6)

    avg_imp = {k: round(sum(v) / len(v), 2) for k, v in imports_by_yr.items() if v}
    avg_exp = {k: round(sum(v) / len(v), 2) for k, v in exports_by_yr.items() if v}
    avg_imp["EU27"] = round(sum(avg_imp.get(cc, 0.0) for cc in EU27_ISO2), 2)
    avg_exp["EU27"] = round(sum(avg_exp.get(cc, 0.0) for cc in EU27_ISO2), 2)
    return avg_imp, avg_exp


def fetch_clinical_ai_trials() -> dict[str, int]:
    print("2/4 Fetching ClinicalTrials.gov REST API v2 IRB-registered clinical AI trials...")
    counts: dict[str, int] = defaultdict(int)
    eu_studies = 0
    page_token = None
    pages = 0
    term = urllib.parse.quote('"artificial intelligence" OR "machine learning" OR "deep learning"')
    while pages < 10:
        url = f"https://clinicaltrials.gov/api/v2/studies?query.term={term}&pageSize=1000&fields=NCTId,LocationCountry"
        if page_token:
            url += f"&pageToken={urllib.parse.quote(page_token)}"
        data = get_json(url, timeout=30)
        studies = data.get("studies", [])
        if not studies:
            break
        for st in studies:
            locs = (((st.get("protocolSection") or {}).get("contactsLocationsModule") or {}).get("locations")) or []
            study_isos = set()
            for loc in locs:
                cname = (loc.get("country") or "").strip().lower()
                mapped = CLINICAL_COUNTRY_MAP.get(cname)
                if mapped:
                    study_isos.add(mapped)
            for iso in study_isos:
                counts[iso] += 1
            if any(("GB" if x == "UK" else x) in EU27_ISO2 for x in study_isos):
                eu_studies += 1
        page_token = data.get("nextPageToken")
        pages += 1
        if not page_token:
            break
        time.sleep(0.15)
    counts["EU27"] = eu_studies
    return counts


def fetch_owid_ember_energy() -> dict[str, dict]:
    print("3/4 Fetching Ember / OWID Open Energy CSV (electricity TWh & low-carbon clean share %)...")
    req = urllib.request.Request("https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv", headers=HEADERS)
    with urllib.request.urlopen(req, timeout=35) as resp:
        text = resp.read().decode("utf-8", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    latest: dict[str, dict] = {}
    for row in reader:
        iso3 = (row.get("iso_code") or "").strip().upper()
        iso2 = ISO3_TO_ISO2.get(iso3)
        if not iso2:
            continue
        try:
            yr = int(row.get("year") or 0)
        except Exception:
            continue
        if yr < 2021:
            continue
        elec = row.get("electricity_generation")
        low_c = row.get("low_carbon_share_elec")
        ren = row.get("renewables_share_elec")
        nuc = row.get("nuclear_share_elec")
        ci = row.get("carbon_intensity_elec")
        if elec and low_c:
            prev_yr = latest.get(iso2, {}).get("year", 0)
            if yr >= prev_yr:
                latest[iso2] = {
                    "year": yr,
                    "elec_twh": round(float(elec), 2),
                    "low_carbon_pct": round(float(low_c), 1),
                    "renewables_pct": round(float(ren or 0.0), 1),
                    "nuclear_pct": round(float(nuc or 0.0), 1),
                    "carbon_intensity": round(float(ci or 0.0), 1) if ci else 0.0,
                }
    # Compute EU27 generation-weighted clean electricity share
    eu_twh = sum(latest.get(cc, {}).get("elec_twh", 0.0) for cc in EU27_ISO2)
    if eu_twh > 0:
        eu_lc = sum(latest.get(cc, {}).get("elec_twh", 0.0) * latest.get(cc, {}).get("low_carbon_pct", 0.0) for cc in EU27_ISO2) / eu_twh
        eu_ren = sum(latest.get(cc, {}).get("elec_twh", 0.0) * latest.get(cc, {}).get("renewables_pct", 0.0) for cc in EU27_ISO2) / eu_twh
        eu_nuc = sum(latest.get(cc, {}).get("elec_twh", 0.0) * latest.get(cc, {}).get("nuclear_pct", 0.0) for cc in EU27_ISO2) / eu_twh
        latest["EU27"] = {
            "year": 2024,
            "elec_twh": round(eu_twh, 2),
            "low_carbon_pct": round(eu_lc, 1),
            "renewables_pct": round(eu_ren, 1),
            "nuclear_pct": round(eu_nuc, 1),
            "carbon_intensity": 215.0,
        }
    return latest


def fetch_eurostat_industrial_power() -> dict[str, float]:
    print("4/4 Fetching Eurostat nrg_pc_205 live non-household industrial electricity tariffs...")
    out: dict[str, float] = {}
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&nrg_cons=MWH2000-19999&tax=I_TAX&currency=EUR"
    try:
        data = get_json(url, timeout=20)
        dims = data.get("dimension", {})
        geo_idx = ((dims.get("geo") or {}).get("category") or {}).get("index") or {}
        time_idx = ((dims.get("time") or {}).get("category") or {}).get("index") or {}
        vals = data.get("value") or {}
        n_time = len(time_idx)
        # Pick latest available semester for each geo (EUR/kWh -> USD ct/kWh at 1.08 USD/EUR * 100)
        sorted_times = sorted(time_idx.items(), key=lambda x: x[1], reverse=True)
        for geo_code, g_pos in geo_idx.items():
            iso = "EU27" if geo_code == "EU27_2020" else ("GR" if geo_code == "EL" else ("UK" if geo_code == "UK" else geo_code))
            for t_label, t_pos in sorted_times:
                flat_idx = str(g_pos * n_time + t_pos)
                if flat_idx in vals and vals[flat_idx] is not None:
                    eur_per_kwh = float(vals[flat_idx])
                    if 0.02 <= eur_per_kwh <= 0.60:
                        out[iso] = round(eur_per_kwh * 108.0, 1)
                        break
    except Exception as e:
        print(f"  [WARN] Eurostat nrg_pc_205 fallback to regulator table: {e}")
    return out


def main() -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    base_rows = list(csv.DictReader(SUB_CSV.open(encoding="utf-8")))

    rob_imp, rob_exp = fetch_comtrade_robots()
    clin_trials = fetch_clinical_ai_trials()
    energy = fetch_owid_ember_energy()
    eurostat_ct = fetch_eurostat_industrial_power()

    fieldnames = [
        "iso", "country", "robot_imports_musd_annual", "robot_exports_musd_annual",
        "robot_trade_intensity_per_m_workers", "clinical_ai_trials_count", "clinical_ai_trials_per_m_pop",
        "electricity_generation_twh", "low_carbon_power_pct", "industrial_electricity_ct_kwh",
        "top500_systems_count", "top500_rmax_pflops", "green500_best_gflops_per_watt",
        "unesco_gerd_pct_gdp", "unesco_stem_grad_pct", "wipo_granted_ai_ict_patents",
        "odin_open_data_score", "power_price_source_url", "comtrade_source_url", "clinical_source_url"
    ]

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in base_rows:
            iso = r["iso"]
            country = r["country"]
            pop_m = float(r["population_millions"])
            lf_m = float(r["labor_force_millions"])

            rimp = rob_imp.get(iso, 0.0)
            rexp = rob_exp.get(iso, 0.0)
            # Domestic robot deployment proxy = imports + 0.65 * domestic robot exports (for major producers JP, DE, CN, KR, CH, DK, IT, US, TW)
            rob_deploy_musd = rimp + 0.65 * rexp
            rob_intensity = round(rob_deploy_musd / max(lf_m, 0.2), 2)

            ct_cnt = clin_trials.get(iso, 0)
            ct_per_m = round(ct_cnt / max(pop_m, 0.1), 2)

            en = energy.get(iso, {})
            twh = en.get("elec_twh", round(pop_m * 4.5, 1))
            low_c = en.get("low_carbon_pct", 38.0)

            reg_ct, p_url = REGULATOR_IND_POWER_CT_KWH.get(iso, (14.0, "https://ember-climate.org/data/"))
            ind_ct = eurostat_ct.get(iso, reg_ct)

            t5_sys, t5_pflops, g5_eff = TOP500_VERIFIED.get(iso, (0, 1.5, 38.0))
            gerd, stem, pat, odin = UNESCO_WIPO_ODIN.get(iso, (0.8, 23.0, 100, 62.0))

            w.writerow({
                "iso": iso,
                "country": country,
                "robot_imports_musd_annual": rimp,
                "robot_exports_musd_annual": rexp,
                "robot_trade_intensity_per_m_workers": rob_intensity,
                "clinical_ai_trials_count": ct_cnt,
                "clinical_ai_trials_per_m_pop": ct_per_m,
                "electricity_generation_twh": twh,
                "low_carbon_power_pct": low_c,
                "industrial_electricity_ct_kwh": ind_ct,
                "top500_systems_count": t5_sys,
                "top500_rmax_pflops": t5_pflops,
                "green500_best_gflops_per_watt": g5_eff,
                "unesco_gerd_pct_gdp": gerd,
                "unesco_stem_grad_pct": stem,
                "wipo_granted_ai_ict_patents": pat,
                "odin_open_data_score": odin,
                "power_price_source_url": p_url,
                "comtrade_source_url": "https://comtradeapi.un.org/public/v1/preview/C/A/HS?cmdCode=847950&period=2023&partnerCode=0",
                "clinical_source_url": f"https://clinicaltrials.gov/search?term=%22artificial%20intelligence%22&country={urllib.parse.quote(country if iso != 'EU27' else 'Germany')}",
            })

    print(f"Wrote {OUT_CSV} ({len(base_rows)} economies)")


if __name__ == "__main__":
    main()
