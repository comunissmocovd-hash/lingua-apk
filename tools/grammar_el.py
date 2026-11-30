from gram_common import *

EXTRA = ["grammar_el_a", "grammar_el_bc", "grammar_el_f7"]  # módulos de la fase 4, por nivel

C = ["Singular", "Plural"]
NROWS = [("Nominativo", [["N", "NOM", "SG"], ["N", "NOM", "PL"]]), ("Genitivo", [["N", "GEN", "SG"], ["N", "GEN", "PL"]]),
         ("Acusativo", [["N", "ACC", "SG"], ["N", "ACC", "PL"]]), ("Vocativo", [["N", "VOC", "SG"], ["N", "VOC", "PL"]])]
P = [("1.ª sg.", "1", "SG"), ("2.ª sg.", "2", "SG"), ("3.ª sg.", "3", "SG"), ("1.ª pl.", "1", "PL"), ("2.ª pl.", "2", "PL"), ("3.ª pl.", "3", "PL")]


def build(L):
    T = []
    for lem, tid in (("δρόμος", "m-os-paroxytone"), ("άνθρωπος", "m-os-proparoxytone"), ("καιρός", "m-os-oxytone"),
                     ("πατέρας", "m-as"), ("καφές", "m-es-ad")):
        lx = find(L, lem, "noun")
        T.append(table("el", tid, f"Declinación de {lem}", lx, C, NROWS))
    g = find(L, "γράφω", "verb")
    T.append(table("el", "grafo-active", "γράφω — voz activa", g,
                   ["Presente", "Imperfecto", "Aoristo", "Subjuntivo perf. (να/θα)"],
                   [(l, [["V", "IND", "PRS", "IPFV", "ACT", p, n], ["V", "IND", "PST", "IPFV", "ACT", p, n],
                         ["V", "IND", "PST", "PFV", "ACT", p, n], ["V", "SBJV", "NPST", "PFV", "ACT", p, n]]) for l, p, n in P],
                   note="Futuro continuo: θα + presente; futuro simple: θα + subjuntivo perfectivo; perfecto: έχω + απαρέμφατο (γράψει)."))
    T.append(table("el", "grafo-passive", "γράφω — voz medio-pasiva", g,
                   ["Presente", "Imperfecto", "Aoristo", "Subjuntivo perf. (να/θα)"],
                   [(l, [["V", "IND", "PRS", "IPFV", "PASS", p, n], ["V", "IND", "PST", "IPFV", "PASS", p, n],
                         ["V", "IND", "PST", "PFV", "PASS", p, n], ["V", "SBJV", "NPST", "PFV", "PASS", p, n]]) for l, p, n in P]))
    # partes principales de los verbos del léxico
    rows = []
    for lx in L:
        if lx["pos"] != "verb":
            continue
        def c(tags):
            return cell(lx, tags)[0]
        dep = c(["V", "SBJV", "NPST", "PFV", "ACT", "1", "SG"])
        if dep == "—":
            dep = c(["V", "SBJV", "NPST", "PFV", "PASS", "1", "SG"])
        rows.append((lx["lemma"], c(["V", "IND", "PST", "PFV", "ACT", "1", "SG"]), dep,
                     c(["V", "IND", "PST", "PFV", "PASS", "1", "SG"]), c(["V.PTCP", "PASS", "PRF"])))
    pp = {"id": "el:table:principal-parts", "lang": "el", "title": "Partes principales de los verbos del léxico",
          "columns": ["Aoristo act.", "Subj. perf.", "Aoristo pas.", "Participio pas."],
          "rows": [{"label": r[0], "cells": list(r[1:])} for r in rows],
          "note": "Formas generadas y confirmadas por Hunspell el_GR / UniMorph. «—» = no existe o no se usa.",
          "provenance": {"status": "verified", "sources": ["hunspell_el", "unimorph_ell"], "checks": ["celdas tomadas de las formas validadas"]}}
    T.append(pp)
    T.append(static_table("el", "aorist-consonants", "Cambios consonánticos al formar la raíz de aoristo",
        ["Aoristo activo", "Aoristo pasivo", "Ejemplos"],
        [("-π-, -β-, -φ-, -πτ-, -φτ-, -ευ-", "→ -ψ-", "→ -φτ- / -φτηκ-", "γράφω → έγραψα, γράφτηκα; δουλεύω → δούλεψα"),
         ("-κ-, -γ-, -χ-, -χν-, -σκ-, -ζ- (algunos)", "→ -ξ-", "→ -χτ- / -χτηκ-", "ανοίγω → άνοιξα, ανοίχτηκα; παίζω → έπαιξα, παίχτηκα"),
         ("-τ-, -δ-, -θ-, -ζ-, -ν- (algunos), -ώνω", "→ -σ-", "→ -στ- / -θ- (-ώθηκα)", "διαβάζω → διάβασα, διαβάστηκα; πληρώνω → πλήρωσα, πληρώθηκα"),
         ("-άω/-ώ (B1), -ώ (B2)", "→ -ησ- (a veces -ασ-, -εσ-)", "→ -ηθ- (-ήθηκα)", "αγαπώ → αγάπησα, αγαπήθηκα; ξεχνώ → ξέχασα; μπορώ → μπόρεσα")],
        note="Reglas de tendencia, no absolutas: hay muchos aoristos irregulares (είδα, είπα, ήρθα, ήπια, πήρα, βρήκα, έφαγα) que deben memorizarse."))
    G = [
        topic("el", "masc-declension", "Sustantivos masculinos en -ος, -ας, -ης: declinación y acento", "A2",
              """
Los masculinos griegos se agrupan en tres grandes tipos según la terminación del nominativo singular: **-ος**, **-ας** e **-ης**.

**Tipo -ος.** Tiene cuatro formas en singular (ο δρόμος, του δρόμου, τον δρόμο, δρόμε!) y cuatro en plural (οι δρόμοι, των δρόμων, τους δρόμους, δρόμοι!). El vocativo singular termina en **-ε** (φίλε!, κύριε!), salvo en los nombres propios bisílabos y algunos comunes, que hacen **-ο** (Γιώργο!, Πέτρο!).

**Acento móvil.** Los proparoxítonos (acento en la antepenúltima: *άνθρωπος*) **bajan el acento a la penúltima** cuando la terminación es larga: genitivo singular (ανθρώπου), genitivo plural (ανθρώπων) y acusativo plural (ανθρώπους). Es la «ley de las tres sílabas» combinada con la cantidad histórica de la terminación. Los paroxítonos (δρόμος) y los oxítonos (καιρός) mantienen el acento en su sitio.

**Tipo -ας.** Singular: -ας / -α / -α / -α; plural: -ες / -ων / -ες / -ες. El genitivo plural varía según la palabra: unos conservan el acento (πατέρων) y otros lo llevan a la última (αντρών, μηνών). Debe aprenderse con cada palabra.

**Tipo -ης.** Igual que -ας pero con -η en singular (μαθητής, μαθητή) y genitivo plural siempre en **-ών** (μαθητών, κλεφτών).

**Imparisílabos** (-άς, -ές, -ής, -ούς en palabras populares): añaden **-δ-** en el plural (μπαμπάς → μπαμπάδες; καφές → καφέδες).
""",
              ["Declinar sustantivos masculinos en los cuatro casos", "Aplicar el desplazamiento del acento en proparoxítonos", "Reconocer el vocativo"],
              [("του άνθρωπου", "του ανθρώπου", "Proparoxítono con terminación larga: el acento baja a la penúltima."),
               ("Γιώργος, έλα!", "Γιώργο, έλα!", "Vocativo de nombre propio bisílabo en -ος: termina en -ο."),
               ("οι καφές", "οι καφέδες", "Imparisílabo: el plural añade -δ-."),
               ("των πατερών", "των πατέρων", "πατέρας conserva el acento en el genitivo plural.")],
              [("Ο δρόμος για το σπίτι είναι μακρύς.", "El camino a casa es largo."), ("Η ζωή των ανθρώπων άλλαξε.", "La vida de la gente cambió.")],
              tables=["el:table:m-os-paroxytone", "el:table:m-os-proparoxytone", "el:table:m-os-oxytone", "el:table:m-as", "el:table:m-es-ad"],
              related=[find(L, w)["id"] for w in ("δρόμος", "άνθρωπος", "καιρός", "πατέρας", "άντρας", "καφές", "μπαμπάς")],
              exams=["Ellinomatheia A2: uso correcto del sistema de casos en sintagmas nominales"],
              refs=["Holton, Mackridge, Philippaki-Warburton, Greek: A Comprehensive Grammar (2.ª ed.), cap. 2", "Triantafyllidis, Νεοελληνική Γραμματική, §§ 280-330"],
              difficulty=True),
        topic("el", "aorist-stems", "El aoristo activo y pasivo: raíces y cambios consonánticos", "B1",
              """
El griego distingue **dos aspectos** en todo el sistema verbal: el *imperfectivo* (acción en curso o repetida) y el *perfectivo* (acción única y completa). El perfectivo se construye sobre una **raíz de aoristo** distinta de la del presente, que hay que conocer para formar:

- el **aoristo** (pasado puntual): *έγραψα*,
- el **subjuntivo perfectivo** tras να / θα / ας: *να γράψω, θα γράψω*,
- el **imperativo perfectivo**: *γράψε, γράψτε*,
- el **infinitivo** (απαρέμφατο) del perfecto: *έχω γράψει*.

**El aumento.** En pasado (imperfecto y aoristo) el acento va siempre a la antepenúltima sílaba. Si la forma solo tiene dos sílabas, se añade un **aumento silábico έ-** para soportarlo: *γράφ-α* → **έ**γραφα; pero *γράψαμε* (tres sílabas) no lo necesita. Algunos verbos tienen aumento en **η-** (ήθελα, ήξερα, ήπια, ήρθα).

**Voz pasiva.** El aoristo pasivo se forma con la raíz pasiva + **-ηκα** (γράφτηκα, αγαπήθηκα) y su subjuntivo termina en **-ώ** acentuada (να γραφτώ, θα αγαπηθώ).

Los cambios consonánticos más regulares se resumen en la tabla. Los verbos de mayor frecuencia suelen ser **irregulares** y conviene aprenderlos como bloque (presente – aoristo – subjuntivo).
""",
              ["Formar el aoristo activo y pasivo", "Elegir aspecto tras να / θα", "Usar el aumento correctamente"],
              [("έγραψαμε", "γράψαμε", "El aumento solo aparece cuando la forma tendría dos sílabas."),
               ("θα γράφω το γράμμα αύριο (acción puntual)", "θα γράψω το γράμμα αύριο", "Para una acción única futura se usa el subjuntivo perfectivo."),
               ("έπηρα", "πήρα", "παίρνω tiene aoristo irregular sin aumento."),
               ("ξέχνησα", "ξέχασα", "ξεχνώ forma el aoristo con -ασ-.")],
              [("Χθες διάβασα όλο το βιβλίο.", "Ayer me leí todo el libro."), ("Θέλω να σου γράψω.", "Quiero escribirte.")],
              tables=["el:table:aorist-consonants", "el:table:principal-parts", "el:table:grafo-active", "el:table:grafo-passive"],
              related=[find(L, w)["id"] for w in ("γράφω", "διαβάζω", "παίζω", "ανοίγω", "αγαπώ", "ξεχνώ", "παίρνω", "βρίσκω")],
              exams=["Ellinomatheia B1: uso de los tiempos de pasado y del aspecto"],
              refs=["Holton et al., Greek: A Comprehensive Grammar, cap. 4 (aspecto) y 5 (formación verbal)", "Triantafyllidis, §§ 520-620"],
              difficulty=True),
        topic("el", "prepositions", "Preposiciones y el caso que rigen", "A2",
              """
En griego moderno casi todas las preposiciones de uso diario rigen **acusativo**: σε, από, με, για, χωρίς, ως, μέχρι, κατά (aproximación), παρά. El genitivo aparece con preposiciones cultas o en expresiones fijas (κατά τη διάρκεια, εναντίον, μεταξύ, υπέρ, διά).

**σε + artículo se contrae**: σε + τον = **στον**, σε + τη(ν) = **στη(ν)**, σε + το = **στο**, plural **στους, στις, στα**.

Muchas «preposiciones» compuestas son en realidad adverbios + σε / από: *μέσα στο σπίτι* (dentro de la casa), *κοντά στη θάλασσα* (cerca del mar), *μετά από* (después de), *πριν από* (antes de).
""",
              ["Usar el caso correcto tras preposición", "Contraer σε + artículo", "Distinguir preposiciones simples y compuestas"],
              [("σε το σπίτι", "στο σπίτι", "σε se contrae con el artículo."),
               ("με του φίλου μου", "με τον φίλο μου", "με rige acusativo."),
               ("κοντά τη θάλασσα", "κοντά στη θάλασσα", "κοντά necesita σε."),
               ("πριν το φαγητό (registro escrito formal)", "πριν από το φαγητό", "En registro cuidado: πριν από + acusativo.")],
              [("Μένω στην Αθήνα.", "Vivo en Atenas."), ("Ήρθε χωρίς τον αδερφό του.", "Vino sin su hermano.")],
              related=[], exams=["Ellinomatheia A1-A2: localización y dirección"],
              refs=["Holton et al., Greek: A Comprehensive Grammar, cap. 6 (preposiciones)"]),
    ]
    PR = [
        prep("el", "σε", "acusativo", "en; a (lugar, dirección, tiempo)", [("Πάω στο σχολείο.", "Voy al colegio."), ("Στις πέντε.", "A las cinco.")], "Se contrae con el artículo: στον, στη(ν), στο."),
        prep("el", "από", "acusativo", "de; desde; por (agente)", [("Είμαι από την Ισπανία.", "Soy de España.")]),
        prep("el", "με", "acusativo", "con; en (medio de transporte)", [("Πάω με το λεωφορείο.", "Voy en autobús.")]),
        prep("el", "για", "acusativo", "para; por; sobre (tema)", [("Αυτό είναι για σένα.", "Esto es para ti.")]),
        prep("el", "χωρίς", "acusativo", "sin", [("Καφέ χωρίς ζάχαρη.", "Café sin azúcar.")]),
        prep("el", "μέχρι", "acusativo", "hasta", [("Μέχρι αύριο.", "Hasta mañana.")]),
        prep("el", "ως", "acusativo", "hasta; como (en calidad de)", [("Δουλεύει ως γιατρός.", "Trabaja como médico.")]),
        prep("el", "κατά", "acusativo", "hacia; alrededor de (tiempo, lugar); según", [("Κατά τις δέκα.", "Hacia las diez.")]),
        prep("el", "κατά", "genitivo", "contra; durante (culto)", [("Κατά τη διάρκεια της ταινίας.", "Durante la película.")]),
        prep("el", "παρά", "acusativo", "a pesar de; menos (hora)", [("Τρεις παρά τέταρτο.", "Las tres menos cuarto.")]),
        prep("el", "μεταξύ", "genitivo", "entre", [("Μεταξύ μας.", "Entre nosotros.")]),
        prep("el", "εναντίον", "genitivo", "contra", [("Ψήφισε εναντίον του νόμου.", "Votó contra la ley.")]),
    ]
    for mod in EXTRA:
        g, t, pr = __import__(mod).build(L)
        G += g; T += t; PR += pr
    return G, T, PR
