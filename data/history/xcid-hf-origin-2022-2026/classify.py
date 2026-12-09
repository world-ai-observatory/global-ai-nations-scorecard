#!/usr/bin/env python3
"""Classify per-repo downloads by ORIGIN country of the model.
Priority: (1) first-party org mapping -> org country.
          (2) else detect model family in repo name -> family country.
          (3) else Unknown.
Reads res_repo_{year}.json, writes repo_classified.csv + cat_year_origin.json."""
import csv, json, re
from collections import defaultdict

YEARS=[2022,2023,2024,2025,2026]

# ---- first-party org -> country (org IS the publisher) ----
ORG={}
def add(cat,*orgs):
    for o in orgs: ORG[o.lower()]=cat
add("China","Qwen","Alibaba-NLP","alibaba-pai","Tongyi-MAI","Alibaba","thenlper","BAAI","deepseek-ai",
    "zai-org","OpenGVLab","hfl","hustvl","openbmb","OpenBMB","moonshotai","MiniMaxAI","internlm","Skywork",
    "tencent","TencentARC","baidu","PaddlePaddle","ByteDance","ByteDance-Seed","bytedance-research","huawei-noah",
    "Wan-AI","stepfun-ai","XiaomiMiMo","meituan-longcat","inclusionAI","IndexTeam","FreedomIntelligence",
    "Shakker-Labs","Kwai-Kolors","fishaudio","m-a-p","nunchaku-ai","HiDream-ai","THUDM","Skywork","01-ai")
add("US","openai","openai-community","google","google-bert","google-t5","facebook","FacebookAI","meta-llama",
    "microsoft","amazon","autogluon","nvidia","Salesforce","MIT","nomic-ai","allenai","EleutherAI","NousResearch",
    "RedHatAI","ibm-granite","Intel","Supabase","answerdotai","HuggingFaceTB","HuggingFaceH4","HuggingFaceFW",
    "huggingface","Falconsai","runwayml","apple","cerebras","xai-org","perplexity-ai","togethercomputer","LiquidAI",
    "arcee-ai","moondream","sesame","fal","cisco-ai","bigcode","databricks","Zyphra","Anthropic","patrickjohncyh",
    "argmaxinc","laion","suno","distilbert")
add("EU","mistralai","pyannote","Systran","Helsinki-NLP","deepset","jinaai","mixedbread-ai","dbmdz","MoritzLaurer",
    "black-forest-labs","CompVis","stabilityai","coqui","bigscience","ProsusAI","cardiffnlp","CIDAS","speechbrain",
    "kandinsky-community")
# community / quantizer / individual orgs => DO NOT trust org, classify by family
COMMUNITY={x.lower() for x in ["sentence-transformers","cross-encoder","unsloth","unslothai","TheBloke","bartowski",
    "mradermacher","MaziyarPanahi","Xenova","lmstudio-community","mlx-community","ggml-org","Thireus","mrm8488",
    "dima806","jonatasgrosman","prajjwal1","sshleifer","hf-internal-testing","trl-internal-testing","colbert-ir",
    "nesaorg","QuantFactory","second-state","tensorblock","DevQuasar","gaianet","featherless-ai","ModelCloud",
    "RichardErkhov","cgus","legraphista","city96","calcuis","Comfy-Org"]}

# ---- model-family keyword -> country (checked on full lowercased repo name) ----
# order: most specific first; first match wins
FAMILY=[
 # China
 ("China",["qwen","qwq","qvq","deepseek","janus","chatglm","glm-4","glm4","glm-z","codegeex","cogvlm","cogvideo",
   "cogview","internlm","internvl","intern-","minicpm","baichuan","minimax","kimi","moonshot","yi-1.5","yi-6b",
   "yi-34b","yi-9b","yi-vl","skywork","ernie","hunyuan","wan2","wanx","kolors","telechat","xverse","marco-o1",
   "sensevoice","stepfun","step-audio","step-video","longcat","llasa","index-1.9b","mplug","ovis","aquila","hidream",
   "pangu","seallm","gme-qwen","bge-","glm-edge","got-ocr","ziya"]),
 # EU
 ("EU",["mistral","mixtral","magistral","ministral","pixtral","codestral","devstral","voxtral","stable-diffusion",
   "stable-cascade","sdxl","sd-turbo","sd3","sd-1","sd-v1","stable-video","flux.1","flux-","flux1","schnell",
   "wuerstchen","kandinsky","bloom","bloomz","mgpt","sauerkraut","occiglot","leo-hessianai","jina-","gbert"]),
 # US
 ("US",["llama","gemma","phi-","phi3","phi-3","phi-4","phi2","gpt2","gpt-2","gpt-oss","gpt-neo","gpt-j","gpt-neox",
   "olmo","granite","dbrx","nemotron","mpt-","mamba","distilbert","roberta","deberta","electra","albert","flan-t5",
   "flan-ul2","t5-","-t5","clip-vit","siglip","whisper","wav2vec2","hubert","blip","blip2","sam-vit","segment-anything",
   "sam2","dinov2","opt-","galactica","codegen","starcoder","santacoder","nllb","bart","pegasus","layoutlm","resnet",
   "convnext","detr","yolos","musicgen","encodec","bark","parler-tts","moondream","smollm","smolvlm","minilm",
   "mpnet","e5-","multilingual-e5","instructor","nomic-embed","gpt-bigcode","stablelm","stable-code","starchat",
   "tinyllama","vicuna","alpaca","wizardlm","openchat","zephyr","starling","dolphin","airoboros","nous-hermes",
   "hermes","solar","orca","phi","command-r","aya-","fashion-clip","bert-","-bert","table-transformer","trocr"]),
]

def classify_repo(repo):
    org = repo.split('/')[0].lower()
    name = repo.lower()
    # 1) trusted first-party org
    if org in ORG and org not in COMMUNITY:
        return ORG[org]
    # 2) family detection (for community/quantizer/individual/unknown orgs)
    for cat,kws in FAMILY:
        for kw in kws:
            if kw in name:
                return cat
    # 3) if org has a country but is community-listed, still unknown unless family matched
    if org in ORG:
        return ORG[org]  # e.g. sentence-transformers not in ORG anyway
    return "Unknown"

def main():
    cat_year=defaultdict(lambda: defaultdict(int))
    rows_out=[]
    seen=defaultdict(lambda: defaultdict(int))  # repo -> year -> dl
    for y in YEARS:
        try: d=json.load(open(f"res_repo_{y}.json"))
        except FileNotFoundError:
            print(f"!! res_repo_{y}.json missing"); continue
        for r in d["ResultSet"]["Rows"][1:]:
            repo=r["Data"][0].get("VarCharValue"); dl=int(r["Data"][1].get("VarCharValue",0))
            if not repo: continue
            seen[repo][y]=dl
    for repo,yd in seen.items():
        cat=classify_repo(repo)
        for y,dl in yd.items(): cat_year[cat][y]+=dl
        rows_out.append([repo,cat]+[yd.get(y,0) for y in YEARS])
    cats=["US","China","EU","Unknown"]
    tot={y:sum(cat_year[c][y] for c in cat_year) for y in YEARS}
    print(f"{'cat':9s}"+"".join(f"{y:>14}" for y in YEARS))
    for c in cats+[x for x in cat_year if x not in cats]:
        print(f"{c:9s}"+"".join(f"{cat_year[c][y]:>14,}" for y in YEARS))
    print(f"{'TOTAL':9s}"+"".join(f"{tot[y]:>14,}" for y in YEARS))
    YY=[y for y in YEARS if tot[y]>0]
    print("\nSHARE %")
    for c in cats:
        print(f"{c:9s}"+"".join(f"{100*cat_year[c][y]/tot[y]:>7.1f}" for y in YY))
    print("\nUS vs China only:")
    for y in YY:
        us,cn=cat_year['US'][y],cat_year['China'][y]
        print(f"  {y}: US {100*us/(us+cn):.0f}% / CN {100*cn/(us+cn):.0f}%")
    with open("repo_classified.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow(["repo","category"]+YEARS)
        for row in sorted(rows_out,key=lambda r:-sum(r[2:])): w.writerow(row)
    json.dump({c:{str(y):cat_year[c][y] for y in YEARS} for c in cat_year}, open("cat_year_origin.json","w"))
    # show top unknowns
    unk=[(r[0],sum(r[2:])) for r in rows_out if r[1]=="Unknown"]
    print("\nTop 20 Unknown (need family rule or org):")
    for repo,v in sorted(unk,key=lambda x:-x[1])[:20]:
        print(f"  {repo[:45]:45s} {v:>13,}")

if __name__=="__main__": main()
