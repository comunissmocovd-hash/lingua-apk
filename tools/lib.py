"""Utilidades compartidas: acentuación griega, transliteraciones, IPA francés."""
import unicodedata as ud
import re

ACUTE = "́"

# ---------------------------------------------------------------- griego
G_ACC = {"ά": "α", "έ": "ε", "ή": "η", "ί": "ι", "ό": "ο", "ύ": "υ", "ώ": "ω", "ΐ": "ϊ", "ΰ": "ϋ"}
G_ADD = {v: k for k, v in G_ACC.items()}
G_VOW = set("αεηιουωϊϋ")


def gr_strip(s: str) -> str:
    return "".join(G_ACC.get(c, c) for c in s)


def gr_nuclei(word: str, accented_idx=()):
    """Devuelve una lista de (inicio, fin) de núcleos silábicos de una palabra SIN acentos.
    Dígrafos αι ει οι ου υι = un núcleo; αυ ευ ηυ: υ consonántica -> núcleo = vocal.
    ι/υ átonas tras consonante y ante vocal (sinizesis: παιδιά, καρδιά) no cuentan como núcleo."""
    w = word
    out, i = [], 0
    n = len(w)
    while i < n:
        c = w[i]
        if c not in G_VOW:
            i += 1
            continue
        two = w[i:i + 2]
        if two in ("αι", "ει", "οι", "ου", "υι"):
            out.append((i, i + 2)); i += 2; continue
        if two in ("αυ", "ευ", "ηυ"):
            out.append((i, i + 2)); i += 2; continue
        # sinizesis: ι + vocal tras consonante
        if c == "ι" and i not in accented_idx and i + 1 < n and w[i + 1] in G_VOW and i > 0 and w[i - 1] not in G_VOW:
            i += 1; continue
        out.append((i, i + 1)); i += 1
    return out


def gr_accent_pos(word: str):
    """Sílaba acentuada contada desde el final (1 = última). None si no hay acento."""
    plain = gr_strip(word)
    acc = tuple(j for j, ch in enumerate(word) if ch in G_ACC)
    for k, (a, b) in enumerate(reversed(gr_nuclei(plain, acc)), 1):
        if any(word[j] in G_ACC for j in range(a, b)):
            return k
    # acento sobre ι de sinizesis (p.ej. ποιά -> no estándar) se ignora
    return None


def gr_put_accent(word: str, pos_from_end: int) -> str:
    """Quita acentos y pone tilde en la sílaba pos_from_end (1 = última)."""
    plain = gr_strip(word)
    nuc = gr_nuclei(plain)
    if not nuc:
        return plain
    pos = min(pos_from_end, len(nuc))
    a, b = nuc[-pos]
    if b - a == 2:
        seg = plain[a:b]
        tgt = a + 1 if seg in ("αι", "ει", "οι", "ου", "υι", "αυ", "ευ", "ηυ") else a
    else:
        tgt = a
    ch = plain[tgt]
    return plain[:tgt] + G_ADD.get(ch, ch) + plain[tgt + 1:]


def gr_nsyl(word: str) -> int:
    return len(gr_nuclei(gr_strip(word)))


def gr_needs_accent(word: str) -> bool:
    return gr_nsyl(word) > 1


_ELOT_DI = [("ου", "ou"), ("αι", "ai"), ("ει", "ei"), ("οι", "oi"), ("υι", "yi"),
            ("γγ", "ng"), ("γξ", "nx"), ("γχ", "nch"), ("θ", "th"), ("χ", "ch"), ("ψ", "ps")]
_ELOT_1 = dict(zip("αβγδεζηικλμνξοπρστυφω", ["a", "v", "g", "d", "e", "z", "i", "i", "k", "l", "m", "n", "x", "o", "p", "r", "s", "t", "y", "f", "o"]))
_ELOT_1["ς"] = "s"; _ELOT_1["ϊ"] = "i"; _ELOT_1["ϋ"] = "y"
_VOICELESS = set("θκξπστφχψς")


def elot743(word: str) -> str:
    """Transliteración ELOT 743 (tipo 2) con la vocal tónica marcada con tilde aguda."""
    w = word.lower()
    acc = None
    plain = ""
    for c in w:
        if c in G_ACC:
            acc = len(plain); plain += G_ACC[c]
        else:
            plain += c
    out, marks, i = [], [], 0
    while i < len(plain):
        start = len("".join(out))
        tok = None
        if plain[i:i + 2] in ("αυ", "ευ", "ηυ"):
            nxt = plain[i + 2:i + 3]
            v = "f" if (nxt == "" or nxt in _VOICELESS or not nxt.isalpha()) else "v"
            tok = {"α": "a", "ε": "e", "η": "i"}[plain[i]] + v; L = 2
        elif plain[i:i + 2] == "μπ":
            tok = "b" if (i == 0 or not plain[i - 1].isalpha()) else "mp"; L = 2
        elif plain[i:i + 2] == "ντ":
            tok = "d" if (i == 0 or not plain[i - 1].isalpha()) else "nt"; L = 2
        else:
            for g, r in _ELOT_DI:
                if plain.startswith(g, i):
                    tok, L = r, len(g); break
            if tok is None:
                tok, L = _ELOT_1.get(plain[i], plain[i]), 1
        if acc is not None and i <= acc < i + L:
            # vocal tónica: primera vocal latina del token correspondiente a la letra acentuada
            off = acc - i
            vidx = [k for k, ch in enumerate(tok) if ch in "aeiouy"]
            if vidx:
                k = vidx[min(off, len(vidx) - 1)] if len(vidx) > 1 else vidx[0]
                if tok in ("ai", "ei", "oi", "yi", "ou"):
                    k = vidx[-1]
                marks.append(start + k)
        out.append(tok); i += L
    s = "".join(out)
    for m in sorted(marks, reverse=True):
        s = s[:m + 1] + ACUTE + s[m + 1:]
    return ud.normalize("NFC", s)


# ---------------------------------------------------------------- ruso
def ru_from_apostrophe(s: str) -> str:
    """OpenRussian marca el acento con un apóstrofo tras la vocal: челове'к -> челове́к"""
    return ud.normalize("NFC", s.replace("'", ACUTE)) if s else s


def ru_strip(s: str) -> str:
    return ud.normalize("NFC", ud.normalize("NFD", s).replace(ACUTE, "")) if s else s


_ISO9 = dict(zip("абвгдежзийклмнопрстуфхцчшщъыьэюя",
                 ["a", "b", "v", "g", "d", "e", "ž", "z", "i", "j", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u", "f", "h", "c", "č", "š", "ŝ", "ʺ", "y", "ʹ", "è", "û", "â"]))
_ISO9["ё"] = "ë"


def iso9(s: str) -> str:
    """ISO 9:1995 conservando la tilde de acento."""
    s = ud.normalize("NFC", s.lower())
    out = []
    for c in s:
        if c == ACUTE:
            out.append(ACUTE)
        elif c == "̈":  # diéresis (ё descompuesta)
            out.append("̈")
        else:
            out.append(_ISO9.get(c, c))
    return ud.normalize("NFC", "".join(out))


def ru_count_stress(s: str) -> int:
    d = ud.normalize("NFD", s)
    return d.count(ACUTE) + s.count("ё")


RU_VOW = set("аеёиоуыэюя")


def ru_vowels(s: str) -> int:
    return sum(1 for c in ru_strip(s).lower() if c in RU_VOW)


# ---------------------------------------------------------------- francés
_LEX2IPA = {"a": "a", "i": "i", "e": "e", "E": "ɛ", "o": "o", "O": "ɔ", "u": "u", "y": "y", "2": "ø", "9": "œ",
            "°": "ə", "@": "ɑ̃", "§": "ɔ̃", "5": "ɛ̃", "1": "œ̃", "j": "j", "w": "w", "8": "ɥ", "S": "ʃ", "Z": "ʒ",
            "R": "ʁ", "N": "ɲ", "G": "ŋ", "x": "x"}


def lexique_to_ipa(p: str) -> str:
    return "".join(_LEX2IPA.get(c, c) for c in p)


def ipa_norm(p: str) -> str:
    """Normaliza IPA para comparar fuentes (quita barras, ˈ, ., ‿ y variantes de r)."""
    p = p.strip().strip("/").replace("ˈ", "").replace(".", "").replace("ː", "").replace("‿", "").replace("ʼ", "").replace("'", "")
    p = p.replace("r", "ʁ").replace("ɑ̃", "ɑ̃").replace("ɑ", "a").replace("ɡ", "g")
    return ud.normalize("NFC", p)
