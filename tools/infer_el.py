"""Inferencia de la clase flexiva y de las partes principales del griego, probando candidatos
generados por reglas contra el diccionario ortográfico Hunspell el_GR. Solo se acepta un candidato
si sus formas clave están atestiguadas; si no, el lema queda marcado para revisión manual."""
from lib import gr_strip, gr_accent_pos, gr_nsyl, gr_put_accent
from morph_el import noun, adjective, verb, _past, _antepen, _acc

FEM_OS = {"οδός", "μέθοδος", "είσοδος", "έξοδος", "περίοδος", "άνοδος", "κάθοδος", "σύνοδος", "πρόοδος", "διάμετρος", "νόσος",
          "ψήφος", "λεωφόρος", "άμμος", "βίβλος", "παρθένος", "νήσος", "χερσόνησος", "διάλεκτος", "ήπειρος", "τάφρος", "αλεπού",
          "επέτειος", "διάρκεια", "μεθοδος", "σορός", "κιβωτός", "ράβδος", "χλόη"}


def _score(forms, H):
    vs = [w for f in forms for v in f.split(",") for w in v.split()]
    return sum(1 for w in vs if w in H) / max(1, len(vs))


def infer_noun(lemma, H):
    if lemma[0].isupper():
        r = infer_noun(lemma.lower(), {w.lower() for w in H if w[:1].isupper()} | H)
        return r
    p = gr_strip(lemma)
    cands = []
    if p.endswith("ος"):
        cands += [("m-os", {}), ("m-os", {"shift": False}), ("n-os", {})]
    elif p.endswith("ας"):
        cands += [("m-as", {"gpl": "final"}), ("m-as", {"gpl": "keep"}), ("m-as", {"gpl": "shift"}), ("m-as-ad", {})]
    elif p.endswith("ης"):
        cands += [("m-is", {}), ("m-is-ad", {})]
    elif p.endswith("ες"):
        cands += [("m-es-ad", {})]
    elif p.endswith("ους"):
        cands += [("m-ous-ad", {})]
    elif p.endswith("α"):
        cands += [("f-a", {"gpl": "final"}), ("f-a", {"gpl": "keep"}), ("f-a-ad", {})]
        if p.endswith("μα"):
            cands.insert(0, ("n-ma", {}))
    elif p.endswith("η"):
        cands += [("f-i-eis", {}), ("f-i", {})] if p[-2:] in ("ση", "ξη", "ψη", "θη") and gr_accent_pos(lemma) != 1 else [("f-i", {}), ("f-i-eis", {})]
    elif p.endswith("ο"):
        cands += [("n-o", {}), ("n-o", {"shift": False})]
    elif p.endswith("ι"):
        cands += [("n-i", {})]
    best = None
    for cls, o in cands:
        try:
            F = noun(lemma, cls, o)
        except Exception:
            continue
        s = _score(F.values(), H)
        # El genitivo plural es a menudo raro; se exige el resto completo
        core = [f for (c, n), f in F.items() if not (c == "GEN" and n == "PL")]
        sc = _score(core, H)
        key = (sc, s)
        if best is None or key > best[0]:
            best = (key, cls, o)
    if not best:
        return None
    (sc, s), cls, o = best
    gender = {"m-os": "m", "m-as": "m", "m-is": "m", "m-as-ad": "m", "m-is-ad": "m", "m-es-ad": "m", "m-ous-ad": "m",
              "f-a": "f", "f-a-ad": "f", "f-i": "f", "f-i-eis": "f", "n-o": "n", "n-i": "n", "n-ma": "n", "n-os": "n"}[cls]
    if cls == "m-os" and lemma in FEM_OS:
        gender = "f"
    return {"cls": cls, "opts": o, "gender": gender, "score": round(sc, 2), "score_all": round(s, 2)}


def infer_adj(lemma, H):
    p = gr_strip(lemma)
    if p.endswith("ύς") or p.endswith("υς"):
        cands = ["a-ys-ia-y"]
    elif p.endswith("ής") or p.endswith("ης"):
        cands = ["a-is-is-es"]
    elif p.endswith("ος"):
        cands = ["a-os-i-o", "a-os-a-o", "a-os-ia-o"]
    else:
        return None
    best = None
    for c in cands:
        try:
            F = adjective(lemma, c, {})
        except Exception:
            continue
        s = _score(F.values(), H)
        if best is None or s > best[0]:
            best = (s, c)
    return {"cls": best[1], "score": round(best[0], 2)} if best else None


# ----------------------------------------------------------------- verbos
PSI = ("π", "β", "φ", "πτ", "φτ", "ευ", "αυ")
XI = ("κ", "γ", "χ", "χν", "σκ", "ζ", "γγ", "ττ", "σσ")
SIGMA = ("τ", "δ", "θ", "ζ", "ν", "σ", "ζ")


def _aor_stems_A(st):
    """Raíces de aoristo candidatas (sin acento) para la conjugación A."""
    c = []
    for e in sorted(PSI, key=len, reverse=True):
        if st.endswith(e):
            c.append(st[: -len(e)] + ("εψ" if e == "ευ" else "αψ" if e == "αυ" else "ψ"))
            break
    for e in sorted(XI, key=len, reverse=True):
        if st.endswith(e):
            c.append(st[: -len(e)] + "ξ")
            break
    if st.endswith("ων"):
        c.append(st[:-2] + "ωσ")
    if st.endswith("αιν"):
        c += [st[:-3] + "αν", st[:-3] + "ην", st[:-3] + "υν"]
    if st.endswith("ιζ") or st.endswith("αζ") or st.endswith("υζ"):
        c.append(st[:-1] + "σ")
    if st.endswith("ν") and not st.endswith("ων"):
        c += [st[:-1] + "σ", st[:-1]]
    for e in SIGMA:
        if st.endswith(e):
            c.append(st[:-1] + "σ")
    if st.endswith("ν"):
        c.append(st[:-1] + "ξ")
    c.append(st + "ησ")
    out = []
    for x in c:
        if x != st and x not in out:  # la raíz del presente daría el imperfecto, no el aoristo
            out.append(x)
    return out


def _aor_forms(stem, aug=True):
    return _past(stem, ["α", "ες", "ε", "αμε", "ατε", "αν"], augment=aug)


def _dep_forms(stem):
    n = gr_nsyl(stem + "α") - 1
    return [gr_put_accent(stem + e, gr_nsyl(stem + e) - n + 1) for e in ["ω", "εις", "ει", "ουμε", "ετε", "ουν"]]


def infer_verb(lemma, H):
    """Devuelve (clase, parámetros, puntuación) o None si no se puede deducir con garantías."""
    p = gr_strip(lemma)
    res = {"pp": {}}
    if p.endswith("αμαι"):
        cls = "DEP-ame"; st = p[:-4]
        cands_ps = [st + "ηθ", st + "ηθ"]
    elif p.endswith("ομαι"):
        cls = "DEP"; st = p[:-4]
        cands_ps = [st + "τ" if st.endswith(("φ", "χ", "σ")) else st, st[:-1] + "στ" if st.endswith("ζ") else st + "θ",
                    st[:-1] + "φτ" if st.endswith(("π", "β")) else st + "ηθ", st[:-1] + "χτ" if st.endswith(("κ", "γ")) else st + "τ"]
    elif p.endswith("ω") and lemma.endswith("ώ"):
        # B1 (-άω) o B2 (-εί)
        st = p[:-1]
        b1 = _score([st + "άς", st + "άμε"], H)
        b2 = _score([st + "είς", st + "ούμε"], H)
        cls = "B1" if b1 >= b2 else "B2"
        cands = [st + "ησ", st + "ασ", st + "εσ", st + "ηξ"]
        best = max(((_score(_aor_forms(c)[:1] + _aor_forms(c)[5:] + _dep_forms(c)[:1], H), c) for c in cands), default=(0, None))
        if best[0] >= 0.66:
            res["pp"]["aor"] = _aor_forms(best[1])[0]
            res["aor_score"] = round(best[0], 2)
            stem = best[1]
            ps = [stem[:-1] + "θ", stem + "τ", stem[:-1] + "στ"]
            for c in ps:
                f = _antepen(c + "ηκα")
                if f in H and _antepen(c + "ηκε") in H and _antepen(c + "ηκαμε") in H:
                    res["pp"]["aor_pass"] = f
                    break
        res["cls"] = cls
        pas = [_acc(st + "ιέμαι", 2), _acc(st + "ιέται", 2)] if cls == "B1" else [_acc(st + "ούμαι", 2), _acc(st + "είται", 2)]
        if all(x in H for x in pas):
            res["pp"]["pres_pass"] = True
        return res
    elif p.endswith("ω"):
        cls = "A"; st = p[:-1]
        best = (0, None, True)
        for c in _aor_stems_A(st):
            for aug in (True, False):
                fs = _aor_forms(c, aug)
                s = _score([fs[0], fs[2], fs[5]] + _dep_forms(c)[:3], H)
                if s > best[0] + 1e-9:
                    best = (s, c, aug)
        if best[1] is not None and best[0] >= 0.66:
            res["pp"]["aor"] = _aor_forms(best[1], best[2])[0]
            res["aor_score"] = round(best[0], 2)
            stem = best[1]
            # aoristo pasivo y participio
            last = stem[-1]
            base = stem[:-1]
            ps = {"ψ": [base + "φτ", base + "πτ", base + "φθ"], "ξ": [base + "χτ", base + "χθ", base + "κτ"],
                  "σ": [base + "στ", base + "θ", stem[:-1] + "σθ"]}.get(last, [stem + "θ"])
            if stem.endswith("ωσ"):
                ps = [stem[:-1] + "θ"] + ps
            if stem.endswith("ησ"):
                ps = [stem[:-1] + "θ"] + ps
            for c in ps:
                f = _antepen(c + "ηκα")
                if f in H and _antepen(c + "ηκε") in H and _antepen(c + "ηκαμε") in H:
                    res["pp"]["aor_pass"] = f
                    break
            parts = {"ψ": [base + "μμ", base + "μ"], "ξ": [base + "γμ", base + "χν", base + "κτ"],
                     "σ": [base + "σμ", base + "μ"]}.get(last, [])
            if stem.endswith("ωσ"):
                parts = [stem[:-1] + "μ"] + parts
            if stem.endswith("ησ"):
                parts = [stem[:-1] + "μ"] + parts
            for c in parts:
                f = _acc(c + "ενος", 2)
                if f in H:
                    res["pp"]["part"] = f
                    break
        pas = [_keep_like(lemma, p[:-1] + "εται"), _keep_like(lemma, p[:-1] + "ομαι"), _acc(p[:-1] + "όμαστε", 3)]
        if all(x in H for x in pas):
            res["pp"]["pres_pass"] = True
        res["cls"] = cls
        return res
    else:
        return None
    # deponentes: aoristo pasivo
    res["cls"] = cls
    for c in cands_ps:
        f = _antepen(c + "ηκα")
        if f in H and _antepen(c + "ηκε") in H and _antepen(c + "ηκαμε") in H:
            res["pp"]["aor_pass"] = f
            break
    return res


def _keep_like(lemma, plain):
    from morph_el import _keep
    if gr_accent_pos(lemma) is None:
        return plain
    return _keep(plain, lemma)
