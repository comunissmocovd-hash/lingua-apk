"""Construye build/el.json: léxico piloto del griego moderno."""
import sys, os, collections, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from lib import elot743, gr_strip
from morph_el import noun, adjective, verb, CASES
from wordfreq import zipf_frequency, top_n_list

spec = importlib.util.spec_from_file_location("irr", os.path.join(SRC, "el", "el_irregular.py"))
IRR = importlib.util.module_from_spec(spec); spec.loader.exec_module(IRR)

# --- fuentes externas
HUN = set()
for line in open(f"{EXT}/dictionaries_el_index.dic", encoding="utf-8"):
    HUN.add(nfc(line.split("/")[0].strip()))
UM = collections.defaultdict(dict)  # lemma -> frozenset(tags) -> set(forms)
for line in open(f"{EXT}/ell/ell", encoding="utf-8"):
    p = line.rstrip("\n").split("\t")
    if len(p) == 3:
        import re as _re
        forms = {nfc(_re.sub(r"\d", "", f).strip().replace("να ", "").replace("θα ", "")) for f in _re.split(r"[,/]", p[1]) for f in [f] if f.strip()}
        forms = {w for f in forms for w in (f.split() if len(f.split()) == 2 and all(len(x) > 3 for x in f.split()) else [f])}
        UM[nfc(p[0])][frozenset(p[2].split(";"))] = forms
spec2 = importlib.util.spec_from_file_location("res", os.path.join(SRC, "el", "el_resolutions.py"))
_r = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(_r); RES = _r.RESOLUTIONS
RANK = {w: i for i, w in enumerate(top_n_list("el", 60000), 1)}


def um_key(tags):
    t = set(tags) - {"IND", "ACT", "NPST"}
    if "IMP" in t:
        if "IPFV" in t:
            return None  # UniMorph-ell solo recoge el imperativo perfectivo
        t -= {"PFV"}
    return frozenset(t)


def variants(f):
    return [v.strip() for v in f.split(",") if v.strip()]


def in_hun(f):
    return all(w in HUN or w.lower() in HUN for v in variants(f) for w in v.split())


def form_rank(forms):
    rs = [RANK.get(v.replace("ς", "σ"), RANK.get(v, 10**6)) for f in forms for v in variants(f)]
    return min(rs) if rs else 10**6


import glob
from infer_el import infer_noun, infer_adj, infer_verb
GEN = {"m-os": "m", "m-as": "m", "m-is": "m", "m-as-ad": "m", "m-is-ad": "m", "m-es-ad": "m", "m-ous-ad": "m",
       "f-a": "f", "f-a-ad": "f", "f-i": "f", "f-i-eis": "f", "f-os": "f", "n-o": "n", "n-i": "n", "n-ma": "n", "n-os": "n"}


def gender_of(cls, pp, inferred, lemma):
    if pp.get("gender"):
        return pp["gender"]
    if cls == "IRR":
        return IRR.NOUNS.get(lemma, ("n",))[0]
    return inferred or GEN.get(cls, "n")


rows = [r for f in sorted(glob.glob(os.path.join(SRC, "el", "lexicon_*.txt"))) for r in read_pilot(f, 9)]
rows = dedupe(rows)
lexemes, stats = [], collections.Counter()
all_forms = set()
for lemma, pos, cls, params, gl, cats, ex, ex_es, note in rows:
    pp = parse_params(params)
    forms, issues, checks = [], [], []
    srcs = ["claude"]
    inferred_gender = None
    if not cls and pos == "noun":
        r = infer_noun(lemma, HUN)
        if r:
            cls = r["cls"]; pp = {**r["opts"], **pp}; inferred_gender = r["gender"]
            checks.append(f"clase {cls} deducida automáticamente (formas en Hunspell: {r['score_all']:.0%})")
        else:
            issues.append("No se pudo deducir la clase flexiva")
    elif not cls and pos == "adj":
        r = infer_adj(lemma, HUN)
        if r:
            cls = r["cls"]; checks.append(f"clase {cls} deducida automáticamente ({r['score']:.0%} en Hunspell)")
        else:
            issues.append("No se pudo deducir la clase flexiva")
    elif pos == "verb" and cls != "IRR":
        r = infer_verb(lemma, HUN)
        if r:
            if not cls:
                cls = r["cls"]
            added = {k: v for k, v in r["pp"].items() if k not in pp and not (k == "aor" and "aor" in pp)}
            if "aor" in pp or pp.get("noaor"):
                added.pop("aor", None)
            if pp.get("noinfer"):
                added = {}
            pp = {**added, **pp}
            if added:
                checks.append("partes deducidas y confirmadas en Hunspell: " + ", ".join(f"{k}={v}" for k, v in added.items() if v is not True) + (" (voz pasiva)" if added.get("pres_pass") else ""))
        if cls in ("A", "B1", "B2") and not pp.get("aor") and not pp.get("noaor") and lemma not in IRR.VERBS:
            issues.append("Aoristo no deducible: requiere revisión manual")
    if pos == "noun":
        if cls == "IRR":
            g, sg, pl = IRR.NOUNS[lemma]
            F = {(c, "SG"): f for c, f in zip(CASES, sg.split())}
            F.update({(c, "PL"): f for c, f in zip(CASES, pl.split())})
        else:
            try:
                F = noun(lemma, cls, pp)
            except Exception as e:
                F = {}; issues.append(f"Error al generar el paradigma: {e}")
        for (c, n), f in F.items():
            forms.append({"form": f, "tags": ["N", c, n]})
    elif pos == "adj":
        if cls == "IRR":
            F = {}
            for g, (sg, pl) in IRR.ADJ[lemma].items():
                F.update({(g, c, "SG"): f for c, f in zip(CASES, sg.split())})
                F.update({(g, c, "PL"): f for c, f in zip(CASES, pl.split())})
        else:
            try:
                F = adjective(lemma, cls, pp)
            except Exception as e:
                F = {}; issues.append(f"Error al generar el paradigma: {e}")
        for (g, c, n), f in F.items():
            forms.append({"form": f, "tags": ["ADJ", c, n, g]})
    elif pos == "verb":
        pp = dict(pp)
        pp["override"] = IRR.VERBS.get(lemma, {})
        if pp.get("aor_pass") is not None or pp.get("pres_pass"):
            pass
        for t, f in verb(lemma, cls, pp):
            forms.append({"form": f, "tags": t.split(";")})
    # --- validación de formas
    n_ok = n_bad = n_um_ok = n_um_bad = 0
    unconf = []
    um = UM.get(lemma, {})
    for fo in forms:
        f = fo["form"]
        all_forms.update(w for v in variants(f) for w in v.split())
        h = in_hun(f)
        k = um_key(fo["tags"])
        u = um.get(k) if k else None
        uok = None
        if u is not None:
            uok = bool(set(variants(f)) & u)
            n_um_ok += uok; n_um_bad += (not uok)
        fo["ok"] = bool(h or uok)
        if fo["ok"]:
            n_ok += 1
        else:
            n_bad += 1
            unconf.append(f"{f} ({';'.join(fo['tags'])})")
        if u is not None and not uok:
            issues.append(f"Discrepancia con UniMorph en {';'.join(fo['tags'])}: generado «{f}», UniMorph «{', '.join(sorted(u))}»")
        if lemma in IRR.IRREGULAR and lemma in IRR.VERBS and ";".join(fo["tags"]) in IRR.VERBS[lemma]:
            fo["irregular"] = True
        fo["translit"] = elot743(variants(f)[0])
    if unconf:
        if n_ok / len(forms) >= 0.9:
            checks.append(f"{len(unconf)} formas regulares sin atestiguar en las fuentes: " + "; ".join(unconf[:6]))
        else:
            issues += [f"Forma no confirmada por Hunspell ni UniMorph: {u}" for u in unconf]
    if forms:
        srcs.append("hunspell_el")
        checks.append(f"formas confirmadas por Hunspell/UniMorph: {n_ok}/{len(forms)}")
        if um:
            srcs.append("unimorph_ell")
            checks.append(f"celdas cotejadas con UniMorph: {n_um_ok} coinciden, {n_um_bad} difieren")
    if not forms and pos not in ("noun", "adj", "verb"):
        if lemma in HUN:
            srcs.append("hunspell_el"); checks.append("lema presente en Hunspell")
        else:
            issues.append("Lema no encontrado en Hunspell")
    res = RES.get(lemma, {})
    kept = []
    for i in issues:
        key = next((k for k in res if k in i), None)
        if key:
            checks.append(f"Revisado: {res[key]}")
        else:
            kept.append(i)
    issues[:] = kept
    stats["forms"] += len(forms); stats["forms_ok"] += n_ok; stats["um_ok"] += n_um_ok; stats["um_bad"] += n_um_bad
    # --- frecuencia
    rank = form_rank([lemma] + [fo["form"] for fo in forms]) if forms else form_rank([lemma])
    z = round(zipf_frequency(lemma, "el"), 2)
    lexemes.append({
        "id": make_id("el", lemma, pos), "lang": "el", "lemma": lemma, "translit": elot743(lemma), "pos": pos,
        **({"gender": gender_of(cls, pp, inferred_gender, lemma)} if pos == "noun" else {}),
        **({"inflection_class": cls} if cls and cls != "IRR" else {}),
        "irregular": lemma in IRR.IRREGULAR or any(fo.get("irregular") for fo in forms),
        **({"principal_parts": {k: v for k, v in pp.items() if k in ("aor", "aor_pass", "part", "dep_stem")}} if pos == "verb" else {}),
        "glosses_es": [g.strip() for g in gl.split(";")],
        "categories": [c.strip() for c in cats.split(",")],
        "cefr": cefr_from_rank(rank), "freq_rank": rank, "zipf": z,
        "forms": forms,
        **({"usage_notes": note} if note else {}),
        "examples": [{"text": ex, "es": ex_es, "translit": " ".join(elot743(t) for t in ex.split())}],
        "provenance": None, "_issues": issues, "_checks": checks, "_srcs": srcs,
    })
print(f"el: {len(lexemes)} lexemas, {stats['forms']} formas, confirmadas {stats['forms_ok']}, UniMorph ok/dif {stats['um_ok']}/{stats['um_bad']}")
import pickle; pickle.dump((lexemes, all_forms | HUN), open(os.path.join(BUILD, "el.stage1.pkl"), "wb"))
