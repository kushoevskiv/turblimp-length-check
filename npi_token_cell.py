import os, gc, csv, io, json, time, shutil, urllib.request
os.environ["HF_HOME"] = "/tmp/hf"
if os.path.exists("/kaggle"):
    from kaggle_secrets import UserSecretsClient
    os.environ["HF_TOKEN"] = UserSecretsClient().get_secret("HF_TOKEN")
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Vladimir'in 14 Aralık sorusu: npi_licensing çiftlerinde fazladan token her modele kaça mal oluyor?
# Yalnız npi_licensing konusu. Her token için ayrı log-olasılık tutulur.
MODELLER = os.environ.get("MODELLER", "BILGEM-AI/Bilge-9B-base,google/gemma-2-9b,vngrs-ai/Kumru-2B,Qwen/Qwen3-8B-Base").split(",")
SINIR, TOPLU = 1000, 16
URL = "https://raw.githubusercontent.com/ezgibasar/TurBLiMP/297de13fb7a0ce524fe32e8b175c6b5255d66960/data/base/augmented_npi_licensing.csv"

ham = urllib.request.urlopen(URL).read().decode("utf-8-sig")
cift = []
for r in list(csv.DictReader(io.StringIO(ham), delimiter=";"))[:SINIR]:
    d, y = r["good_sentence"].strip(), r["bad_sentence"].strip()
    if d != y: cift.append((d, y))
print("npi_licensing çift:", len(cift), flush=True)
cumle = [c for d, y in cift for c in (d, y)]

def ort(x): return sum(x) / len(x) if x else float("nan")

def olc(ad):
    tok = AutoTokenizer.from_pretrained(ad, trust_remote_code=False)
    tur = torch.bfloat16 if "gemma" in ad.lower() else torch.float16   # Gemma float16'da taşar
    m = AutoModelForCausalLM.from_pretrained(ad, dtype=tur, device_map="auto", trust_remote_code=False).eval()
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
    ornek = [tok.convert_ids_to_tokens(ids[k][1:]) for k in (0, 1)]
    del m; gc.collect(); torch.cuda.empty_cache()
    shutil.rmtree("/tmp/hf/hub", ignore_errors=True)
    if any(v != v for row in lp for v in row): raise ValueError("NaN var, sonuç geçersiz")

    satir = []
    for n, (d, y) in enumerate(cift):
        A, B = 2 * n, 2 * n + 1
        ta, tb = ids[A][1:], ids[B][1:]
        p = 0
        while p < min(len(ta), len(tb)) and ta[p] == tb[p]: p += 1
        s = 0
        while s < min(len(ta), len(tb)) - p and ta[-1 - s] == tb[-1 - s]: s += 1
        fa, fb = lp[A][p:len(ta) - s], lp[B][p:len(tb) - s]   # iki cümlenin farklı olan token parçası
        satir.append(dict(na=len(ta), nb=len(tb), ca=len(d), cb=len(y),
                          sa=sum(lp[A]), sb=sum(lp[B]),
                          fna=len(fa), fnb=len(fb), fsa=sum(fa), fsb=sum(fb)))

    def ozet(R):
        tum_tok = sum(r["na"] + r["nb"] for r in R)
        return {
            "cift": len(R),
            "token_dogru": ort([r["na"] for r in R]), "token_yanlis": ort([r["nb"] for r in R]),
            "karakter_basina_token": sum(r["ca"] + r["cb"] for r in R) / tum_tok,
            "token_basina_ort_logp": sum(r["sa"] + r["sb"] for r in R) / tum_tok,
            "toplam_fark_dogru_eksi_yanlis": ort([r["sa"] - r["sb"] for r in R]),
            "farkli_parca_token_dogru": ort([r["fna"] for r in R]), "farkli_parca_token_yanlis": ort([r["fnb"] for r in R]),
            "farkli_parca_logp_dogru": ort([r["fsa"] for r in R]), "farkli_parca_logp_yanlis": ort([r["fsb"] for r in R]),
            "farkli_parca_token_basina_dogru": sum(r["fsa"] for r in R) / max(1, sum(r["fna"] for r in R)),
            "farkli_parca_token_basina_yanlis": sum(r["fsb"] for r in R) / max(1, sum(r["fnb"] for r in R)),
            "dogruluk_toplam": 100 * ort([r["sa"] > r["sb"] for r in R]),
            "dogruluk_token_basina": 100 * ort([r["sa"] / r["na"] > r["sb"] / r["nb"] for r in R]),
        }
    bir_fazla = [r for r in satir if r["nb"] == r["na"] + 1]
    return {"hepsi": ozet(satir), "yanlis_tam_1_token_uzun": ozet(bir_fazla) if bir_fazla else None,
            "fark_dagilimi": {str(k): sum(r["nb"] - r["na"] == k for r in satir) for k in range(-5, 6)},
            "ornek": ornek}

YER = "/kaggle/working/npi_token.json" if os.path.exists("/kaggle") else "/tmp/npi_token.json"
sonuc = json.load(open(YER)) if os.path.exists(YER) else {}
for ad in MODELLER:
    if ad in sonuc: continue
    t0 = time.time()
    try:
        sonuc[ad] = olc(ad); json.dump(sonuc, open(YER, "w"), ensure_ascii=False, indent=1)
        print(f"BİTTİ: {ad} ({time.time()-t0:.0f} sn)", flush=True)
    except Exception as e: print("OLMADI:", ad, str(e)[:400], flush=True)
    gc.collect(); torch.cuda.empty_cache()

adlar = [a for a in MODELLER if a in sonuc]
print("\nÖrnek ilk çift (doğru / yanlış) tokenleri:")
for a in adlar: print(" ", a.split("/")[-1], "|", " ".join(sonuc[a]["ornek"][0]), "||", " ".join(sonuc[a]["ornek"][1]))
for bolum in ("hepsi", "yanlis_tam_1_token_uzun"):
    print(f"\n=== {bolum} ===\n" + "ölçü".ljust(36), *[a.split("/")[-1][:14].rjust(15) for a in adlar])
    for anahtar in sonuc[adlar[0]]["hepsi"]:
        print(anahtar.ljust(36), *[f"{sonuc[a][bolum][anahtar]:15.2f}" if sonuc[a][bolum] else "-".rjust(15) for a in adlar])
print("\nYanlış cümle kaç token uzun (yanlış - doğru):")
for a in adlar: print(" ", a.split("/")[-1].ljust(16), sonuc[a]["fark_dagilimi"])
