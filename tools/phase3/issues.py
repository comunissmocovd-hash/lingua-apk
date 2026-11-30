"""Lista los avisos del bloque indicado a partir de build/<lang>.stage1.pkl."""
import glob, pickle, sys
lang, blk = sys.argv[1], sys.argv[2]
new = set()
for f in glob.glob(f"content/src/{lang}/lexicon_{blk}*.txt"):
    for l in open(f):
        if l.strip() and not l.startswith("#"): new.add(l.split("|")[0].replace("'", ""))
lex, _ = pickle.load(open(f"build/{lang}.stage1.pkl", "rb"))
n = 0
for x in lex:
    if x["lemma"].replace("́", "") not in new and x["lemma"] not in new: continue
    n += 1
    iss = x.get("_issues") or []
    unc = [i.split(": ",1)[1] for i in iss if i.startswith("Forma no confirmada")]
    oth = [i for i in iss if not i.startswith("Forma no confirmada")]
    chk = " ".join(x.get("_checks") or [])
    if unc or oth: print(x["lemma"], x.get("pos")[:4], x.get("inflection_class"), "|", len(unc), "unc:", "; ".join(unc[:3])[:160], "|", " ".join(oth)[:150])
print("total", n)
