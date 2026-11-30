"""Construye la etapa 1 del ruso: formas y acento (OpenRussian) contrastados con OpenCorpora (pymorphy3)."""
import sys, os, csv, collections, pickle, re
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from lib import ru_from_apostrophe, ru_strip, iso9, ru_count_stress, ru_vowels, ACUTE
import pymorphy3
from wordfreq import zipf_frequency, top_n_list

M = pymorphy3.MorphAnalyzer()
import importlib.util
_sp = importlib.util.spec_from_file_location("ov", os.path.join(SRC, "ru", "ru_overrides.py"))
_ov = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_ov)
OVERRIDES, LEMMA_ALIASES, MANUAL_ACCENT = _ov.OVERRIDES, _ov.LEMMA_ALIASES, _ov.MANUAL_ACCENT
OR = os.path.join(EXT, "russian-dictionary")
TAB = {k: list(csv.DictReader(open(f"{OR}/{f}.csv", encoding="utf-8"), delimiter="\t"))
       for k, f in (("noun", "nouns"), ("verb", "verbs"), ("adj", "adjectives"), ("other", "others"))}

# índice de acentos etiquetado: forma sin acento -> [(acentuada, lema, rasgos OpenCorpora)]
TAGGED = collections.defaultdict(list)
_CASE = {"nom": "nomn", "gen": "gent", "dat": "datv", "acc": "accs", "inst": "ablt", "prep": "loct"}
_GEN = {"m": "masc", "f": "femn", "n": "neut", "pl": "plur"}
for k, rows_ in TAB.items():
    for r in rows_:
        lem = r["bare"]
        for col, v in r.items():
            if not isinstance(v, str) or not v:
                continue
            g = None
            if k == "noun" and col[:3] in ("sg_", "pl_"):
                g = {_CASE.get(col[3:]), "sing" if col.startswith("sg") else "plur"}
            elif k == "adj" and col.startswith("decl_"):
                _, gg, cc = col.split("_")
                g = {_CASE.get(cc), _GEN[gg]} if gg != "pl" else {_CASE.get(cc), "plur"}
            elif k == "verb" and col.startswith("presfut_"):
                pn = col[-3:]
                g = {pn[2] + "per", "sing" if pn[:2] == "sg" else "plur"}
            elif k == "verb" and col.startswith("past_"):
                g = {"past", {"m": "masc", "f": "femn", "n": "neut", "pl": "plur"}[col[5:]]}
            elif k == "verb" and col.startswith("imperative_"):
                g = {"impr", "sing" if col.endswith("sg") else "plur"}
            elif k == "adj" and col.startswith("short_"):
                g = {"ADJS", _GEN[col[6:]] if col[6:] != "pl" else "plur"}
            elif k == "adj" and col == "comparative":
                g = {"COMP"}
            elif col == "accented":
                g = set()
            if g is None:
                continue
            for x in re.split(r"[,;/]", v):
                x = x.strip().replace("*", "").strip("()")
                if x and re.fullmatch(r"[а-яё']+", x):
                    s = ru_from_apostrophe(x)
                    TAGGED[ru_strip(s).replace("ё", "е")].append((s, lem, frozenset(t for t in g if t)))

# índice de acentos: forma sin acento -> {formas acentuadas}
STRESS = collections.defaultdict(set)
for k, rows in TAB.items():
    for r in rows:
        for col, v in r.items():
            if not isinstance(v, str) or col in ("bare", "translations_en", "translations_de", "gender", "partner", "aspect", "animate", "indeclinable", "sg_only", "pl_only") or not v:
                continue
            for x in re.split(r"[,;/]", v):
                x = x.strip().replace("*", "")
                if x and re.fullmatch(r"[а-яё']+", x):
                    s = ru_from_apostrophe(x)
                    STRESS[ru_strip(s).replace("ё", "е")].add(s)


def unstress_mono(s):
    return ru_strip(s) if ru_vowels(s) <= 1 else s


def stress_form(raw):
    out = []
    for v in re.split(r"[,;/]", raw):
        v = v.strip().replace("*", "").strip("()").strip()
        if v:
            out.append(unstress_mono(ru_from_apostrophe(v)))
    return ", ".join(out)


CASES = [("nom", "nomn", "NOM"), ("gen", "gent", "GEN"), ("dat", "datv", "DAT"), ("acc", "accs", "ACC"), ("inst", "ablt", "INS"), ("prep", "loct", "ESS")]


def oc_ok(form, lemma, grams, extra_lemmas=()):
    """¿OpenCorpora reconoce la forma como de este lema (o de sus formas normales) con estos rasgos?"""
    plain = ru_strip(form).replace("ё", "е").lower()
    lems = {LEMMA_ALIASES.get(lemma, lemma).replace("ё", "е").lower()}
    lems |= {p.normal_form.replace("ё", "е") for p in M.parse(lemma.lower())}
    lems |= {x.replace("ё", "е").lower() for x in extra_lemmas if x}
    for p in M.parse(plain):
        if (p.normal_form.replace("ё", "е") in lems or "COMP" in grams) and set(grams) <= set(p.tag.grammemes):
            return True
    return False


RANK = {w: i for i, w in enumerate(top_n_list("ru", 60000), 1)}
import glob
rows = [r for f in sorted(glob.glob(os.path.join(SRC, "ru", "lexicon_*.txt")), key=lambda x: (0 if "pilot" in x else 1, x)) for r in read_pilot(f, 8)]
rows = dedupe(rows)
lexemes, stats = [], collections.Counter()
for lemma, pos, hint, gl, cats, ex, ex_es, note in rows:
    tab = TAB[pos] if pos in ("noun", "verb", "adj") else TAB["other"]
    cands = [r for r in tab if r["bare"] == lemma]
    mpos = pos  # categoría morfológica con la que se leen las formas
    if not cands and pos not in ("noun", "verb", "adj"):
        for alt in (("adj",) if pos == "num" else ("adj", "noun")):
            cands = [r for r in TAB[alt] if r["bare"] == lemma]
            if cands:
                mpos = alt
                break
    if hint:
        cands = [r for r in cands if hint in r["translations_en"]] or cands
    issues, checks, srcs, forms = [], [], ["claude"], []
    extra = {}
    if cands and lemma in MANUAL_ACCENT:
        checks.append("Acento del lema introducido a mano")
    if not cands and lemma in MANUAL_ACCENT:
        acc = MANUAL_ACCENT[lemma]
        checks.append("No figura en OpenRussian: acento introducido a mano")
    elif not cands:
        issues.append("Lema no encontrado en OpenRussian")
        acc = lemma
    else:
        r = cands[0]
        srcs.append("openrussian")
        acc = MANUAL_ACCENT.get(lemma) or unstress_mono(ru_from_apostrophe(r["accented"]))
        if mpos == "noun":
            if pos == "noun":
                extra["gender"] = {"m": "m", "f": "f", "n": "n", "pl": None}.get(r["gender"]) or None
                extra["animate"] = r["animate"] == "1"
            for num, numt, nt in (("sg", "sing", "SG"), ("pl", "plur", "PL")):
                for c, oc, ut in CASES:
                    v = r.get(f"{num}_{c}", "")
                    if v:
                        forms.append({"form": stress_form(v), "tags": ["N", ut, nt], "_g": [oc, numt]})
        elif mpos == "verb":
            extra["aspect"] = {"imperfective": "ipfv", "perfective": "pfv"}.get(r["aspect"], "biasp")
            if r["partner"]:
                extra["aspect_partner"] = r["partner"].split(";")[0].strip()
            tense = "futr" if r["aspect"] == "perfective" else "pres"
            for col, tags, g in (
                ("presfut_sg1", ["V", "PRS" if tense == "pres" else "FUT", "1", "SG"], [tense, "1per", "sing"]),
                ("presfut_sg2", ["V", "PRS" if tense == "pres" else "FUT", "2", "SG"], [tense, "2per", "sing"]),
                ("presfut_sg3", ["V", "PRS" if tense == "pres" else "FUT", "3", "SG"], [tense, "3per", "sing"]),
                ("presfut_pl1", ["V", "PRS" if tense == "pres" else "FUT", "1", "PL"], [tense, "1per", "plur"]),
                ("presfut_pl2", ["V", "PRS" if tense == "pres" else "FUT", "2", "PL"], [tense, "2per", "plur"]),
                ("presfut_pl3", ["V", "PRS" if tense == "pres" else "FUT", "3", "PL"], [tense, "3per", "plur"]),
                ("past_m", ["V", "PST", "MASC", "SG"], ["past", "masc"]), ("past_f", ["V", "PST", "FEM", "SG"], ["past", "femn"]),
                ("past_n", ["V", "PST", "NEUT", "SG"], ["past", "neut"]), ("past_pl", ["V", "PST", "PL"], ["past", "plur"]),
                ("imperative_sg", ["V", "IMP", "2", "SG"], ["impr", "sing"]), ("imperative_pl", ["V", "IMP", "2", "PL"], ["impr", "plur"])):
                v = r.get(col, "")
                if v:
                    forms.append({"form": stress_form(v), "tags": tags, "_g": g})
            if lemma == "быть":  # OpenRussian da «есть» en todas las personas: el futuro real es буду…
                fut = "бу́ду бу́дешь бу́дет бу́дем бу́дете бу́дут".split()
                forms = [f for f in forms if f["tags"][1] not in ("PRS", "FUT")]
                for (pn, nn), f in zip([("1", "SG"), ("2", "SG"), ("3", "SG"), ("1", "PL"), ("2", "PL"), ("3", "PL")], fut):
                    forms.append({"form": f, "tags": ["V", "FUT", pn, nn], "_g": ["futr", pn + "per", "sing" if nn == "SG" else "plur"], "irregular": True})
                forms.append({"form": "есть", "tags": ["V", "PRS", "3", "SG"], "_g": ["pres", "3per", "sing"]})
                checks.append("Revisado: presente reducido a «есть» (3.ª sg., existencial) y futuro бу́ду… añadido a mano")
        elif mpos == "adj":
            for g, gt, ug in (("m", "masc", "MASC"), ("f", "femn", "FEM"), ("n", "neut", "NEUT"), ("pl", "plur", "PL")):
                for c, oc, ut in CASES:
                    v = r.get(f"decl_{g}_{c}", "")
                    if v:
                        forms.append({"form": stress_form(v), "tags": ["ADJ", ut, ug] + (["SG"] if g != "pl" else []), "_g": [oc, gt]})
            for g, ug in (("m", "MASC"), ("f", "FEM"), ("n", "NEUT"), ("pl", "PL")):
                v = r.get(f"short_{g}", "")
                if v:
                    forms.append({"form": stress_form(v), "tags": ["ADJ", "SHORT", ug], "_g": ["ADJS"]})
            if r.get("comparative"):
                forms.append({"form": stress_form(r["comparative"]), "tags": ["ADJ", "CMPR"], "_g": ["COMP"]})
        if r.get("translations_en"):
            extra["_en"] = r["translations_en"]
    ov = OVERRIDES.get(lemma)
    if ov:
        drop = set(map(tuple, ov.get("DROP", [])))
        forms = [f for f in forms if tuple(f["tags"]) not in drop]
        for f in forms:
            if tuple(f["tags"]) in ov.get("SET", {}):
                f["form"] = ov["SET"][tuple(f["tags"])]
                f["irregular"] = True
        gm = {"LOC": "loc2", "NOM": "nomn", "GEN": "gent", "DAT": "datv", "ACC": "accs", "INS": "ablt", "ESS": "loct", "SG": "sing", "PL": "plur"}
        for tags, fm in ov.get("ADD", []):
            forms.append({"form": fm, "tags": list(tags), "_g": [gm[t] for t in tags[1:]], "irregular": True})
        checks.append("Revisado: " + ov["why"])
    # --- contraste con OpenCorpora y control de acento
    short_bad = [f for f in forms if "SHORT" in f["tags"] and not any(oc_ok(v.strip(), lemma, ["ADJS"]) for v in f["form"].split(","))]
    if short_bad:
        forms = [f for f in forms if f not in short_bad]
        checks.append("Formas cortas omitidas: adjetivo relacional sin forma corta atestiguada en OpenCorpora")
    n_oc = n_st = 0
    for f in forms:
        # OpenRussian marca dos acentos cuando ambos son admisibles (кру́пны́): se separan en dos variantes
        vv = []
        for v in [v.strip() for v in f["form"].split(",") if v.strip()]:
            if v.count("\u0301") == 2:
                i1 = v.index("\u0301"); i2 = v.index("\u0301", i1 + 1)
                vv += [v[:i2] + v[i2 + 1:], v[:i1] + v[i1 + 1:]]
            else:
                vv.append(v)
        f["form"] = ", ".join(vv)
        g = f.pop("_g")
        vs = [v.strip() for v in f["form"].split(",") if v.strip()]
        ok = any(oc_ok(v, lemma, g, [extra.get("aspect_partner")] if "IMP" in f["tags"] else []) for v in vs)
        # caso especial: el acusativo animado coincide con el genitivo; pymorphy3 lo etiqueta como accs igualmente
        f["ok"] = ok
        n_oc += ok
        if not ok:
            issues.append(f"OpenCorpora no confirma {f['form']} ({';'.join(f['tags'])})")
        bad_st = [v for v in vs if ru_vowels(v) > 1 and ru_count_stress(v) != 1]
        if bad_st:
            issues.append(f"Acento ausente o múltiple en {', '.join(bad_st)}")
        else:
            n_st += 1
        f["translit"] = iso9(vs[0])
    if forms:
        srcs.append("opencorpora")
        checks.append(f"formas confirmadas por OpenCorpora: {n_oc}/{len(forms)}")
        checks.append(f"formas con un único acento marcado: {n_st}/{len(forms)} (fuente única del acento: OpenRussian)")
    stats["forms"] += len(forms); stats["oc"] += n_oc
    if any(ru_vowels(w) > 1 and ru_count_stress(w) != 1 for w in acc.split()):
        issues.append("Lema sin acento marcado")
    allf = [lemma] + [ru_strip(v.strip()) for f in forms for v in f["form"].split(",")]
    rank = min(RANK.get(x.replace("ё", "е"), RANK.get(x, 10**6)) for x in allf)
    lexemes.append({
        "id": make_id("ru", lemma, pos), "lang": "ru", "lemma": lemma, "lemma_accented": acc, "translit": iso9(acc), "pos": pos,
        **{k: v for k, v in extra.items() if v is not None and not k.startswith("_")},
        "irregular": False, "glosses_es": [g.strip() for g in gl.split(";")], "categories": [c.strip() for c in cats.split(",")],
        "cefr": cefr_from_rank(rank), "freq_rank": rank, "zipf": round(zipf_frequency(lemma, "ru"), 2),
        "forms": forms, **({"usage_notes": note} if note else {}),
        "examples": [{"text": ex, "es": ex_es}],
        "provenance": None, "_issues": issues, "_checks": checks, "_srcs": srcs,
    })
print(f"ru: {len(lexemes)} lexemas, {stats['forms']} formas, OpenCorpora confirma {stats['oc']}")
pickle.dump((lexemes, {"stress": STRESS, "tagged": TAGGED}), open(os.path.join(BUILD, "ru.stage1.pkl"), "wb"))
