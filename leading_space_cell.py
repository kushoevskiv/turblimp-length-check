import os, gc, csv, io, json, time, shutil, urllib.request
os.environ["HF_HOME"] = "/tmp/hf"
if os.path.exists("/kaggle"):
    from kaggle_secrets import UserSecretsClient
    os.environ["HF_TOKEN"] = UserSecretsClient().get_secret("HF_TOKEN")
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# TEK FARK: her cümlenin başına bir boşluk (bilge-eval görev dosyaları lm-evaluation-harness'in varsayılan ayırıcısını kullandığı için böyle). Karakter sayısı boşluksuz sayılır.
# Toplam log-olasılık kısa cümleyi kayırır. Aynı geçişte üç puan: toplam, token başına, karakter başına.
MODELLER = os.environ.get("MODELLER", "BILGEM-AI/Bilge-9B-base,google/gemma-2-9b").split(",")
BOSLUK = " "
SINIR, TOPLU = int(os.environ.get("SINIR", 1000)), 16
YONTEMLER = ["toplam", "token_basina", "karakter_basina"]

KOK = "https://raw.githubusercontent.com/ezgibasar/TurBLiMP/297de13fb7a0ce524fe32e8b175c6b5255d66960/data/base/augmented_"
KONULAR = "anaphor_agreement argument_structure_ditransitive argument_structure_transitive binding determiners ellipsis irregular_forms island_effects nominalization npi_licensing passives quantifiers relative_clauses scrambling subject_verb_agreement suspended_affixation".split()
cift = []
for k in KONULAR:
    ham = urllib.request.urlopen(KOK + k + ".csv").read().decode("utf-8-sig")
    for r in list(csv.DictReader(io.StringIO(ham), delimiter=";"))[:SINIR]:
        d, y = r["good_sentence"].strip(), r["bad_sentence"].strip()
        if d != y: cift.append((k, d, y))
print("Çift:", len(cift), flush=True)
cumle = [c for _, d, y in cift for c in (d, y)]
fark_kar = sum(len(d) != len(y) for _, d, y in cift)
print(f"Karakter sayısı farklı çift: {fark_kar} ({100*fark_kar/len(cift):.1f}%)", flush=True)

def olc(ad):
    tok = AutoTokenizer.from_pretrained(ad, trust_remote_code=False)
    tur = torch.bfloat16 if "gemma" in ad.lower() else torch.float16   # Gemma float16'da taşar (11 Ara'daki gibi)
    m = AutoModelForCausalLM.from_pretrained(ad, dtype=tur, device_map="auto", trust_remote_code=False).eval()
    bas = tok.bos_token_id if tok.bos_token_id is not None else tok.eos_token_id
    ids = [[bas] + tok(BOSLUK + c, add_special_tokens=False).input_ids for c in cumle]
    sira = sorted(range(len(ids)), key=lambda i: -len(ids[i]))
    puan, t0 = [0.0] * len(ids), time.time()
    for s in range(0, len(sira), TOPLU):
        g = sira[s:s + TOPLU]; u = max(len(ids[i]) for i in g)
        x = torch.tensor([ids[i] + [bas] * (u - len(ids[i])) for i in g]).to(m.get_input_embeddings().weight.device)
        a = torch.tensor([[1] * len(ids[i]) + [0] * (u - len(ids[i])) for i in g]).to(x.device)
        with torch.no_grad(): l = m(input_ids=x, attention_mask=a, use_cache=False).logits[:, :-1].float()
        h = x[:, 1:].to(l.device)
        kayip = torch.nn.functional.cross_entropy(l.transpose(1, 2), h, reduction="none") * a[:, 1:].to(l.device)
        for i, p in zip(g, (-kayip.sum(1)).tolist()): puan[i] = p
        if (s // TOPLU) % 200 == 0: print(f"  {ad}: {s}/{len(sira)}  {time.time()-t0:.0f} sn", flush=True)
    del m; gc.collect(); torch.cuda.empty_cache()
    shutil.rmtree("/tmp/hf/hub", ignore_errors=True)   # diske yer aç
    if any(p != p for p in puan): raise ValueError("NaN puan var, sonuç geçersiz")
    ntok = [len(i) - 1 for i in ids]
    sonuc = {y: {} for y in YONTEMLER}
    ayni_tok = 0
    for n, (k, d, yan) in enumerate(cift):
        a, b = 2 * n, 2 * n + 1
        ayni_tok += ntok[a] == ntok[b]
        dogru = {"toplam": puan[a] > puan[b],
                 "token_basina": puan[a] / ntok[a] > puan[b] / ntok[b],
                 "karakter_basina": puan[a] / len(d) > puan[b] / len(yan)}
        for y in YONTEMLER: sonuc[y].setdefault(k, []).append(dogru[y])
    out = {y: {k: 100 * sum(v) / len(v) for k, v in sonuc[y].items()} for y in YONTEMLER}
    out["token_sayisi_ayni_cift_yuzde"] = 100 * ayni_tok / len(cift)
    return out

YER = "/kaggle/working/bosluk.json" if os.path.exists("/kaggle") else "/tmp/bosluk.json"
sonuc = json.load(open(YER)) if os.path.exists(YER) else {}
for ad in MODELLER:
    if ad in sonuc: continue
    try:
        sonuc[ad] = olc(ad); json.dump(sonuc, open(YER, "w"), ensure_ascii=False, indent=1)
    except Exception as e: print("OLMADI:", ad, str(e)[:400])
    gc.collect(); torch.cuda.empty_cache()

adlar = [a for a in MODELLER if a in sonuc]
for a in adlar: print(f"{a}: token sayısı aynı olan çift %{sonuc[a]['token_sayisi_ayni_cift_yuzde']:.1f}")
for y in YONTEMLER:
    print(f"\n=== {y} ===\n" + "konu".ljust(32), *[a.split("/")[-1][:14].rjust(15) for a in adlar])
    for k in KONULAR: print(k.ljust(32), *[f"{sonuc[a][y][k]:15.1f}" for a in adlar])
    print("ORTALAMA".ljust(32), *[f"{sum(sonuc[a][y].values())/16:15.1f}" for a in adlar])
B, G = "BILGEM-AI/Bilge-9B-base", "google/gemma-2-9b"
if B in sonuc and G in sonuc:
    print("\nBilge - Gemma (kazandı / berabere / kaybetti, ortalama fark):")
    for y in YONTEMLER:
        f = [round(sonuc[B][y][k] - sonuc[G][y][k], 1) for k in KONULAR]
        print(f"  {y}: {sum(x > 0 for x in f)} / {sum(x == 0 for x in f)} / {sum(x < 0 for x in f)}, {sum(f)/16:+.1f}")

print("\n=== BAŞTA BOŞLUK İLE, 16 konunun ortalaması (toplam / token başına / karakter başına)")
for a in sonuc: print(f"{a}: " + " / ".join(f"{sum(sonuc[a][y].values())/len(sonuc[a][y]):.1f}" for y in YONTEMLER))
print("Boşluksuz (12 Aralık):  Bilge 95.3 / 85.3 / 84.7   gemma 91.6 / 83.3 / 80.8")
print("Makale (2612.28365):    Bilge 95.4 / 82.3 / -      gemma 91.7 / 82.7 / -")
