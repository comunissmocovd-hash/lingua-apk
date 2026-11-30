"""Etapa 1 del francés: conjugación (Verbiste/mlconjug3) contrastada con Lexique 3.83 y UniMorph-fra;
género, plural, femenino e IPA desde Lexique contrastados con ipa-dict."""
import sys, os, csv, io, json, collections, pickle
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from lib import lexique_to_ipa, ipa_norm
from wordfreq import zipf_frequency, top_n_list

LEX = collections.defaultdict(list)  # lemma -> rows ; form -> rows
FORM = collections.defaultdict(list)
for r in csv.reader(io.open(f"{EXT}/Lexique383_v2/Lexique383_v2.csv", encoding="cp1252"), delimiter=";"):
    if r[0] == "1_ortho":
        continue
    # Lexique383_v2 pasó por una hoja de cálculo que convirtió «vrai»/«faux» en TRUE/FALSE: se restauran.
    r[0] = {"TRUE": "vrai", "FALSE": "faux"}.get(r[0], r[0]) if r[0] in ("TRUE", "FALSE") else r[0].replace("TRUE", "vrai")
    r[2] = {"TRUE": "vrai", "FALSE": "faux"}.get(r[2], r[2])
    row = {"ortho": nfc(r[0]), "phon": r[1], "lemme": nfc(r[2]), "cgram": r[3], "genre": r[4], "nombre": r[5],
           "freq": float((r[8] or "0").replace(",", ".")) + float((r[9] or "0").replace(",", ".")), "infover": r[10]}
    LEX[row["lemme"]].append(row)
    FORM[row["ortho"]].append(row)
IPAD = collections.defaultdict(set)
for line in open(f"{EXT}/ipa_fr.txt", encoding="utf-8"):
    w, ipas = line.rstrip("\n").split("\t")
    for p in ipas.split(","):
        IPAD[nfc(w)].add(ipa_norm(p))
UMF = collections.defaultdict(dict)
for line in open(f"{EXT}/fra/fra", encoding="utf-8"):
    p = line.rstrip("\n").split("\t")
    if len(p) == 3:
        UMF[nfc(p[0])].setdefault(frozenset(p[2].split(";")), set()).add(nfc(p[1]))
VB = "/usr/local/lib/python3.13/site-packages/mlconjug3/data/conjug_manager"
VERBS = json.load(open(f"{VB}/verbs-fr.json")); CONJ = json.load(open(f"{VB}/conjugation-fr.json"))
import importlib.util
_sp = importlib.util.spec_from_file_location("r", os.path.join(SRC, "fr", "fr_resolutions.py"))
_m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m); RES = _m.RESOLUTIONS
RANK = {w: i for i, w in enumerate(top_n_list("fr", 60000), 1)}
ETRE = {"aller", "venir", "partir", "sortir", "mourir", "rester", "arriver", "entrer", "naître", "tomber", "monter",
        "descendre", "passer", "retourner", "revenir", "devenir", "rentrer"}


def lx(w):
    """Lexique escribe œ como oe."""
    return w.replace("œ", "oe").replace("Œ", "Oe")


PN = [("1", "SG"), ("2", "SG"), ("3", "SG"), ("1", "PL"), ("2", "PL"), ("3", "PL")]
MAP = {("Indicatif", "Présent"): (["V", "IND", "PRS"], "ind:pre"), ("Indicatif", "Imparfait"): (["V", "IND", "PST", "IPFV"], "ind:imp"),
       ("Indicatif", "Passé Simple"): (["V", "IND", "PST", "PFV"], "ind:pas"), ("Indicatif", "Futur"): (["V", "IND", "FUT"], "ind:fut"),
       ("Conditionnel", "Présent"): (["V", "COND"], "cnd:pre"), ("Subjonctif", "Présent"): (["V", "SBJV", "PRS"], "sub:pre"),
       ("Subjonctif", "Imparfait"): (["V", "SBJV", "PST"], "sub:imp")}
LXP = {"1SG": "1s", "2SG": "2s", "3SG": "3s", "1PL": "1p", "2PL": "2p", "3PL": "3p"}


def lex_phon(form, lemma, infover=None):
    for r in FORM.get(lx(form), []):
        if r["lemme"] == lx(lemma) and (infover is None or infover in r["infover"]):
            return lexique_to_ipa(r["phon"])
    return None


def conjugate(lemma):
    info = VERBS.get(lemma)
    if not info:
        return []
    root, tpl = info["root"], CONJ[info["template"]]
    out = []
    for (mood, tense), (tags, lxtag) in MAP.items():
        for i, f in tpl.get(mood, {}).get(tense, []):
            if f is None:
                continue
            p, n = PN[i]
            out.append((tags + [p, n], root + f, f"{lxtag}:{LXP[p + n]}"))
    imp = tpl.get("Imperatif", {}).get("Imperatif Présent", [])
    for (i, f), (p, n) in zip(imp, [("2", "SG"), ("1", "PL"), ("2", "PL")]):
        if f:
            out.append((["V", "POS", "IMP", p, n], root + f, f"imp:pre:{LXP[p + n]}"))
    pp = tpl.get("Participe", {})
    if pp.get("Participe Présent"):
        out.append((["V.PTCP", "PRS"], root + pp["Participe Présent"], "par:pre"))
    if pp.get("Participe Passé"):
        for (i, f), tg in zip(pp["Participe Passé"], (["MASC", "SG"], ["MASC", "PL"], ["FEM", "SG"], ["FEM", "PL"])):
            if f:
                out.append((["V.PTCP", "PST"] + ([] if tg == ["MASC", "SG"] else tg), root + f, "par:pas"))
    return out


import glob
rows = [r for fp in sorted(glob.glob(os.path.join(SRC, "fr", "lexicon_*.txt")), key=lambda x: (0 if "pilot" in x else 1, x)) for r in read_pilot(fp, 7)]
rows = dedupe(rows)
lexemes, stats = [], collections.Counter()
for lemma, pos, gl, cats, ex, ex_es, note in rows:
    issues, checks, srcs, forms, extra = [], [], ["claude"], [], {}
    CG = {"noun": ("NOM",), "verb": ("VER", "AUX"), "adj": ("ADJ",), "adv": ("ADV",), "prep": ("PRE",), "conj": ("CON",),
          "pron": ("PRO:per", "PRO:dem", "PRO:ind", "PRO:int", "PRO:rel", "PRO:pos"), "det": ("ART:def", "ART:ind", "ADJ:pos", "ADJ:dem", "ADJ:ind", "ADJ:int"),
          "num": ("ADJ:num",), "interj": ("ONO",), "part": ("ADV",)}
    lrows = [r for r in LEX.get(lx(lemma), []) if r["cgram"] in CG[pos]]
    if lrows:
        srcs.append("lexique")
    else:
        issues.append("Lema no encontrado en Lexique con esta categoría")
    # --- IPA del lema: Lexique vs ipa-dict
    li = next((lexique_to_ipa(r["phon"]) for r in lrows if r["ortho"] == lx(lemma)), None)
    di = IPAD.get(lemma) or IPAD.get(lemma.lower())
    ipa = None
    soft = lambda p: ipa_norm(p).replace("ɛ", "e").replace("ɔ", "o").replace("œ", "ø").replace("ø", "ə").replace("ə", "")
    if li and di and ipa_norm(li) in di:
        ipa = li; srcs.append("ipadict_fr"); checks.append("IPA del lema coincide en Lexique e ipa-dict")
    elif li and di and soft(li) in {soft(x) for x in di}:
        ipa = sorted(di)[0]; srcs.append("ipadict_fr")
        if "ə" in li and "ə" not in ipa:
            ipa = li.replace("ə", "(ə)")
            checks.append(f"IPA: Lexique /{li}/ e ipa-dict /{sorted(di)[0]}/ difieren solo en la e caduca; se muestra /{ipa}/")
        else:
            checks.append(f"IPA: coincide salvo timbre de vocal media (Lexique /{li}/); se muestra la transcripción de diccionario /{ipa}/")
    elif li:
        ipa = li
        issues.append(f"IPA: Lexique /{li}/ ≠ ipa-dict {sorted(di) if di else '(sin entrada)'}")
    elif di:
        ipa = sorted(di)[0]
        issues.append("IPA solo en ipa-dict")
    if pos == "noun":
        g = collections.Counter(r["genre"] for r in lrows if r["genre"])
        if g:
            gg = g.most_common(1)[0][0]
            extra["gender"] = gg if len(g) == 1 else "mf"
        sg = next((r for r in lrows if r["ortho"] == lx(lemma)), None)
        pl = [r for r in lrows if r["nombre"] == "p" and r["ortho"] != lx(lemma)] or [r for r in lrows if r["nombre"] == "p"]
        fsg = {"form": lemma, "tags": ["N", "SG"], "ok": bool(sg)}
        if sg or ipa:
            fsg["ipa"] = lexique_to_ipa(sg["phon"]) if sg else ipa.strip("/")
        forms.append(fsg)
        if pl:
            p = max(pl, key=lambda r: r["freq"])
            pf = p["ortho"].replace("oe", "œ") if "œ" in lemma else p["ortho"]
            forms.append({"form": pf, "tags": ["N", "PL"], "ipa": lexique_to_ipa(p["phon"]), "ok": True})
        um = UMF.get(lemma, {})
        if um.get(frozenset(["N", "PL"])):
            srcs.append("unimorph_fra")
            u = um[frozenset(["N", "PL"])]
            if len(forms) > 1 and forms[1]["form"] not in u:
                issues.append(f"Plural: Lexique «{forms[1]['form']}» ≠ UniMorph «{', '.join(u)}»")
            elif len(forms) == 1:
                forms.append({"form": sorted(u)[0], "tags": ["N", "PL"], "ok": True})
    elif pos == "adj":
        for gn, nb, tags in (("m", "s", ["ADJ", "MASC", "SG"]), ("f", "s", ["ADJ", "FEM", "SG"]), ("m", "p", ["ADJ", "MASC", "PL"]), ("f", "p", ["ADJ", "FEM", "PL"])):
            cand = [r for r in lrows if r["genre"] in (gn, "") and r["nombre"] in (nb, "")]
            if cand:
                r = max(cand, key=lambda r: r["freq"])
                forms.append({"form": r["ortho"], "tags": tags, "ipa": lexique_to_ipa(r["phon"]), "ok": True})
            else:
                issues.append(f"Falta forma {';'.join(tags)} en Lexique")
    elif pos == "verb":
        conj = conjugate(lemma)
        if not conj:
            issues.append("Verbo ausente en Verbiste")
        srcs.append("mlconjug3")
        um = UMF.get(lemma, {})
        n_lx = n_um = n_umbad = n_single = 0
        variants_merged = 0
        for tags, f, lxtag in conj:
            ph = lex_phon(f, lemma, lxtag) or lex_phon(f, lemma)
            u = um.get(frozenset(tags))
            uok = (f in u) if u is not None else None
            ok = bool(ph) or bool(uok)
            n_lx += bool(ph); n_um += bool(uok); n_umbad += (uok is False)
            fo = {"form": f, "tags": tags, "ok": ok}
            if ph:
                fo["ipa"] = ph
            forms.append(fo)
            if uok is False:
                alt = sorted(u)[0]
                if f.replace("é", "è") == alt.replace("é", "è") or f.replace("ai", "ay") == alt.replace("ai", "ay"):
                    fo["form"] = f"{f}, {alt}"; fo["ok"] = True; fo.pop("ipa", None)
                    variants_merged += 1
                else:
                    issues.append(f"Verbiste «{f}» ≠ UniMorph «{', '.join(sorted(u))}» ({';'.join(tags)})")
            if not ok:
                n_single += 1  # forma regular de plantilla Verbiste sin atestación en corpus (sobre todo tiempos literarios)
        if variants_merged:
            checks.append(f"{variants_merged} formas con doble grafía admitida (ortografía reformada de 1990 o -ay-/-ai-); se muestran ambas")
        if um:
            srcs.append("unimorph_fra")
        checks.append(f"formas con pronunciación en Lexique: {n_lx}/{len(conj)}; coincidencias UniMorph: {n_um} (difieren {n_umbad}); solo Verbiste: {n_single}")
        extra["principal_parts"] = {"aux": "être" if lemma in ETRE else "avoir",
                                    "participe_passé": next((f for t, f, _ in conj if t == ["V.PTCP", "PST"]), ""),
                                    "groupe": "1" if lemma.endswith("er") and lemma != "aller" else ("2" if lemma in ("finir",) else "3")}
        if lemma == "passer":
            extra["principal_parts"]["aux"] = "avoir / être (intransitivo de movimiento)"
        stats["vforms"] += len(conj); stats["vlex"] += n_lx; stats["vum"] += n_um
    if forms and pos != "verb":
        checks.append(f"formas desde Lexique: {len(forms)}")
    res = RES.get(lemma, {})
    if res.get("_merge"):
        for i in list(issues):
            if i.startswith("Verbiste «"):
                issues.remove(i)
        for fo in forms:
            u = UMF.get(lemma, {}).get(frozenset(fo["tags"]))
            if u and fo["form"] not in u and all(len(x) > 3 for x in u) and not any(x.endswith("assen") for x in u):
                fo["form"] = fo["form"] + ", " + sorted(u)[0]; fo["ok"] = True; fo.pop("ipa", None)
        checks.append("Revisado: " + res["_merge"])
    for tags, f, ph in res.get("_add", []):
        forms = [x for x in forms if x["tags"] != tags] + [{"form": f, "tags": tags, "ipa": ph, "ok": True, "irregular": True}]
        lexemes and None
    if res.get("_add"):
        checks.append("Revisado: " + res["_add_why"])
        issues[:] = [i for i in issues if not any(";".join(t) in i for t, _, _ in res["_add"])]
    if res.get("_accept"):
        issues[:] = [i for i in issues if not (i.startswith("Lema no encontrado") or i.startswith("IPA solo") or i.endswith("(sin entrada)"))]
        checks.append("Revisado: " + res["_accept"])
    if res.get("_ipa"):
        ipa = res["_ipa"]; issues[:] = [i for i in issues if not i.startswith("IPA")]; checks.append("Revisado: " + res["_ipa_why"])
    for i in list(issues):
        k = next((k for k in res if not k.startswith("_") and k in i), None)
        if k:
            issues.remove(i); checks.append("Revisado: " + RES[lemma][k])
    rank = min([RANK.get(lemma, 10**6)] + [RANK.get(f["form"], 10**6) for f in forms])
    lexemes.append({
        "id": make_id("fr", lemma, pos), "lang": "fr", "lemma": lemma, **({"ipa": f"/{ipa}/"} if ipa else {}), "pos": pos,
        **extra, "irregular": False,
        "glosses_es": [g.strip() for g in gl.split(";")], "categories": [c.strip() for c in cats.split(",")],
        "cefr": cefr_from_rank(rank), "freq_rank": rank, "zipf": round(zipf_frequency(lemma, "fr"), 2),
        "forms": forms, **({"usage_notes": note} if note else {}),
        "examples": [{"text": ex, "es": ex_es}],
        "provenance": None, "_issues": issues, "_checks": checks, "_srcs": srcs,
    })
print(f"fr: {len(lexemes)} lexemas; verbos: {stats['vforms']} formas, con IPA de Lexique {stats['vlex']}, UniMorph {stats['vum']}")
pickle.dump((lexemes, set(FORM)), open(os.path.join(BUILD, "fr.stage1.pkl"), "wb"))
