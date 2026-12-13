# Share of TurBLiMP pairs (first 1,000 per phenomenon) where the grammatical sentence
# is shorter / longer / the same length as the ungrammatical one, in characters. No model needed.
import csv,io,urllib.request
KOK="https://raw.githubusercontent.com/ezgibasar/TurBLiMP/297de13fb7a0ce524fe32e8b175c6b5255d66960/data/base/augmented_"
K="anaphor_agreement argument_structure_ditransitive argument_structure_transitive binding determiners ellipsis irregular_forms island_effects nominalization npi_licensing passives quantifiers relative_clauses scrambling subject_verb_agreement suspended_affixation".split()
T=[0,0,0,0]
for k in K:
    r=list(csv.DictReader(io.StringIO(urllib.request.urlopen(KOK+k+".csv").read().decode("utf-8-sig")),delimiter=";"))[:1000]
    s=l=e=n=0
    for x in r:
        d,y=x["good_sentence"].strip(),x["bad_sentence"].strip()
        if d==y: continue
        n+=1
        if len(d)<len(y): s+=1
        elif len(d)>len(y): l+=1
        else: e+=1
    print(f"{k:32} n={n:4} shorter={100*s/n:5.1f} longer={100*l/n:5.1f} equal={100*e/n:5.1f}")
    if k not in("passives","island_effects","quantifiers"):
        T=[T[0]+s,T[1]+l,T[2]+e,T[3]+n]
print("13 topics:",[round(100*t/T[3],1) for t in T[:3]], T[3])
