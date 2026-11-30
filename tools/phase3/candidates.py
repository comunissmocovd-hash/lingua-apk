"""Genera listas de lemas candidatos ordenados por frecuencia agregada (bloques de la Fase 3)."""
import json, gzip, collections, csv, io, re, sys, os, unicodedata as ud
from wordfreq import top_n_list, word_frequency
EXT = "/home/claude/ext"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "content", "candidates")
os.makedirs(OUT, exist_ok=True)
nfc = lambda s: ud.normalize("NFC", s)

def existing(lang):
    p = os.path.join(OUT, "..", "src", lang, "lexicon_pilot.txt")
    return {l.split("|")[0] for l in open(p, encoding="utf-8") if l.strip() and not l.startswith("#")}

def greek():
    D = f"{EXT}/sl/spacy_lookups_data/data"
    idx = {k: set(v) for k, v in json.load(gzip.open(f"{D}/el_lemma_index.json.gz")).items()}
    exc = json.load(gzip.open(f"{D}/el_lemma_exc.json.gz"))
    rules = json.load(gzip.open(f"{D}/el_lemma_rules.json.gz"))
    um = collections.defaultdict(set)
    for line in open(f"{EXT}/ell/ell", encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        if len(p) == 3:
            pos = {"N": "noun", "V": "verb", "ADJ": "adj"}.get(p[2].split(";")[0])
            for f in re.split(r"[,/]", p[1]):
                f = re.sub(r"\d", "", f).strip().replace("να ", "").replace("θα ", "")
                if f and pos:
                    um[nfc(f)].add((nfc(p[0]), pos))
    agg = collections.Counter(); forms_of = collections.defaultdict(list)
    for w in top_n_list("el", 40000):
        w2 = nfc(re.sub(r"σ$", "ς", w))
        fr = word_frequency(w, "el")
        cands = set(um.get(w2, set()))
        for pos in ("noun", "verb", "adj", "adv"):
            if w2 in idx.get(pos, ()):
                cands.add((w2, pos))
            for f, l in exc.get(pos, {}).items() if isinstance(exc.get(pos), dict) else []:
                pass
            for suf, rep in rules.get(pos, []):
                if w2.endswith(suf):
                    c = w2[: len(w2) - len(suf)] + rep
                    if c in idx.get(pos, ()):
                        cands.add((c, pos))
        for pos, d in exc.items():
            if isinstance(d, dict) and w2 in d:
                for c in d[w2]:
                    cands.add((nfc(c), pos))
        if not cands:
            continue
        # preferencia: UniMorph > identidad > reglas; se reparte la frecuencia
        for c in cands:
            agg[c] += fr / len(cands)
            forms_of[c].append(w2)
    return agg, forms_of

def russian():
    import pymorphy3
    m = pymorphy3.MorphAnalyzer()
    OR = {}
    for f, pos in (("nouns", "noun"), ("verbs", "verb"), ("adjectives", "adj"), ("others", "other")):
        for r in csv.DictReader(open(f"{EXT}/russian-dictionary/{f}.csv", encoding="utf-8"), delimiter="\t"):
            OR.setdefault((r["bare"], pos), r.get("translations_en", ""))
    agg = collections.Counter(); forms_of = collections.defaultdict(list)
    mp = {"NOUN": "noun", "VERB": "verb", "INFN": "verb", "ADJF": "adj", "ADJS": "adj", "COMP": "adj", "ADVB": "adv", "PRTF": "verb", "PRTS": "verb", "GRND": "verb",
          "NPRO": "pron", "PREP": "prep", "CONJ": "conj", "PRCL": "part", "NUMR": "num", "PRED": "adv", "INTJ": "interj"}
    for w in top_n_list("ru", 40000):
        p = m.parse(w)[0]
        pos = mp.get(str(p.tag.POS))
        if not pos or {"Name", "Surn", "Patr", "Geox", "Orgn", "Abbr", "Trad"} & set(p.tag.grammemes):
            continue
        agg[(p.normal_form, pos)] += word_frequency(w, "ru")
        forms_of[(p.normal_form, pos)].append(w)
    return agg, forms_of, OR

def french():
    agg = collections.Counter(); seen = set()
    for r in csv.reader(io.open(f"{EXT}/Lexique383_v2/Lexique383_v2.csv", encoding="cp1252"), delimiter=";"):
        if r[0] == "1_ortho" or (r[2], r[3]) in seen:
            continue
        seen.add((r[2], r[3]))
        pos = {"NOM": "noun", "VER": "verb", "AUX": "verb", "ADJ": "adj", "ADV": "adv", "PRE": "prep", "CON": "conj",
               "PRO:per": "pron", "PRO:dem": "pron", "PRO:ind": "pron", "PRO:int": "pron", "PRO:rel": "pron", "PRO:pos": "pron",
               "ADJ:num": "num", "ART:def": "det", "ART:ind": "det", "ADJ:pos": "det", "ADJ:dem": "det", "ADJ:ind": "det", "ADJ:int": "det", "ONO": "interj"}.get(r[3])
        if not pos:
            continue
        lem = r[2].replace("oe", "œ") if r[2].startswith(("coe", "soe", "oe", "voe", "noe", "moe", "boe", "foe", "choe", "oeu")) or "oeu" in r[2] else r[2]
        f = float(r[6].replace(",", ".") or 0) + float(r[7].replace(",", ".") or 0)
        k = (lem, pos)
        agg[k] = max(agg[k], f)  # frecuencia de lema (ya agregada en Lexique)
    # AUX/VER duplicados: quedarse con el máximo ya hecho
    return agg

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    ga, gforms = greek()
    ex = existing("el")
    rows = [(l, p, v) for (l, p), v in ga.most_common(4000)]
    with open(os.path.join(OUT, "el.tsv"), "w", encoding="utf-8") as f:
        for i, (l, p, v) in enumerate(rows, 1):
            f.write(f"{i}\t{l}\t{p}\t{v*1e6:.1f}\t{'PILOTO' if l in ex else ''}\t{' '.join(sorted(set(gforms[(l,p)]))[:6])}\n")
    ra, rforms, OR = russian()
    ex = existing("ru")
    with open(os.path.join(OUT, "ru.tsv"), "w", encoding="utf-8") as f:
        for i, ((l, p), v) in enumerate(ra.most_common(4000), 1):
            orp = "other" if p not in ("noun", "verb", "adj") else p
            en = OR.get((l, orp), OR.get((l.replace("ё", "е"), orp), ""))
            f.write(f"{i}\t{l}\t{p}\t{v*1e6:.1f}\t{'PILOTO' if l in ex else ''}\t{en[:60]}\n")
    fa = french()
    ex = existing("fr")
    with open(os.path.join(OUT, "fr.tsv"), "w", encoding="utf-8") as f:
        for i, ((l, p), v) in enumerate(fa.most_common(4000), 1):
            f.write(f"{i}\t{l}\t{p}\t{v:.1f}\t{'PILOTO' if l in ex else ''}\n")
    print("ok")
