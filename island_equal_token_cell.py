import os, gc, csv, io, json, time, shutil, urllib.request
os.environ["HF_HOME"] = "/tmp/hf"
if os.path.exists("/kaggle"):
    from kaggle_secrets import UserSecretsClient
    os.environ["HF_TOKEN"] = UserSecretsClient().get_secret("HF_TOKEN")
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Vladimir'in 19 Aralık sorusu: island_effects'te token sayısı eşit çiftlerde gemma mı Bilge mi önde?
# Eşitlik tokenizer'a bağlı: gemma'da eşit, Bilge'de eşit ve ikisinde de eşit kümeleri ayrı raporlanır.
B, G = os.environ.get("MODELLER", "BILGEM-AI/Bilge-9B-base,google/gemma-2-9b").split(",")
SINIR, TOPLU = 1000, 16
URL = "https://raw.githubusercontent.com/ezgibasar/TurBLiMP/297de13fb7a0ce524fe32e8b175c6b5255d66960/data/base/augmented_island_effects.csv"

ham = urllib.request.urlopen(URL).read().decode("utf-8-sig")
cift = []
for r in list(csv.DictReader(io.StringIO(ham), delimiter=";"))[:SINIR]:
    d, y = r["good_sentence"].strip(), r["bad_sentence"].strip()
    if d != y: cift.append((d, y))
print("island_effects çift:", len(cift), flush=True)
cumle = [c for d, y in cift for c in (d, y)]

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
    del m; gc.collect(); torch.cuda.empty_cache()
    shutil.rmtree("/tmp/hf/hub", ignore_errors=True)
    if any(v != v for row in lp for v in row): raise ValueError("NaN var, sonuç geçersiz")
    # her çift: [doğru token, yanlış token, doğru puan, yanlış puan]
    return [[len(ids[2*n]) - 1, len(ids[2*n+1]) - 1, sum(lp[2*n]), sum(lp[2*n+1])] for n in range(len(cift))]

YER = "/kaggle/working/island.json" if os.path.exists("/kaggle") else os.environ.get("YER", "/tmp/island.json")
sonuc = json.load(open(YER)) if os.path.exists(YER) else {}
for ad in (B, G):
    if ad in sonuc: continue
    t0 = time.time()
    try:
        sonuc[ad] = olc(ad); json.dump(sonuc, open(YER, "w"), ensure_ascii=False)
        print(f"BİTTİ: {ad} ({time.time()-t0:.0f} sn)", flush=True)
    except Exception as e: print("OLMADI:", ad, str(e)[:400], flush=True)
    gc.collect(); torch.cuda.empty_cache()

if B in sonuc and G in sonuc:
    b, g = sonuc[B], sonuc[G]
    hepsi = range(len(cift))
    eb = {n for n in hepsi if b[n][0] == b[n][1]}; eg = {n for n in hepsi if g[n][0] == g[n][1]}
    top = lambda r: r[2] > r[3]
    per = lambda r: r[2] / r[0] > r[3] / r[1]
    print("\nküme".ljust(26) + "çift | toplam: Bilge gemma | token başına: Bilge gemma | toplamda yalnız Bilge / yalnız gemma doğru")
    for isim, K in (("tüm çiftler", set(hepsi)), ("gemma'da eşit", eg), ("Bilge'de eşit", eb), ("ikisinde de eşit", eb & eg)):
        if not K: print(isim.ljust(25), 0); continue
        y = lambda f, s: 100 * sum(f(s[n]) for n in K) / len(K)
        yb = sum(top(b[n]) and not top(g[n]) for n in K); yg = sum(top(g[n]) and not top(b[n]) for n in K)
        print(isim.ljust(25), f"{len(K):4d} | {y(top,b):6.1f} {y(top,g):6.1f} | {y(per,b):6.1f} {y(per,g):6.1f} | {yb} / {yg}")
