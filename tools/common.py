"""Piezas comunes del pipeline de contenido."""
import json, re, os, datetime, unicodedata as ud

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXT = "/home/claude/ext"
BUILD = os.path.join(ROOT, "build")
SRC = os.path.join(ROOT, "content", "src")
os.makedirs(BUILD, exist_ok=True)

POS_CODE = {"noun": "n", "verb": "v", "adj": "a", "adv": "r", "pron": "p", "prep": "s", "conj": "c",
            "num": "m", "part": "t", "interj": "i", "det": "d"}


def nfc(s):
    return ud.normalize("NFC", s) if s else s


def read_pilot(path, n_fields):
    rows = []
    for ln, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        parts = [nfc(p.strip()) for p in line.split("|")]
        if len(parts) != n_fields:
            raise SystemExit(f"{path}:{ln}: {len(parts)} campos (esperados {n_fields}): {line[:80]}")
        rows.append(parts)
    return rows


def dedupe(rows, pos_idx=1):
    """Elimina entradas repetidas (mismo lema y categoría); conserva la primera."""
    seen, out, dup = set(), [], []
    for r in rows:
        k = (r[0], r[pos_idx])
        if k in seen:
            dup.append(r[0])
            continue
        seen.add(k)
        out.append(r)
    if dup:
        print(f"  duplicados omitidos ({len(dup)}): {', '.join(dup)}")
    return out


def parse_params(s):
    d = {}
    for kv in filter(None, s.split(";")):
        k, v = kv.split("=", 1)
        d[k.strip()] = True if v.strip() == "1" else v.strip()
    return d


def cefr_from_rank(rank):
    """Heurística documentada (no oficial): banda de frecuencia -> nivel orientativo."""
    if rank <= 800: return "A1"
    if rank <= 1600: return "A2"
    if rank <= 3000: return "B1"
    if rank <= 4500: return "B2"
    return "C1"


def cefr_from_zipf(z):
    """Heurística documentada (no oficial): frecuencia agregada del lema (escala Zipf) -> nivel orientativo."""
    if z >= 5.0: return "A1"
    if z >= 4.5: return "A2"
    if z >= 4.0: return "B1"
    if z >= 3.5: return "B2"
    return "C1"


def lemma_zipf(lang, lemma, forms):
    """Zipf de la suma de frecuencias de todas las formas distintas (sin dobles conteos)."""
    import math
    from wordfreq import word_frequency
    seen, tot = set(), 0.0
    for f in [lemma] + forms:
        for v in f.split(","):
            v = v.strip()
            w = v.split()[-1] if v else v
            if lang == "ru":
                import unicodedata as _u
                w = _u.normalize("NFC", _u.normalize("NFD", w).replace("\u0301", ""))
            if w and w.lower() not in seen:
                seen.add(w.lower()); tot += word_frequency(w, lang)
    return round(math.log10(tot * 1e9), 2) if tot > 0 else 0.0


TOKEN_RE = re.compile(r"[^\W\d_]+(?:['’́][^\W\d_]*)*", re.UNICODE)


def tokens(text):
    return TOKEN_RE.findall(text)


def make_id(lang, lemma, pos, n=1):
    return f"{lang}:{lemma}:{pos}:{n}"


def provenance(sources, checks, issues, ai=False, verified_by=2):
    if issues:
        st = "pending"
    elif ai:
        st = "ai_draft"
    elif len(sources) >= verified_by:
        st = "verified"
    else:
        st = "single_source"
    d = {"status": st, "sources": sorted(set(sources)), "checks": checks}
    if issues:
        d["issues"] = issues
    return d


def write_pack(lang, sources, lexemes, grammar=(), tables=(), preps=(), expressions=()):
    pack = {"schema_version": 1, "lang": lang,
            "generated_at": datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat(),
            "sources": sources, "lexemes": lexemes, "expressions": list(expressions),
            "grammar_topics": list(grammar), "tables": list(tables), "preposition_governance": list(preps)}
    path = os.path.join(BUILD, f"{lang}.json")
    json.dump(pack, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return path


SOURCES = {
    "wordfreq": {"id": "wordfreq", "name": "wordfreq 3.x (Speer et al.)", "url": "https://github.com/rspeer/wordfreq", "license": "CC BY-SA 4.0 (datos)"},
    "hunspell_el": {"id": "hunspell_el", "name": "Diccionario ortográfico el_GR (ELSPA) vía wooorm/dictionaries", "url": "https://github.com/wooorm/dictionaries", "license": "GPL/LGPL/MPL (tri-licencia)"},
    "unimorph_ell": {"id": "unimorph_ell", "name": "UniMorph — griego moderno", "url": "https://github.com/unimorph/ell", "license": "CC BY-SA 3.0"},
    "openrussian": {"id": "openrussian", "name": "OpenRussian.org (Badestrand/russian-dictionary)", "url": "https://github.com/Badestrand/russian-dictionary", "license": "CC BY-SA 4.0"},
    "opencorpora": {"id": "opencorpora", "name": "OpenCorpora vía pymorphy3", "url": "https://github.com/no-plagiarism/pymorphy3", "license": "CC BY-SA 3.0 (diccionario)"},
    "lexique": {"id": "lexique", "name": "Lexique 3.83 (New & Pallier)", "url": "http://www.lexique.org", "license": "CC BY-SA 4.0"},
    "ipadict_fr": {"id": "ipadict_fr", "name": "ipa-dict fr_FR (open-dict-data)", "url": "https://github.com/open-dict-data/ipa-dict", "license": "MIT"},
    "mlconjug3": {"id": "mlconjug3", "name": "mlconjug3 (tablas de conjugación francesas)", "url": "https://github.com/Ars-Linguistica/mlconjug3", "license": "MIT"},
    "unimorph_fra": {"id": "unimorph_fra", "name": "UniMorph — francés", "url": "https://github.com/unimorph/fra", "license": "CC BY-SA 3.0"},
    "claude": {"id": "claude", "name": "Redacción propia (IA) — glosas, ejemplos, notas", "license": "—", "note": "Validado automáticamente; revisión humana no realizada"},
}
