"""Generador de paradigmas del griego moderno a partir de clase flexiva + partes principales.
Las formas generadas se validan después contra el diccionario ortográfico Hunspell el_GR
(formas completas) y UniMorph-ell. Ninguna forma se da por buena sin esa confirmación."""
from lib import gr_strip, gr_put_accent, gr_accent_pos, gr_nsyl

CASES = ["NOM", "GEN", "ACC", "VOC"]


def _keep(form_plain, lemma, lemma_ending_len=None, new_ending=None):
    """Mantiene el acento en la misma letra que el lema (si queda en las 3 últimas sílabas);
    si no, lo lleva a la antepenúltima. Funciona con hiatos (βιβλίο -> βιβλίου)."""
    from lib import G_ADD, G_ACC
    idx = next((i for i, ch in enumerate(lemma) if ch in G_ACC), None)
    if idx is not None and idx < len(form_plain) and gr_strip(lemma)[:idx + 1] == form_plain[:idx + 1]:
        if form_plain[idx:idx + 2] in ("αι", "ει", "οι", "ου", "υι", "αυ", "ευ", "ηυ"):
            idx += 1
        cand = form_plain[:idx] + G_ADD.get(form_plain[idx], form_plain[idx]) + form_plain[idx + 1:]
        if (gr_accent_pos(cand) or 9) <= 3:
            return cand
        return _antepen(form_plain)
    pos_end = gr_accent_pos(lemma)
    n_lem = gr_nsyl(lemma)
    pos_start = n_lem - pos_end  # índice 0-based desde el principio
    n_new = gr_nsyl(form_plain)
    p = n_new - pos_start
    p = max(1, min(p, 3))
    return gr_put_accent(form_plain, p)


def _acc(form_plain, pos):
    return gr_put_accent(form_plain, min(pos, gr_nsyl(form_plain)))


def _antepen(form_plain):
    return gr_put_accent(form_plain, min(3, gr_nsyl(form_plain)))


# ------------------------------------------------------------------ sustantivos
def noun(lemma: str, cls: str, opts: dict):
    """Devuelve dict {(case, num): form}. opts: gpl = 'final'|'keep'|'shift' (acento del genitivo plural),
    shift = True (proparoxítonos en -ος/-ο que desplazan el acento), voc_o = True."""
    L = lemma
    p = gr_strip(L)
    F = {}
    shift = bool(opts.get("shift", gr_accent_pos(L) == 3))
    gpl = opts.get("gpl")

    def keep(e_new, cut):
        return _keep(p[:-cut] + e_new, L, cut, e_new)

    def long_(e_new, cut):  # terminación "larga": proparoxítonos pasan a penúltima
        f = p[:-cut] + e_new
        if shift and gr_accent_pos(L) == 3:
            return _acc(f, 2)
        return keep(e_new, cut)

    if cls in ("m-os", "f-os") and not opts.get("synizesis") and p.endswith("ιος") and gr_accent_pos(L) == 2 and not L.endswith("ίος") and p[-4] not in "αεοου":
        # Hiato -ιος (Ιανουάριος): genitivo con acento en la ι
        F[("NOM", "SG")] = L; F[("ACC", "SG")] = L[:-1]; F[("VOC", "SG")] = L[:-2] + "ε"
        F[("GEN", "SG")] = p[:-3] + "ίου"
        F[("NOM", "PL")] = L[:-2] + "οι"; F[("VOC", "PL")] = L[:-2] + "οι"
        F[("GEN", "PL")] = p[:-3] + "ίων"; F[("ACC", "PL")] = p[:-3] + "ίους"
    elif cls in ("m-os", "f-os"):
        F[("NOM", "SG")] = L
        F[("GEN", "SG")] = long_("ου", 2)
        F[("ACC", "SG")] = keep("ο", 2)
        F[("VOC", "SG")] = keep("ο" if opts.get("voc_o") else "ε", 2)
        F[("NOM", "PL")] = keep("οι", 2)
        F[("GEN", "PL")] = long_("ων", 2)
        F[("ACC", "PL")] = long_("ους", 2)
        F[("VOC", "PL")] = keep("οι", 2)
    elif cls == "m-as":
        st = p[:-2]
        F[("NOM", "SG")] = L
        for c in ("GEN", "ACC", "VOC"):
            F[(c, "SG")] = keep("α", 2)
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = keep("ες", 2)
        F[("GEN", "PL")] = _acc(st + "ων", 1) if gpl == "final" else (_acc(st + "ων", 2) if gpl == "shift" else keep("ων", 2))
    elif cls == "m-is":  # μαθητής, κλέφτης: gen pl siempre -ών
        st = p[:-2]
        F[("NOM", "SG")] = L
        for c in ("GEN", "ACC", "VOC"):
            F[(c, "SG")] = keep("η", 2)
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = keep("ες", 2)
        F[("GEN", "PL")] = _acc(st + "ων", 1)
    elif cls in ("m-as-ad", "m-is-ad", "m-es-ad", "m-ous-ad", "f-ou-ad"):
        # imparisílabos: μπαμπάς-μπαμπάδες, μανάβης-μανάβηδες, καφές-καφέδες, παππούς-παππούδες
        st = p[:-1]  # quita ς
        sg = L[:-1]
        F[("NOM", "SG")] = L
        F[("GEN", "SG")] = sg if cls != "f-ou-ad" else L
        F[("ACC", "SG")] = sg
        F[("VOC", "SG")] = sg
        pl = _keep(st + "δες", L, 1, "δες")
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = pl
        F[("GEN", "PL")] = _keep(st + "δων", L, 1, "δων")
        if cls == "f-ou-ad":
            F[("NOM", "SG")] = L; F[("ACC", "SG")] = L; F[("VOC", "SG")] = L
    elif cls == "f-a-ad":  # μαμά -> μαμάδες
        F[("NOM", "SG")] = L; F[("ACC", "SG")] = L; F[("VOC", "SG")] = L
        F[("GEN", "SG")] = L + "ς"
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = _keep(p + "δες", L)
        F[("GEN", "PL")] = _keep(p + "δων", L)
    elif cls in ("f-a", "f-i"):
        v = p[-1]
        st = p[:-1]
        F[("NOM", "SG")] = L
        F[("GEN", "SG")] = keep(v + "ς", 1)
        F[("ACC", "SG")] = L
        F[("VOC", "SG")] = L
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = keep("ες", 1)
        g = gpl or "final"
        F[("GEN", "PL")] = _acc(st + "ων", 1) if g == "final" else (keep("ων", 1) if g == "keep" else _acc(st + "ων", 2))
    elif cls == "f-i-eis":  # πόλη -> πόλεις, πόλεων
        st = p[:-1]
        F[("NOM", "SG")] = L
        F[("GEN", "SG")] = keep("ης", 1)
        F[("ACC", "SG")] = L
        F[("VOC", "SG")] = L
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = _acc(st + "εις", 2)
        F[("GEN", "PL")] = _antepen(st + "εων")
    elif cls == "n-o" and p.endswith("ιο") and gr_accent_pos(L) == 2 and not L.endswith("ίο") and p[-3] not in "αεοου":
        # Hiato -ιο (αεροδρόμιο): el genitivo lleva el acento en la ι (αεροδρομίου, αεροδρομίων)
        F[("NOM", "SG")] = L; F[("ACC", "SG")] = L; F[("VOC", "SG")] = L
        F[("GEN", "SG")] = p[:-2] + "ί" + "ου"
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = L[:-1] + "α"
        F[("GEN", "PL")] = p[:-2] + "ί" + "ων"
    elif cls == "n-o":
        F[("NOM", "SG")] = L; F[("ACC", "SG")] = L; F[("VOC", "SG")] = L
        F[("GEN", "SG")] = long_("ου", 1)
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = keep("α", 1)
        F[("GEN", "PL")] = long_("ων", 1)
    elif cls == "n-i":  # παιδί, σπίτι: genitivos con acento final (sinizesis)
        st = p
        F[("NOM", "SG")] = L; F[("ACC", "SG")] = L; F[("VOC", "SG")] = L
        F[("GEN", "SG")] = _acc(st + "ου", 1)
        pl = p + "α"
        pl = _acc(pl, 1) if gr_accent_pos(L) == 1 else _keep(pl, L, 0, "α")
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = pl
        F[("GEN", "PL")] = _acc(st + "ων", 1)
    elif cls == "n-ma":  # πρόβλημα
        F[("NOM", "SG")] = L; F[("ACC", "SG")] = L; F[("VOC", "SG")] = L
        F[("GEN", "SG")] = _acc(p + "τος", 3)
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = _acc(p + "τα", 3)
        F[("GEN", "PL")] = _acc(p + "των", 2)
    elif cls == "n-os":  # μέρος -> μέρους, μέρη, μερών
        st = p[:-2]
        F[("NOM", "SG")] = L; F[("ACC", "SG")] = L; F[("VOC", "SG")] = L
        F[("GEN", "SG")] = keep("ους", 2)
        for c in ("NOM", "ACC", "VOC"):
            F[(c, "PL")] = keep("η", 2)
        F[("GEN", "PL")] = _acc(st + "ων", 1)
    elif cls == "indecl":
        for c in CASES:
            for n in ("SG", "PL"):
                F[(c, n)] = L
    else:
        raise ValueError(cls)
    return F


# ------------------------------------------------------------------ adjetivos
def adjective(lemma: str, cls: str, opts: dict):
    """Devuelve dict {(gender, case, num): form}. Los adjetivos en -ος no desplazan el acento."""
    L = lemma
    p = gr_strip(L)
    st = p[:-2]
    pos = gr_accent_pos(L)
    n_l = gr_nsyl(L)

    def k(e):
        return _keep(st + e, L)

    F = {}
    if cls in ("a-os-i-o", "a-os-a-o", "a-os-ia-o"):
        fe = {"a-os-i-o": "η", "a-os-a-o": "α", "a-os-ia-o": "ια"}[cls]
        if cls == "a-os-ia-o" and st.endswith("ι"):
            fe = "α"
        m = {("NOM", "SG"): "ος", ("GEN", "SG"): "ου", ("ACC", "SG"): "ο", ("VOC", "SG"): "ε",
             ("NOM", "PL"): "οι", ("GEN", "PL"): "ων", ("ACC", "PL"): "ους", ("VOC", "PL"): "οι"}
        n = {("NOM", "SG"): "ο", ("GEN", "SG"): "ου", ("ACC", "SG"): "ο", ("VOC", "SG"): "ο",
             ("NOM", "PL"): "α", ("GEN", "PL"): "ων", ("ACC", "PL"): "α", ("VOC", "PL"): "α"}
        f = {("NOM", "SG"): fe, ("GEN", "SG"): fe + "ς", ("ACC", "SG"): fe, ("VOC", "SG"): fe,
             ("NOM", "PL"): "ες", ("GEN", "PL"): "ων", ("ACC", "PL"): "ες", ("VOC", "PL"): "ες"}
        for (c, nn), e in m.items():
            F[("MASC", c, nn)] = k(e)
        for (c, nn), e in f.items():
            if cls == "a-os-ia-o":
                if pos == 1:
                    F[("FEM", c, nn)] = _acc(st + e, 1) if e in ("ια", "ιας", "α", "ας") else k(e)
                else:
                    F[("FEM", c, nn)] = _keep(st + e, L)
            else:
                F[("FEM", c, nn)] = k(e)
        for (c, nn), e in n.items():
            F[("NEUT", c, nn)] = k(e)
        if cls == "a-os-ia-o" and pos == 1:
            for key in list(F):
                if key[0] == "FEM":
                    F[key] = _acc(gr_strip(F[key]), 1)
    elif cls == "a-ys-ia-y":  # βαθύς, βαθιά, βαθύ
        b = p[:-2]
        tbl = {
            "MASC": {"NOM SG": "ύς", "GEN SG": "ιού", "ACC SG": "ύ", "VOC SG": "ύ", "NOM PL": "ιοί", "GEN PL": "ιών", "ACC PL": "ιούς", "VOC PL": "ιοί"},
            "FEM": {"NOM SG": "ιά", "GEN SG": "ιάς", "ACC SG": "ιά", "VOC SG": "ιά", "NOM PL": "ιές", "GEN PL": "ιών", "ACC PL": "ιές", "VOC PL": "ιές"},
            "NEUT": {"NOM SG": "ύ", "GEN SG": "ιού", "ACC SG": "ύ", "VOC SG": "ύ", "NOM PL": "ιά", "GEN PL": "ιών", "ACC PL": "ιά", "VOC PL": "ιά"}}
        for g, d in tbl.items():
            for key, e in d.items():
                c, nn = key.split()
                F[(g, c, nn)] = b + e
    elif cls == "a-is-is-es":  # ακριβής, ακριβές
        b = p[:-2]
        pos = gr_accent_pos(L)
        def a1(e):  # acento: final si el lema es oxítono
            return _acc(b + e, 1) if pos == 1 else _keep(b + e, L, 2, e)
        mf = {("NOM", "SG"): "ης", ("GEN", "SG"): "ους", ("ACC", "SG"): "η", ("VOC", "SG"): "η",
              ("NOM", "PL"): "εις", ("GEN", "PL"): "ων", ("ACC", "PL"): "εις", ("VOC", "PL"): "εις"}
        nt = {("NOM", "SG"): "ες", ("GEN", "SG"): "ους", ("ACC", "SG"): "ες", ("VOC", "SG"): "ες",
              ("NOM", "PL"): "η", ("GEN", "PL"): "ων", ("ACC", "PL"): "η", ("VOC", "PL"): "η"}
        for (c, nn), e in mf.items():
            F[("MASC", c, nn)] = a1(e); F[("FEM", c, nn)] = a1(e)
        for (c, nn), e in nt.items():
            F[("NEUT", c, nn)] = a1(e)
        if pos == 1:
            for g in ("MASC", "FEM", "NEUT"):
                F[(g, "GEN", "PL")] = _acc(b + "ων", 1)
    else:
        raise ValueError(cls)
    return F


# ------------------------------------------------------------------ verbos
P = ["1;SG", "2;SG", "3;SG", "1;PL", "2;PL", "3;PL"]


def _past(stem_plain, ends, augment=True):
    out = []
    for e in ends:
        f = stem_plain + e
        if gr_nsyl(f) < 3 and augment:
            f = "ε" + f
        out.append(_antepen(f))
    return out


def verb(lemma: str, cls: str, pp: dict):
    """pp: partes principales.
      aor: aoristo 1sg (έγραψα)  -> se extrae la raíz sin aumento
      aor_stem: raíz de aoristo sin aumento y sin acento (γραψ) [opcional si aor]
      pres_pass: True si tiene voz medio-pasiva
      aor_pass: aoristo pasivo 1sg (γράφτηκα)
      part: participio pasivo (γραμμένος)
    Devuelve lista de (tags, form)."""
    out = []
    add = lambda tags, f: out.append((tags, f))
    if cls == "IRR":
        return list(pp.get("override", {}).items())
    L = lemma
    p = gr_strip(L)
    a_st = pp.get("aor_stem")
    if not a_st and pp.get("aor"):
        raw = pp["aor"][:-1]
        a = gr_strip(raw)
        a_st = a[1:] if (raw.startswith("έ") and gr_nsyl(a[1:] + "α") == 2 and not p.startswith("ε")) else a
    # --- presente activo
    if cls == "A":
        st = p[:-1]
        ends = ["ω", "εις", "ει", "ουμε", "ετε", "ουν"]
        pres = [_keep(st + e, L, 1, e) for e in ends]
        pres[3] = pres[3] + ", " + _keep(st + "ομε", L, 1, "ομε") if pp.get("ome") else pres[3]
        impf = (_past(gr_strip(pp["impf"])[:-1], ["α", "ες", "ε", "αμε", "ατε", "αν"], augment=False) if pp.get("impf")
                else _past(st, ["α", "ες", "ε", "αμε", "ατε", "αν"], augment=pp.get("impf_aug", True)))
        if pp.get("impf"):
            impf = impf[:3] + [_antepen(st + "αμε"), _antepen(st + "ατε")] + impf[5:]
        imp_ip = [_past(st, ["ε"], augment=False)[0], _keep(st + "ετε", L, 1, "ετε")]
        ger = _antepen(st + "οντας")
        pst = st
    elif cls == "B1":
        st = p[:-1]  # αγαπ
        pres = [_acc(st + "ώ", 1) + ", " + _acc(st + "άω", 2), _acc(st + "άς", 1), _acc(st + "άει", 2) + ", " + _acc(st + "ά", 1),
                _acc(st + "άμε", 2) + ", " + _acc(st + "ούμε", 2), _acc(st + "άτε", 2), _acc(st + "ούν", 1) + ", " + _acc(st + "άνε", 2)]
        impf = [_acc(st + e, 2) for e in ("ούσα", "ούσες", "ούσε")] + [_acc(st + e, 3) for e in ("ούσαμε", "ούσατε")] + [_acc(st + "ούσαν", 2)]
        imp_ip = [_acc(st + "α", 2), _acc(st + "άτε", 2)]
        ger = _acc(st + "ώντας", 2)
        pst = st
    elif cls == "B2":
        st = p[:-1]
        pres = [_acc(st + e, 1 if e in ("ώ", "είς", "εί", "ούν") else 2) for e in ("ώ", "είς", "εί", "ούμε", "είτε", "ούν")]
        impf = [_acc(st + e, 2) for e in ("ούσα", "ούσες", "ούσε")] + [_acc(st + e, 3) for e in ("ούσαμε", "ούσατε")] + [_acc(st + "ούσαν", 2)]
        imp_ip = []
        ger = _acc(st + "ώντας", 2)
        pst = st
    elif cls in ("DEP", "DEP-ame", "DEP-oume", "DEP-ieme"):
        pres = impf = imp_ip = []
        ger = None
        pst = p[:-4] if cls in ("DEP", "DEP-ame") else p[:-5]
    else:
        raise ValueError(cls)
    for t, f in zip(P, pres):
        add("V;IND;PRS;IPFV;ACT;" + t, f)
    for t, f in zip(P, impf):
        add("V;IND;PST;IPFV;ACT;" + t, f)
    if imp_ip:
        add("V;IMP;IPFV;ACT;2;SG", imp_ip[0])
        if len(imp_ip) > 1:
            add("V;IMP;IPFV;ACT;2;PL", imp_ip[1])
    if ger:
        add("V.CVB;PRS;ACT", ger)
    # --- aoristo activo y formas perfectivas
    d_st = gr_strip(pp["dep_stem"]) if pp.get("dep_stem") else a_st
    if a_st and (not cls.startswith("DEP") or pp.get("aor")):
        aor_ends = ["α", "ες", "ε", "αμε", "ατε", "αν"]
        aug = pp.get("aor_aug", pp["aor"].startswith("έ") if pp.get("aor") else True)
        aor = pp.get("aor_forms") or _past(a_st, aor_ends, augment=aug)
        _ds = gr_strip(pp["dep_stem"]) if pp.get("dep_stem") else None
        _int_aug = bool(_ds) and _ds != a_st and (_ds[:2] != a_st[:2] or (len(_ds) == len(a_st) and sum(x != y for x, y in zip(_ds, a_st)) <= 2))
        if _int_aug and not pp.get("aor_forms"):
            ds = gr_strip(pp["dep_stem"])
            aor = aor[:3] + [_antepen(ds + "αμε"), _antepen(ds + "ατε")] + aor[5:]
        for t, f in zip(P, aor):
            add("V;IND;PST;PFV;ACT;" + t, f)
        dep_ends = ["ω", "εις", "ει", "ουμε", "ετε", "ουν"]
        n_st = gr_nsyl(d_st + "α") - 1
        dep = ([x.strip() for x in pp["dep"].split(",")] if isinstance(pp.get("dep"), str) else None) or pp.get("dep_forms") or [gr_put_accent(d_st + e, gr_nsyl(d_st + e) - n_st + 1) for e in dep_ends]
        for t, f in zip(P, dep):
            add("V;SBJV;NPST;PFV;ACT;" + t, f)
        add("V.INF;PFV;ACT", dep[2])  # απαρέμφατο (έχω γράψει)
        e2 = "τε" if d_st[-1] in "σψξ" else "ετε"
        im2 = (pp["imp"].split("/") if isinstance(pp.get("imp"), str) else None) or pp.get("imp_pfv") or [_antepen(d_st + "ε") if gr_nsyl(d_st + "ε") >= 3 else _acc(d_st + "ε", 2),
                                    gr_put_accent(d_st + e2, gr_nsyl(d_st + e2) - n_st + 1)]
        add("V;IMP;PFV;ACT;2;SG", im2[0]); add("V;IMP;PFV;ACT;2;PL", im2[1])
    # --- medio-pasiva
    if pp.get("pres_pass") or cls.startswith("DEP"):
        if cls in ("A", "DEP"):
            pl = gr_strip(pp.get("pass_lemma", L if cls == "DEP" else None) or (p[:-1] + "ομαι"))
            st = pl[:-4]
            ref = pp.get("pass_lemma") or (L if cls == "DEP" else _keep(st + "ομαι", L, 1, "ομαι"))
            pres_p = [_keep(st + e, ref, 4, e) for e in ("ομαι", "εσαι", "εται", "όμαστε", "εστε", "ονται")]
            pres_p[3] = _acc(st + "όμαστε", 3)
            impf_p = [_acc(st + e, 2) for e in ("όμουν", "όσουν", "όταν")] + [_acc(st + e, 3) for e in ("όμασταν", "όσασταν")] + [_antepen(st + "ονταν")]
        elif cls == "DEP-ame":  # θυμάμαι, φοβάμαι, κοιμάμαι
            st = p[:-4]
            pres_p = [_acc(st + "άμαι", 2), _acc(st + "άσαι", 2), _acc(st + "άται", 2), _acc(st + "όμαστε", 3), _acc(st + "άστε", 2), _acc(st + "ούνται", 2)]
            impf_p = [_acc(st + e, 2) for e in ("όμουν", "όσουν", "όταν")] + [_acc(st + e, 3) for e in ("όμασταν", "όσασταν")] + [_acc(st + "όντουσαν", 3)]
        elif cls in ("B1", "DEP-ieme"):  # αγαπιέμαι; αναρωτιέμαι, βαριέμαι
            st = p[:-1] if cls == "B1" else p[:-5]
            pres_p = [_acc(st + e, 2) for e in ("ιέμαι", "ιέσαι", "ιέται")] + [_acc(st + "ιόμαστε", 3), _acc(st + "ιέστε", 2), _acc(st + "ιούνται", 2)]
            impf_p = [_acc(st + e, 2) for e in ("ιόμουν", "ιόσουν", "ιόταν")] + [_acc(st + e, 3) for e in ("ιόμασταν", "ιόσασταν")] + [_acc(st + "ιούνταν", 2)]
        elif cls in ("B2", "DEP-oume"):  # θεωρούμαι; ασχολούμαι, αρνούμαι
            st = p[:-1] if cls == "B2" else p[:-5]
            pres_p = [_acc(st + e, 2) for e in ("ούμαι", "είσαι", "είται")] + [_acc(st + "ούμαστε", 3), _acc(st + "είστε", 2), _acc(st + "ούνται", 2)]
            impf_p = [_acc(st + e, 2) for e in ("ούμουν", "ούσουν", "ούνταν")] + [_acc(st + e, 3) for e in ("ούμασταν", "ούσασταν")] + [_acc(st + "ούνταν", 2)]
        for t, f in zip(P, pres_pp := pp.get("pres_pass_forms") or pres_p):
            add("V;IND;PRS;IPFV;PASS;" + t, f)
        for t, f in zip(P, pp.get("impf_pass_forms") or impf_p):
            add("V;IND;PST;IPFV;PASS;" + t, f)
    if pp.get("aor_pass"):
        ps = gr_strip(pp["aor_pass"])[:-3]  # γραφτ (quita ηκα)
        ap = [_antepen(ps + e) for e in ("ηκα", "ηκες", "ηκε", "ηκαμε", "ηκατε", "ηκαν")]
        for t, f in zip(P, ap):
            add("V;IND;PST;PFV;PASS;" + t, f)
        dp = [_acc(ps + e, 1 if e in ("ώ", "είς", "εί", "ούν") else 2) for e in ("ώ", "είς", "εί", "ούμε", "είτε", "ούν")]
        for t, f in zip(P, dp):
            add("V;SBJV;NPST;PFV;PASS;" + t, f)
        add("V.INF;PFV;PASS", dp[2])
        if pp.get("imp_pass_sg"):
            add("V;IMP;PFV;PASS;2;SG", pp["imp_pass_sg"])
            add("V;IMP;PFV;PASS;2;PL", _acc(ps + "είτε", 2))
    if pp.get("part"):
        add("V.PTCP;PASS;PRF", pp["part"])
    # --- formas irregulares explícitas (sustituyen a las generadas)
    ov = pp.get("override", {})
    if ov:
        out = [(t, ov.get(t, f)) for t, f in out] + [(t, f) for t, f in ov.items() if t not in {x for x, _ in out}]
    return out
