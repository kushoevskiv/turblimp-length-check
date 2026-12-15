import os, gc, csv, io, json, time, shutil, urllib.request
os.environ["HF_HOME"] = "/tmp/hf"
if os.path.exists("/kaggle"):
    from kaggle_secrets import UserSecretsClient
    os.environ["HF_TOKEN"] = UserSecretsClient().get_secret("HF_TOKEN")
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Vladimir'in 15 Aralık sorusu: (1) 'hiç kimseye' çiftleri diğer +2 çiftler gibi mi davranıyor?
# (2) 'asla' yerine tek token olan 'hiç' yazılınca Qwen'in token başına doğruluğu geri geliyor mu?
MODELLER = os.environ.get("MODELLER", "Qwen/Qwen3-8B-Base,vngrs-ai/Kumru-2B").split(",")
SINIR, TOPLU = 1000, 16
URL = "https://raw.githubusercontent.com/ezgibasar/TurBLiMP/297de13fb7a0ce524fe32e8b175c6b5255d66960/data/base/augmented_npi_licensing.csv"

ham = urllib.request.urlopen(URL).read().decode("utf-8-sig")
cift = []
for r in list(csv.DictReader(io.StringIO(ham), delimiter=";"))[:SINIR]:
    d, y = r["good_sentence"].strip(), r["bad_sentence"].strip()
    if d != y: cift.append((d, y))
print("npi_licensing çift:", len(cift), flush=True)
import re
def grup(y):
    for w in ("hiç kimseye", "asla", "sakın"):
        if w in y: return w
    return "diğer"
# asla -> hiç (ikisi de olumsuzluk ister; Qwen ' hiç'i tek token tutuyor)
hic = [(d, re.sub(r"\basla\b", "hiç", y)) for d, y in cift if grup(y) == "asla"]
print("asla çifti:", len(hic), "| örnek:", hic[0], flush=True)
TUM = cift + hic
cumle = [c for d, y in TUM for c in (d, y)]

def ort(x): return sum(x) / len(x) if x else float("nan")

def olc(ad):
    tok = AutoTokenizer.from_pretrained(ad, trust_remote_code=False)
    m = AutoModelForCausalLM.from_pretrained(ad, dtype=torch.float16, device_map="auto", trust_remote_code=False).eval()
    bas = tok.bos_token_id if tok.bos_token_id is not None else tok.eos_token_id
    ids = [[bas] + tok(c, add_special_tokens=False).input_ids for c in cumle]
    sira = sorted(range(len(ids)), key=lambda i: -len(ids[i]))
    lp = [None] * len(ids)
    for s in range(0, len(sira), TOPLU):
        g = sira[s:s + TOPLU]; u = max(len(ids[i]) for i in g)
        x = torch.tensor([ids[i] + [bas] * (u - len(ids[i])) for i in g]).to(m.get_input_embeddings().weight.device)
        a = torch.tensor([[1] * len(ids[i]) + [0] * (u - len(ids[i])) for i in g]).to(x.device)
        with torch.no_grad(): l = m(input_ids=x, attention_mask=a, use_cache=False).logits[:, :-1].float()
        h = x[:, 1:].to(l.device)
        kayip = torch.nn.functional.cross_entropy(l.transpose(1, 2), h, reduction="none")
        for j, i in enumerate(g): lp[i] = (-kayip[j, :len(ids[i]) - 1]).tolist()
    del m; gc.collect(); torch.cuda.empty_cache()
    shutil.rmtree("/tmp/hf/hub", ignore_errors=True)
    if any(v != v for row in lp for v in row): raise ValueError("NaN var, sonuç geçersiz")
    satir = []
    for n, (d, y) in enumerate(TUM):
        A, B = 2 * n, 2 * n + 1
        na, nb = len(ids[A]) - 1, len(ids[B]) - 1
        sa, sb = sum(lp[A]), sum(lp[B])
        satir.append(dict(g=("asla->hiç" if n >= len(cift) else grup(y)), fark=nb - na,
                          top=sa > sb, tok=sa / na > sb / nb, marj=sa - sb, maliyet=(sa + sb) / (na + nb)))
    def ozet(R):
        return dict(cift=len(R), toplam=100 * ort([r["top"] for r in R]), token_basina=100 * ort([r["tok"] for r in R]),
                    fark_ort=ort([r["fark"] for r in R]), toplam_fark=ort([r["marj"] for r in R]), token_maliyeti=ort([r["maliyet"] for r in R]))
    asil = [r for r in satir if r["g"] != "asla->hiç"]
    out = {g: ozet([r for r in satir if r["g"] == g]) for g in ("asla", "asla->hiç", "sakın", "hiç kimseye", "diğer")}
    for k in (1, 2):
        R = [r for r in asil if r["fark"] == k]
        if R: out[f"+{k} token (hepsi)"] = ozet(R)
        R = [r for r in asil if r["fark"] == k and r["g"] not in ("asla", "sakın")]
        if R: out[f"+{k} token (asla/sakın hariç)"] = ozet(R)
    R = [r for r in asil if r["g"] == "hiç kimseye" and r["fark"] == 2]
    if R: out["hiç kimseye, yalnız +2"] = ozet(R)
    out["tüm npi"] = ozet(asil)
    return out

YER = "/kaggle/working/npi_grup.json" if os.path.exists("/kaggle") else "/tmp/npi_grup.json"
sonuc = json.load(open(YER)) if os.path.exists(YER) else {}
for ad in MODELLER:
    if ad in sonuc: continue
    t0 = time.time()
    try:
        sonuc[ad] = olc(ad); json.dump(sonuc, open(YER, "w"), ensure_ascii=False, indent=1)
        print(f"BİTTİ: {ad} ({time.time()-t0:.0f} sn)", flush=True)
    except Exception as e: print("OLMADI:", ad, str(e)[:400], flush=True)
    gc.collect(); torch.cuda.empty_cache()

for a in sonuc:
    print(f"\n=== {a} ===\n" + "grup".ljust(28) + "  çift  toplam  tok.başı  +token  toplamfark  tokmaliyet")
    for g, o in sonuc[a].items():
        print(g.ljust(28), f"{o['cift']:5d} {o['toplam']:7.1f} {o['token_basina']:9.1f} {o['fark_ort']:7.2f} {o['toplam_fark']:11.2f} {o['token_maliyeti']:11.2f}")
