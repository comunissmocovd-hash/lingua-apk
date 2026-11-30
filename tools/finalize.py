"""Etapa 2 (todos los idiomas): valida ejemplos, acentúa ejemplos rusos, calcula procedencia,
añade gramática y escribe build/<lang>.json validado contra el esquema."""
import hashlib
import sys, os, pickle, json, collections, re
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from lib import ru_strip, ru_from_apostrophe, ru_vowels, iso9, elot743, ru_count_stress
import jsonschema
import pymorphy3

SCHEMA = json.load(open(os.path.join(ROOT, "content", "schema", "content.schema.json")))
M = pymorphy3.MorphAnalyzer()


def ContentNorm(s):
    import unicodedata as _u
    return "".join(c for c in _u.normalize("NFD", s.lower().replace("'", "")) if _u.category(c) != "Mn")


def form_set(lex):
    s = {lex["lemma"].lower()}
    for f in lex.get("forms", []):
        for v in f["form"].split(","):
            for w in v.split():
                s.add(w.strip().lower())
    return s


RU_CONTEXT = {}
_cx = os.path.join(ROOT, "content", "src", "ru", "stress_context.tsv")
if os.path.exists(_cx):
    for _l in open(_cx, encoding="utf-8"):
        if _l.strip() and not _l.startswith("#"):
            _s, _w, _f = _l.rstrip("\n").split("\t")
            RU_CONTEXT[(_s.strip(), _w.strip().lower())] = _f.strip()
RU_CONTEXT_USED = set()
MANUAL_STRESS = {}
_ms = os.path.join(ROOT, "content", "src", "ru", "stress_extra.txt")
if os.path.exists(_ms):
    for _l in open(_ms, encoding="utf-8"):
        _l = _l.strip()
        if _l and not _l.startswith("#"):
            for _w in _l.split():
                _s = ru_from_apostrophe(_w)
                MANUAL_STRESS[ru_strip(_s).lower().replace("ё", "е")] = _s


def ru_disambiguate(tok, cands, tagged):
    """Elige el acento según el análisis morfológico más probable de pymorphy3."""
    low = tok.lower().replace("ё", "е")
    for p in M.parse(low)[:1]:
        gr = set(p.tag.grammemes)
        nf = p.normal_form.replace("ё", "е")
        hits = {s for s, lem, g in tagged.get(low, []) if lem.replace("ё", "е") == nf and g <= gr}
        if len(hits) == 1:
            return next(iter(hits))
        if p.tag.POS in ("ADVB", "PREP", "CONJ", "PRCL", "PRED"):
            hits = {s for s, lem, g in tagged.get(low, []) if not g and lem.replace("ё", "е") == nf}
            if len(hits) == 1:
                return next(iter(hits))
    return None


def ru_stress_example(text, STRESS, extra):
    """Acentúa cada palabra: índice sin ambigüedad, diccionario manual o análisis morfológico. Devuelve (texto, ambiguas)."""
    tagged = STRESS.get("tagged", {}) if isinstance(STRESS, dict) and "tagged" in STRESS else {}
    STRESS = STRESS.get("stress", STRESS) if isinstance(STRESS, dict) and "stress" in STRESS else STRESS
    amb, out = [], []
    for tok in re.split(r"([^\w']+)", text):
        if not tok or not re.match(r"[А-Яа-яЁё']", tok):
            out.append(tok); continue
        if "'" in tok:  # acento puesto a mano en la fuente
            out.append(ru_from_apostrophe(tok)); continue
        low = tok.lower()
        if (text.strip(), low) in RU_CONTEXT:
            c = RU_CONTEXT[(text.strip(), low)]
            RU_CONTEXT_USED.add((text.strip(), low))
            out.append(c if tok.islower() or c[0].isupper() else c[0].upper() + c[1:])
            continue
        if ru_vowels(low) <= 1 or "ё" in low:
            out.append(tok); continue
        if low.replace("ё", "е") in MANUAL_STRESS:
            c = MANUAL_STRESS[low.replace("ё", "е")]
            out.append(c if tok.islower() else c[0].upper() + c[1:])
            continue
        cands = set(STRESS.get(low.replace("ё", "е"), set())) | extra.get(low, set())
        cands = {c for c in cands if ru_vowels(c) > 1}
        if any(ru_count_stress(c) == 1 for c in cands):
            cands = {c for c in cands if ru_count_stress(c) == 1}
        if len(cands) > 1:
            d = ru_disambiguate(tok, cands, tagged)
            if d:
                cands = {d}
        if len(cands) == 1:
            c = next(iter(cands))
            out.append(c if tok.islower() else c[0].upper() + c[1:])
        else:
            amb.append(f"{tok} ({' / '.join(sorted(cands)) or 'sin datos'})")
            out.append(tok)
    return "".join(out), amb


def tokens_ok(lang, text, known):
    bad = []
    for t in tokens(text):
        t2 = t.lower().strip("'’")
        if lang == "fr":
            if t[0].isupper() and t2 not in known:  # nombre propio
                continue
            t2 = t2.replace("œ", "oe")
            if t2 in known:
                continue
            parts = [p for p in re.split(r"['’-]", t2) if p]
            for p in parts:
                if p not in known and p not in ("t", "ce", "je", "j", "l", "d", "n", "qu", "s", "c", "m"):
                    bad.append(p)
        elif lang == "ru":
            plain = ru_strip(t2).replace("ё", "е").replace("'", "")
            if plain in ("нибудь", "либо", "то", "таки", "ка"):  # partículas tras guion (кто-нибудь, что-то)
                continue
            if not M.word_is_known(plain):
                bad.append(t)
        else:
            t2, tn = el_norm(t2), el_norm(t)
            if t2 not in known and tn not in known and t2.capitalize() not in known:
                bad.append(t)
    return bad


def el_norm(t):
    """Quita la segunda tilde que añade un enclítico (οικογένειά μου -> οικογένεια)."""
    from lib import G_ACC
    idx = [i for i, ch in enumerate(t) if ch in G_ACC]
    if len(idx) == 2:
        i = idx[1]
        t = t[:i] + G_ACC[t[i]] + t[i + 1:]
    return t


def _unused():
    bad = []
    return bad


def finalize(lang, grammar_mod=None):
    lexemes, aux = pickle.load(open(os.path.join(BUILD, f"{lang}.stage1.pkl"), "rb"))
    used = set()
    # índice de formas acentuadas de los propios lexemas rusos (incluye correcciones manuales)
    extra = collections.defaultdict(set)
    if lang == "ru":
        for lx in lexemes:
            for f in lx.get("forms", []):
                for v in f["form"].split(","):
                    v = v.strip()
                    if v:
                        extra[ru_strip(v).lower()].add(v)
    stats = collections.Counter()
    for lx in lexemes:
        issues, checks, srcs = lx.pop("_issues"), lx.pop("_checks"), lx.pop("_srcs")
        fs = form_set(lx)
        for ex in lx["examples"]:
            ex_issues, ex_checks = [], []
            toks = [t.lower().replace("'", "") if lang == "ru" else t.lower() for t in tokens(ex["text"])]
            if lang == "el":
                toks = [el_norm(t) for t in toks]
            toks_plain = {ru_strip(t).replace("ё", "е") for t in toks} if lang == "ru" else set(toks)
            fs_plain = {ru_strip(f).replace("ё", "е") for f in fs} if lang == "ru" else fs
            if lang == "fr":
                toks_plain = {p for t in toks for p in re.split(r"['’-]", t) if p} | set(toks)
            hit = toks_plain & fs_plain
            if not hit and ContentNorm(lx["lemma"]) in ContentNorm(ex["text"]):
                hit = {lx["lemma"]}
            if hit:
                ex["highlight"] = sorted(hit, key=len, reverse=True)[0]
                ex_checks.append("contiene una forma del lema")
            else:
                ex_issues.append("El ejemplo no contiene ninguna forma reconocida del lema")
            known = aux if lang != "ru" else None
            bad = tokens_ok(lang, ex["text"], known if lang != "ru" else None)
            if bad:
                ex_issues.append("Palabras no reconocidas por el diccionario de control: " + ", ".join(bad))
            else:
                ex_checks.append("todas las palabras existen en el diccionario de control")
            if lang == "ru":
                txt, amb = ru_stress_example(ex["text"], aux, extra)
                ex["text"] = txt
                ex["translit"] = iso9(txt)
                if amb:
                    ex_issues.append("Acento no resuelto automáticamente: " + "; ".join(amb))
                else:
                    ex_checks.append("acentos añadidos automáticamente sin ambigüedad")
            ex["provenance"] = provenance(["claude"], ex_checks, ex_issues, ai=True)
            stats["ex"] += 1; stats["ex_ok"] += not ex_issues
        checks.append("glosas, notas y ejemplos: redacción propia (IA)")
        note = lx.get("usage_notes", "")
        if re.search(r"[Ii]rregular|[Ss]upletiv|[Ii]mparisílabo", note):
            lx["irregular"] = True
            lx["irregularity_note"] = note
        if lang == "fr" and lx["pos"] == "verb" and lx.get("principal_parts", {}).get("groupe") == "3":
            lx["irregular"] = True
            lx.setdefault("irregularity_note", "Verbo del tercer grupo (conjugación irregular).")
        lz = lemma_zipf(lang, lx["lemma"], [fm["form"] for fm in lx.get("forms", [])])
        lx["zipf"] = lz
        lx["cefr"] = cefr_from_zipf(lz)
        checks.append(f"nivel orientativo por frecuencia agregada del lema (Zipf {lz})")
        ext = [s for s in srcs if s != "claude"]
        st = "pending" if issues else ("verified" if len(ext) >= 2 else ("single_source" if ext else "ai_draft"))
        lx["provenance"] = {"status": st, "sources": sorted(set(srcs)), "checks": checks, **({"issues": issues} if issues else {})}
        stats[st] += 1
        n = 1
        while lx["id"] in used:
            n += 1; lx["id"] = lx["id"].rsplit(":", 1)[0] + f":{n}"
        used.add(lx["id"])
    # --- expresiones, refranes, colocaciones y argot
    import glob as _g
    exprs, seen_expr = [], set()
    for fp in sorted(_g.glob(os.path.join(ROOT, "content", "src", lang, "expressions_*.txt"))):
        for i, r in enumerate(read_pilot(fp, 7)):
            kind, text, lit, meaning, reg, ex, ex_es = r
            if (kind, text.strip().rstrip(".").lower()) in seen_expr:
                continue  # duplicado entre ficheros: se conserva la primera entrada
            seen_expr.add((kind, text.strip().rstrip(".").lower()))
            iss, chk = [], []
            bad = tokens_ok(lang, text + " " + ex, aux if lang != "ru" else None)
            if bad:
                iss.append("Palabras no reconocidas: " + ", ".join(bad))
            else:
                chk.append("todas las palabras existen en el diccionario de control")
            e = {"id": f"{lang}:expr:{kind}:" + hashlib.sha1(text.encode("utf-8")).hexdigest()[:10], "lang": lang, "kind": kind, "text": text,
                 "literal_es": lit, "meaning_es": meaning, "register": reg if reg in ("neutral", "coloquial", "vulgar", "formal", "juvenil") else "neutral",
                 "example": {"text": ex, "es": ex_es}}
            if lang == "ru":
                e["text"], a1 = ru_stress_example(text, aux, extra)
                e["example"]["text"], a2 = ru_stress_example(ex, aux, extra)
                e["translit"] = iso9(e["text"])
                if a1 or a2:
                    iss.append("Acento no resuelto: " + "; ".join(a1 + a2))
            elif lang == "el":
                e["translit"] = " ".join(elot743(t) for t in text.split())
            e["provenance"] = provenance(["claude"], chk, iss, ai=True)
            exprs.append(e)
    if exprs:
        okn = sum(1 for e in exprs if e["provenance"]["status"] != "pending")
        print(f"  expresiones: {len(exprs)} (sin avisos {okn})")
        for e in exprs:
            for i in e["provenance"].get("issues", []):
                print("   ·", e["text"], "::", i)
    grammar, tables, preps = [], [], []
    if grammar_mod:
        grammar, tables, preps = grammar_mod.build(lexemes)
    # --- validación de ejemplos de gramática y preposiciones
    gbad = 0
    from lib import ru_count_stress
    if lang == "ru":  # acentuación automática también en las formas correctas de los errores frecuentes
        for item in grammar:
            for er in item.get("common_errors", []):
                if "\u0301" not in er["right"]:
                    t, a = ru_stress_example(er["right"], aux, extra)
                    if not a:
                        er["right"] = t
    for item in list(grammar) + list(preps):
        for ex in item.get("examples", []):
            amb = []
            if lang == "ru" and "\u0301" not in ex["text"]:
                ex["text"], amb = ru_stress_example(ex["text"], aux, extra)
            bad = tokens_ok(lang, ex["text"], aux if lang != "ru" else None)
            bad += amb
            if lang == "ru":
                bad += [w for w in re.findall(r"[А-Яа-яЁё\u0301]+", ex["text"]) if ru_vowels(w) > 1 and ru_count_stress(w) != 1 and w not in ("нибудь", "либо")]
            if bad:
                gbad += 1
                ex.setdefault("provenance", {"status": "ai_draft", "sources": ["claude"]})
                ex["provenance"]["status"] = "pending"
                ex["provenance"]["issues"] = ["Revisar: " + ", ".join(bad)]
                print("  gramática:", lang, ex["text"], "→", bad)
    srcs = sorted({s for lx in lexemes for s in lx["provenance"]["sources"]} | {"claude"})
    path = write_pack(lang, [SOURCES[s] for s in srcs], lexemes, grammar, tables, preps, exprs)
    pack = json.load(open(path))
    jsonschema.validate(pack, SCHEMA)
    print(f"{lang}: esquema OK · lexemas {len(lexemes)} · estados {dict((k, stats[k]) for k in ('verified', 'single_source', 'ai_draft', 'pending'))} · ejemplos sin avisos {stats['ex_ok']}/{stats['ex']}")
    return pack


if __name__ == "__main__":
    import importlib
    for lang in sys.argv[1:] or ["el", "ru", "fr"]:
        try:
            gm = importlib.import_module(f"grammar_{lang}")
        except ModuleNotFoundError:
            gm = None
        finalize(lang, gm)
    unused = set(RU_CONTEXT) - RU_CONTEXT_USED
    if unused and ("ru" in (sys.argv[1:] or ["ru"])):
        print("AVISO: correcciones de acento no aplicadas:", sorted(unused))
