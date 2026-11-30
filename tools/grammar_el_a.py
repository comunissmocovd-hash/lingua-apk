"""Fase 4 · bloque 1: gramática griega A1–A2."""
from gram_common import *

C = ["Singular", "Plural"]
NROWS = [("Nominativo", [["N", "NOM", "SG"], ["N", "NOM", "PL"]]), ("Genitivo", [["N", "GEN", "SG"], ["N", "GEN", "PL"]]),
         ("Acusativo", [["N", "ACC", "SG"], ["N", "ACC", "PL"]]), ("Vocativo", [["N", "VOC", "SG"], ["N", "VOC", "PL"]])]
P = [("1.ª sg.", "1", "SG"), ("2.ª sg.", "2", "SG"), ("3.ª sg.", "3", "SG"), ("1.ª pl.", "1", "PL"), ("2.ª pl.", "2", "PL"), ("3.ª pl.", "3", "PL")]
REFS_H = "Holton, Mackridge, Philippaki-Warburton, Greek: A Comprehensive Grammar (2.ª ed.)"
REFS_T = "Triantafyllidis, Νεοελληνική Γραμματική (1941, reed.)"


def ids(L, *ws):
    out = []
    for w in ws:
        try:
            out.append(find(L, w)["id"])
        except KeyError:
            pass
    return out


def build(L):
    T, G = [], []
    # ---- tablas generadas desde el léxico validado
    for lem, tid in (("χώρα", "f-a"), ("ζωή", "f-i"), ("πόλη", "f-i-eis"), ("παιδί", "n-i"), ("βιβλίο", "n-o"), ("όνομα", "n-ma")):
        T.append(table("el", tid, f"Declinación de {lem}", find(L, lem, "noun"), C, NROWS))
    for lem in ("ωραίος", "καλός", "βαθύς"):
        lx = find(L, lem, "adj")
        T.append(table("el", f"adj-{lem}", f"Adjetivo {lem}", lx, ["Masc.", "Fem.", "Neutro"],
                       [(f"{cl} {nl}", [["ADJ", c, n, g] for g in ("MASC", "FEM", "NEUT")])
                        for n, nl in (("SG", "sg."), ("PL", "pl.")) for c, cl in (("NOM", "Nom."), ("GEN", "Gen."), ("ACC", "Ac."))]))
    for lem, tid in (("αγαπώ", "agapo"), ("μπορώ", "boro"), ("έρχομαι", "erchomai"), ("είμαι", "eimai")):
        lx = find(L, lem, "verb")
        voice = "PASS" if lem == "έρχομαι" else "ACT"
        T.append(table("el", f"prs-{tid}", f"{lem} — presente e imperfecto", lx, ["Presente", "Imperfecto"],
                       [(l, [["V", "IND", "PRS", "IPFV", voice, p, n], ["V", "IND", "PST", "IPFV", voice, p, n]]) for l, p, n in P]))
    for lem, tid in (("γράφω", "grafo"), ("διαβάζω", "diavazo"), ("αγαπώ", "agapo")):
        lx = find(L, lem, "verb")
        T.append(table("el", f"imp-{tid}", f"{lem} — imperativo", lx, ["Imperfectivo (continuo)", "Perfectivo (puntual)"],
                       [("2.ª sg.", [["V", "IMP", "IPFV", "ACT", "2", "SG"], ["V", "IMP", "PFV", "ACT", "2", "SG"]]),
                        ("2.ª pl.", [["V", "IMP", "IPFV", "ACT", "2", "PL"], ["V", "IMP", "PFV", "ACT", "2", "PL"]])]))
    # ---- tablas redactadas
    T.append(static_table("el", "digraphs", "Dígrafos y combinaciones de letras",
        ["Pronunciación", "Ejemplo"],
        [("αι", "[e]", "και (y)"), ("ει, οι, υι", "[i]", "είναι, οι, υιός"), ("ου", "[u]", "που, ουρανός"),
         ("αυ, ευ", "[av]/[ev] ante sonora o vocal; [af]/[ef] ante sorda", "αύριο, αυτός; ευχαριστώ"),
         ("μπ", "[b] inicial; [mb] interior", "μπαμπάς, λάμπα"), ("ντ", "[d] inicial; [nd] interior", "ντομάτα, πέντε"),
         ("γκ, γγ", "[g] inicial; [ŋg] interior", "γκαράζ, Αγγλία"), ("τσ, τζ", "[ts], [dz]", "τσάι, τζάμι"),
         ("γ ante ε/ι", "[ʝ] (como «y» española)", "γεια, γυναίκα")],
        note="La diéresis separa una combinación: Μαΐου, καΐκι, ρολόι."))
    T.append(static_table("el", "articles", "El artículo",
        ["Masculino", "Femenino", "Neutro"],
        [("Nom. sg.", "ο", "η", "το"), ("Gen. sg.", "του", "της", "του"), ("Ac. sg.", "τον", "τη(ν)", "το"),
         ("Nom. pl.", "οι", "οι", "τα"), ("Gen. pl.", "των", "των", "των"), ("Ac. pl.", "τους", "τις", "τα"),
         ("Indefinido", "ένας / ενός / έναν", "μία (μια) / μιας / μία", "ένα / ενός / ένα")],
        note="La -ν final de τη(ν), έναν y del negativo δε(ν) se mantiene ante vocal y ante κ, π, τ, ξ, ψ, μπ, ντ, γκ, τσ, τζ."))
    T.append(static_table("el", "pronouns", "Pronombres personales",
        ["Fuerte (nom.)", "Fuerte (ac.)", "Débil ac.", "Débil gen."],
        [("1.ª sg.", "εγώ", "εμένα", "με", "μου"), ("2.ª sg.", "εσύ", "εσένα", "σε", "σου"),
         ("3.ª sg. m.", "αυτός", "αυτόν", "τον", "του"), ("3.ª sg. f.", "αυτή", "αυτή(ν)", "τη(ν)", "της"),
         ("3.ª sg. n.", "αυτό", "αυτό", "το", "του"), ("1.ª pl.", "εμείς", "εμάς", "μας", "μας"),
         ("2.ª pl.", "εσείς", "εσάς", "σας", "σας"), ("3.ª pl. m.", "αυτοί", "αυτούς", "τους", "τους"),
         ("3.ª pl. f.", "αυτές", "αυτές", "τις (τες)", "τους"), ("3.ª pl. n.", "αυτά", "αυτά", "τα", "τους")],
        note="El genitivo débil expresa el complemento indirecto (Μου δίνει = me da) y la posesión (το σπίτι μου = mi casa)."))
    T.append(static_table("el", "numbers", "Números que concuerdan en género",
        ["Masculino", "Femenino", "Neutro"],
        [("1", "ένας", "μία / μια", "ένα"), ("3", "τρεις", "τρεις", "τρία"), ("4", "τέσσερις", "τέσσερις", "τέσσερα"),
         ("13, 14", "δεκατρείς, δεκατέσσερις", "δεκατρείς, δεκατέσσερις", "δεκατρία, δεκατέσσερα"),
         ("200", "διακόσιοι", "διακόσιες", "διακόσια"), ("1000", "χίλιοι", "χίλιες", "χίλια")],
        note="Los demás números son invariables. Las horas son femeninas (στις τρεις), los precios en euros neutros (τρία ευρώ)."))
    T.append(static_table("el", "question-words", "Palabras interrogativas",
        ["Significado", "Ejemplo"],
        [("τι", "qué", "Τι κάνεις;"), ("ποιος, ποια, ποιο", "quién; cuál", "Ποιος είναι;"), ("πού", "dónde", "Πού μένεις;"),
         ("πότε", "cuándo", "Πότε φεύγεις;"), ("πώς", "cómo", "Πώς σε λένε;"), ("γιατί", "por qué", "Γιατί αργείς;"),
         ("πόσος, πόση, πόσο", "cuánto", "Πόσο κάνει;"), ("τίνος / ποιανού", "de quién", "Τίνος είναι αυτό;")],
        note="El signo de interrogación griego es «;». No existe signo de apertura."))

    G += [
        topic("el", "alphabet-stress", "Alfabeto, pronunciación y acento gráfico", "A1", """
El griego moderno usa 24 letras y una ortografía **histórica**: varias letras y combinaciones suenan igual. El sonido [i] se escribe de seis maneras (ι, η, υ, ει, οι, υι), [o] de dos (ο, ω) y [e] de dos (ε, αι). Por eso la ortografía de cada palabra se aprende con ella.

**El acento gráfico (τόνος)** se marca en toda palabra de dos o más sílabas, siempre en una de las **tres últimas** sílabas. Los monosílabos no lo llevan, salvo para distinguir: **ή** (o) frente a **η** (la), **πού / πώς** interrogativos frente a **που / πως** relativos.

El acento es **distintivo**: *νόμος* (ley) / *νομός* (prefectura), *πότε* (cuándo) / *ποτέ* (nunca). Cambiar el acento cambia la palabra.

**Consonantes sin equivalente exacto:** γ [ɣ] / [ʝ], δ [ð] (como la *d* de «cada»), θ [θ] (como la *z* castellana), χ [x] / [ç]. La β es siempre labiodental [v].
""", ["Leer en voz alta palabras con dígrafos", "Colocar el acento gráfico", "Distinguir pares mínimos por acento"],
            [("ο ουρανός είναι μπλέ", "ο ουρανός είναι μπλε", "Los monosílabos no llevan acento."),
             ("Που μένεις;", "Πού μένεις;", "El interrogativo lleva acento; el relativo, no."),
             ("ευχαριστώ [evxaristó]", "ευχαριστώ [efxaristó]", "ευ suena [ef] ante consonante sorda."),
             ("Ποτέ φεύγεις;", "Πότε φεύγεις;", "πότε (cuándo) ≠ ποτέ (nunca).")],
            [("Πότε έρχεσαι;", "¿Cuándo vienes?"), ("Δεν έρχομαι ποτέ.", "No vengo nunca."), ("Πού είναι το σπίτι που αγόρασες;", "¿Dónde está la casa que compraste?")],
            tables=["el:table:digraphs"], related=ids(L, "πότε", "ποτέ", "πού", "ευχαριστώ"),
            exams=["Ellinomatheia A1: comprensión oral y lectura de textos breves"], refs=[f"{REFS_H}, cap. 1", f"{REFS_T}, §§ 1-60"], difficulty=True),

        topic("el", "articles-gender", "Artículo y género", "A1", """
El griego tiene **tres géneros** (masculino, femenino y neutro) y el artículo **se declina** en caso y número. El género del sustantivo no siempre coincide con el español: *η θάλασσα* (el mar, fem.), *το σπίτι* (la casa, neutro), *ο δρόμος* (la calle, masc.).

**Pistas por la terminación:**
- -ος → casi siempre masculino (ο δρόμος); hay femeninos cultos (η οδός, η μέθοδος).
- -ας, -ης, -ές → masculino.
- -α, -η → femenino.
- -ο, -ι, -μα, -ος (σκάφος) → neutro.

**El artículo es obligatorio** con nombres propios: *ο Γιάννης, η Μαρία*. Y se usa con posesivos: *το σπίτι μου* (mi casa).
""", ["Reconocer el género por la terminación", "Declinar el artículo", "Usar el artículo con nombres propios"],
            [("Γιάννης είναι εδώ.", "Ο Γιάννης είναι εδώ.", "Los nombres propios llevan artículo."),
             ("ο θάλασσα", "η θάλασσα", "θάλασσα es femenino."),
             ("είδα το Μαρία", "είδα τη Μαρία", "Acusativo femenino: τη(ν)."),
             ("τη πόλη", "την πόλη", "La -ν se mantiene ante π.")],
            [("Η Μαρία έχει ένα σπίτι στη θάλασσα.", "María tiene una casa en el mar."), ("Το όνομά μου είναι Πέτρος.", "Me llamo Pedro.")],
            tables=["el:table:articles"], related=ids(L, "θάλασσα", "σπίτι", "δρόμος", "όνομα"),
            exams=["Ellinomatheia A1: concordancia nominal básica"], refs=[f"{REFS_H}, cap. 2", f"{REFS_T}, §§ 260-279"]),

        topic("el", "fem-neut-declension", "Sustantivos femeninos y neutros", "A1", """
**Femeninos en -α y -η** (η χώρα, η ζωή): una sola forma en singular salvo el genitivo en **-ς** (της χώρας, της ζωής). Plural en **-ες** con genitivo acentuado en **-ών** (των χωρών, των ζωών). Algunos femeninos cultos o poco usados carecen de genitivo plural.

**Femeninos en -η con plural en -εις** (η πόλη → οι πόλεις, της πόλης / culto της πόλεως): son antiguos temas en -ι-. El genitivo plural es **των πόλεων** con el acento retrocedido.

**Neutros:**
- **-ο** (το βιβλίο): plural en **-α** (τα βιβλία); genitivo του βιβλίου / των βιβλίων.
- **-ι** (το παιδί): plural **-ιά** (τα παιδιά, con sinicesis), genitivo του παιδιού, των παιδιών.
- **-μα** (το όνομα): añaden **-ατ-** en los demás casos: του ονόματος, τα ονόματα, των ονομάτων.

Los neutros siempre tienen **nominativo = acusativo = vocativo**.
""", ["Declinar femeninos en -α/-η y en -η/-εις", "Declinar neutros en -ο, -ι y -μα"],
            [("της πόλεις", "της πόλης", "Genitivo singular de πόλη: -ης."),
             ("τα ονόμα", "τα ονόματα", "Los neutros en -μα añaden -ατ-."),
             ("του παιδί", "του παιδιού", "Genitivo de los neutros en -ι: -ιού."),
             ("οι χώρας", "οι χώρες", "Plural femenino en -ες.")],
            [("Η Αθήνα είναι η πρωτεύουσα της χώρας.", "Atenas es la capital del país."), ("Τα παιδιά παίζουν στον δρόμο.", "Los niños juegan en la calle.")],
            tables=["el:table:f-a", "el:table:f-i", "el:table:f-i-eis", "el:table:n-o", "el:table:n-i", "el:table:n-ma"],
            related=ids(L, "χώρα", "ζωή", "πόλη", "παιδί", "βιβλίο", "όνομα"),
            exams=["Ellinomatheia A1-A2: uso del genitivo posesivo"], refs=[f"{REFS_H}, cap. 2", f"{REFS_T}, §§ 331-420"]),

        topic("el", "adjectives", "Adjetivos: concordancia y tipos", "A2", """
El adjetivo concuerda con el sustantivo en **género, número y caso**, y suele ir **delante** de él: *ένα ωραίο σπίτι*.

**Tipo -ος, -η, -ο** (καλός, καλή, καλό): el más frecuente.
**Tipo -ος, -α, -ο** cuando el tema termina en vocal (ωραίος, ωραία, ωραίο) o en -ρ- en algunos (ελαφρός, ελαφριά).
**Tipo -ύς, -ιά, -ύ** (βαθύς, βαθιά, βαθύ): plural *βαθιοί, βαθιές, βαθιά*.
**Tipo -ής, -ής, -ές** (ακριβής, ακριβές): cultos, plural -είς / -ή.
**Indeclinables**: muchos colores tomados de otras lenguas (μπλε, γκρι, ροζ, μωβ).

Con el adjetivo **pospuesto se repite el artículo**: *το σπίτι το ωραίο* (enfático).
""", ["Concordar adjetivo y sustantivo", "Declinar los tipos -ος/-η/-ο, -ος/-α/-ο y -ύς/-ιά/-ύ"],
            [("μια ωραίο πόλη", "μια ωραία πόλη", "Concordancia en femenino."),
             ("τα μπλέ μάτια", "τα μπλε μάτια", "μπλε es indeclinable y monosílabo."),
             ("μια βαθύ θάλασσα", "μια βαθιά θάλασσα", "Femenino de βαθύς: βαθιά."),
             ("ο σπίτι μεγάλο", "το μεγάλο σπίτι", "El adjetivo antepuesto concuerda con el neutro.")],
            [("Είναι ένα καλό βιβλίο.", "Es un buen libro."), ("Η θάλασσα είναι βαθιά εδώ.", "El mar es profundo aquí.")],
            tables=["el:table:adj-ωραίος", "el:table:adj-καλός", "el:table:adj-βαθύς"], related=ids(L, "ωραίος", "καλός", "βαθύς", "μπλε"),
            exams=["Ellinomatheia A2: descripción de personas y lugares"], refs=[f"{REFS_H}, cap. 3", f"{REFS_T}, §§ 360-400"]),

        topic("el", "present-conjugations", "El presente: las tres conjugaciones", "A1", """
Los verbos griegos se citan en **1.ª persona del presente** (no hay infinitivo). Hay tres grandes modelos:

1. **Conjugación A** (acento en la raíz): γράφω, γράφεις, γράφει, γράφουμε, γράφετε, γράφουν.
2. **Conjugación B1** (-άω / -ώ, acento en la terminación): αγαπώ (αγαπάω), αγαπάς, αγαπά(ει), αγαπάμε, αγαπάτε, αγαπούν(ε).
3. **Conjugación B2** (-ώ, -είς): μπορώ, μπορείς, μπορεί, μπορούμε, μπορείτε, μπορούν.

**Verbos en -ομαι** (voz medio-pasiva o deponentes): έρχομαι, έρχεσαι, έρχεται, ερχόμαστε, έρχεστε, έρχονται. Nota el acento que se desplaza en la 1.ª plural.

Las formas B1 tienen variantes populares y cultas (αγαπάει / αγαπά, αγαπούν / αγαπάνε); todas son correctas.
""", ["Identificar la conjugación de un verbo", "Conjugar el presente de A, B1, B2 y -ομαι"],
            [("αυτός γράφη", "αυτός γράφει", "3.ª sg. de la conjugación A: -ει."),
             ("εμείς μπορόυμε", "εμείς μπορούμε", "El acento va sobre la υ del dígrafo ου: -ούμε."),
             ("έρχομαστε", "ερχόμαστε", "En la 1.ª pl. de -ομαι el acento avanza."),
             ("αγαπείς", "αγαπάς", "αγαπώ es B1: αγαπάς, no -είς.")],
            [("Τι γράφεις;", "¿Qué escribes?"), ("Σε αγαπώ πολύ.", "Te quiero mucho."), ("Πότε έρχεστε;", "¿Cuándo venís?")],
            tables=["el:table:grafo-active", "el:table:prs-agapo", "el:table:prs-boro", "el:table:prs-erchomai"],
            related=ids(L, "γράφω", "αγαπώ", "μπορώ", "έρχομαι"),
            exams=["Ellinomatheia A1: presentarse y hablar de la rutina"], refs=[f"{REFS_H}, cap. 5", f"{REFS_T}, §§ 520-560"], difficulty=True),

        topic("el", "eimai-echo", "είμαι y έχω", "A1", """
**είμαι** (ser / estar) es irregular y no tiene aoristo: en pasado solo existe el imperfecto (**ήμουν, ήσουν, ήταν, ήμαστε, ήσαστε, ήταν**). El griego no distingue «ser» y «estar»: *Είμαι Ισπανός* (soy español), *Είμαι κουρασμένος* (estoy cansado).

**έχω** (tener / haber) tampoco tiene aoristo: el pasado es **είχα**. Además es el auxiliar de los tiempos compuestos: *έχω γράψει* (he escrito), *είχα γράψει* (había escrito).

La edad se expresa con **είμαι + χρονών**: *Είμαι τριάντα χρονών* (tengo treinta años). El tiempo atmosférico usa **κάνει**: *κάνει κρύο* (hace frío).
""", ["Conjugar είμαι y έχω en presente y pasado", "Expresar edad, estado y posesión"],
            [("Έχω τριάντα χρόνια.", "Είμαι τριάντα χρονών.", "La edad se dice con είμαι."),
             ("Έχει κρύο.", "Κάνει κρύο.", "El tiempo atmosférico usa κάνει.")],
            [("Είμαι από την Ισπανία.", "Soy de España."), ("Χθες ήμουν άρρωστος.", "Ayer estaba enfermo."), ("Έχω δύο αδέρφια.", "Tengo dos hermanos.")],
            tables=["el:table:prs-eimai"], related=ids(L, "είμαι", "έχω"),
            exams=["Ellinomatheia A1: presentarse"], refs=[f"{REFS_H}, cap. 5"]),

        topic("el", "pronouns-clitics", "Pronombres personales débiles y su posición", "A2", """
Los pronombres **débiles** (με, σε, τον, τη, το…; μου, σου, του…) son átonos y van **pegados al verbo**:

- **Delante** del verbo conjugado, de να, θα, δεν, μην: *Τον βλέπω. Θα σου το δώσω. Μην το πεις.*
- **Detrás** del **imperativo** y del **gerundio**: *Δώσε μου το! Βλέποντάς τον…*

Cuando hay dos, el **genitivo (indirecto) va antes del acusativo (directo)**: *σου το λέω* (te lo digo); con imperativo: *δώσ' μου το*.

Los pronombres **fuertes** (εμένα, εσένα, αυτόν…) se usan para énfasis o tras preposición: *Εμένα μου αρέσει* (a mí me gusta), *για σένα*.

**Doblado del objeto.** Es frecuente retomar un complemento ya mencionado: *Τον Γιάννη τον ξέρω* (a Juan lo conozco).

Atención al **acento de enclisis**: si tras una palabra proparoxítona viene un débil, se añade un segundo acento: *το όνομά μου, ο δάσκαλός μας*.
""", ["Colocar pronombres débiles", "Combinar indirecto y directo", "Aplicar el acento de enclisis"],
            [("Βλέπω τον.", "Τον βλέπω.", "Con el verbo conjugado el débil va delante."),
             ("Το μου δίνει.", "Μου το δίνει.", "Genitivo antes que acusativo."),
             ("Πες το μου.", "Πες μου το.", "Tras imperativo: indirecto + directo."),
             ("το όνομα μου", "το όνομά μου", "Proparoxítono + débil: segundo acento.")],
            [("Σου το είπα χθες.", "Te lo dije ayer."), ("Πες μου την αλήθεια.", "Dime la verdad."), ("Εμένα μου αρέσει η θάλασσα.", "A mí me gusta el mar.")],
            tables=["el:table:pronouns"], related=ids(L, "αρέσω", "δίνω", "λέω"),
            exams=["Ellinomatheia A2: uso de pronombres en interacción oral"], refs=[f"{REFS_H}, cap. 3 (pronombres débiles)"], difficulty=True),

        topic("el", "na-subjunctive", "No hay infinitivo: να + subjuntivo", "A2", """
El griego moderno **no tiene infinitivo**. Donde el español usa infinitivo, el griego usa **να + verbo conjugado** (subjuntivo), concordado con su sujeto:

- *Θέλω να φύγω.* (quiero irme) — *Θέλω να φύγεις.* (quiero que te vayas).
- *Μπορώ να έρθω;* (¿puedo venir?)
- *Πρέπει να διαβάσουμε.* (tenemos que estudiar) — πρέπει es impersonal e invariable.

**Elección de aspecto tras να:**
- **Perfectivo** (raíz de aoristo) para una acción puntual: *Θέλω να σου γράψω ένα γράμμα.*
- **Imperfectivo** (raíz de presente) para una acción habitual o en curso: *Θέλω να σου γράφω κάθε μέρα.*

La negación tras να es **μην**: *Σου λέω να μην έρθεις.*
""", ["Sustituir el infinitivo por να + subjuntivo", "Elegir aspecto tras να", "Negar con μην"],
            [("Θέλω φύγω.", "Θέλω να φύγω.", "Es obligatorio να."),
             ("Πρέπω να πάω.", "Πρέπει να πάω.", "πρέπει es impersonal."),
             ("Θέλω να δεν έρθεις.", "Θέλω να μην έρθεις.", "Tras να la negación es μην."),
             ("Μπορώ να έρχομαι αύριο; (una vez)", "Μπορώ να έρθω αύριο;", "Acción puntual: subjuntivo perfectivo.")],
            [("Θέλω να μάθω ελληνικά.", "Quiero aprender griego."), ("Πρέπει να φύγουμε νωρίς.", "Tenemos que irnos pronto."), ("Του είπα να μην αργήσει.", "Le dije que no llegara tarde.")],
            related=ids(L, "θέλω", "μπορώ", "πρέπει", "φεύγω"),
            exams=["Ellinomatheia A2: expresar deseo, capacidad y obligación"], refs=[f"{REFS_H}, cap. 5 (subjuntivo) y 10"], difficulty=True),

        topic("el", "future", "El futuro: θα + presente o subjuntivo", "A2", """
El futuro se forma con la partícula invariable **θα**:

- **Futuro continuo** = θα + presente: acción en curso o repetida. *Θα γράφω κάθε μέρα.* (escribiré cada día)
- **Futuro simple** = θα + subjuntivo perfectivo: acción única. *Θα σου γράψω αύριο.* (te escribiré mañana)
- **Futuro perfecto** = θα + έχω + forma invariable: *Θα έχω τελειώσει ως τις πέντε.* (habré terminado para las cinco)

**θα + imperfecto** expresa el **condicional**: *Θα ήθελα έναν καφέ* (querría un café). **θα** también expresa probabilidad: *Θα είναι δέκα η ώρα* (serán las diez).

La negación va delante: **δεν θα**.
""", ["Formar los futuros continuo, simple y perfecto", "Expresar cortesía con θα + imperfecto"],
            [("Θα γράφω το γράμμα αύριο (una vez).", "Θα γράψω το γράμμα αύριο.", "Acción única: θα + perfectivo."),
             ("Θα δεν έρθω.", "Δεν θα έρθω.", "La negación precede a θα."),
             ("Θέλω έναν καφέ. (en una petición formal)", "Θα ήθελα έναν καφέ, παρακαλώ.", "θα + imperfecto = condicional de cortesía.")],
            [("Αύριο θα πάμε στη θάλασσα.", "Mañana iremos a la playa."), ("Θα ήθελα να κλείσω ένα δωμάτιο.", "Quisiera reservar una habitación.")],
            related=ids(L, "θα"), exams=["Ellinomatheia A2: planes y proyectos"], refs=[f"{REFS_H}, cap. 5"]),

        topic("el", "imperfect-vs-aorist", "Imperfecto frente a aoristo", "A2", """
El pasado griego distingue el **aspecto**, igual que el español entre «escribía» y «escribí»:

- **Aoristo** (perfectivo): acción completa, puntual, vista como un todo. *Χθες έγραψα ένα γράμμα.*
- **Imperfecto** (imperfectivo): acción en curso, habitual o de fondo. *Όταν ήμουν μικρός, έγραφα ποιήματα.*

La correspondencia con el español es **bastante buena**: pretérito indefinido ≈ aoristo; pretérito imperfecto ≈ imperfecto. Diferencia: el español usa a menudo el pretérito perfecto («he escrito») donde el griego prefiere el **aoristo**: *Σήμερα έφαγα πολύ* (hoy he comido mucho). El perfecto griego (έχω φάει) se reserva para resultados presentes o experiencias.

Típicamente: **όταν + aoristo, imperfecto de fondo**: *Όταν μπήκε, διάβαζα.* (cuando entró, yo leía).
""", ["Elegir entre imperfecto y aoristo", "Narrar con acciones de fondo y acciones puntuales"],
            [("Έχω φάει πολύ σήμερα (narración neutra).", "Έφαγα πολύ σήμερα.", "En griego se prefiere el aoristo."),
             ("Όταν ήμουν παιδί, έπαιξα στον δρόμο κάθε μέρα.", "Όταν ήμουν παιδί, έπαιζα στον δρόμο κάθε μέρα.", "Acción habitual: imperfecto."),
             ("Χθες διάβαζα όλο το βιβλίο (y lo terminé).", "Χθες διάβασα όλο το βιβλίο.", "Acción completa: aoristo.")],
            [("Όταν χτύπησε το τηλέφωνο, έτρωγα.", "Cuando sonó el teléfono, estaba comiendo."), ("Πέρσι πήγαμε στην Κρήτη.", "El año pasado fuimos a Creta.")],
            tables=["el:table:grafo-active"], related=ids(L, "γράφω", "τρώω", "παίζω", "διαβάζω"),
            exams=["Ellinomatheia A2-B1: narrar experiencias pasadas"], refs=[f"{REFS_H}, cap. 4"], difficulty=True),

        topic("el", "negation", "La negación: δεν, μην, όχι", "A1", """
- **δεν (δε)**: niega el indicativo y el futuro. *Δεν ξέρω. Δεν θα έρθω.*
- **μην (μη)**: niega el subjuntivo (tras να, ας), el imperativo y expresa temor. *Να μην αργήσεις. Μην τρέχεις! Φοβάμαι μην βρέξει.*
- **όχι**: «no» como respuesta y para negar un elemento sin verbo. *Όχι, ευχαριστώ. Θέλω καφέ, όχι τσάι.*

La doble negación es **obligatoria** con τίποτα, κανείς, ποτέ, πουθενά: *Δεν είδα κανέναν* (no vi a nadie). Igual que en español.

El imperativo **no se niega directamente**: se usa **μην + subjuntivo**: *Μη μου το πεις!* (¡no me lo digas!).
""", ["Elegir entre δεν, μην y όχι", "Negar el imperativo"],
            [("Μην ξέρω.", "Δεν ξέρω.", "Indicativo: δεν."),
             ("Δεν τρέχεις! (prohibición)", "Μην τρέχεις!", "Prohibición: μην."),
             ("Είδα κανέναν.", "Δεν είδα κανέναν.", "Doble negación obligatoria."),
             ("Μη πεις μου το.", "Μη μου το πεις.", "Con μην los débiles van delante.")],
            [("Δεν έχω χρόνο.", "No tengo tiempo."), ("Μην ανησυχείς!", "¡No te preocupes!"), ("— Θέλεις κι άλλο; — Όχι, ευχαριστώ.", "— ¿Quieres más? — No, gracias.")],
            related=ids(L, "δεν", "μην", "όχι", "τίποτα", "κανείς"),
            exams=["Ellinomatheia A1: rechazar, prohibir"], refs=[f"{REFS_H}, cap. 10 (negación)"]),

        topic("el", "questions", "Preguntas y palabras interrogativas", "A1", """
Una pregunta total se forma **solo con la entonación** (subida al final): *Έρχεσαι;* (¿vienes?). No hay inversión obligatoria.

Las preguntas parciales empiezan por un interrogativo. **ποιος** se declina como adjetivo (ποιος, ποια, ποιο; ποιον, ποιαν…) y concuerda con aquello por lo que se pregunta: *Ποια είναι η αδερφή σου;*

**πόσος** también concuerda: *Πόσα χρόνια; Πόσες ώρες;* La pregunta por el precio es *Πόσο κάνει;* o *Πόσο κοστίζει;*

El signo **;** es la interrogación griega; el punto y coma se escribe **·** (punto alto).
""", ["Formular preguntas totales y parciales", "Concordar ποιος y πόσος"],
            [("¿Πού μένεις?", "Πού μένεις;", "El griego usa «;» y no tiene signo de apertura."),
             ("Ποιος είναι η μητέρα σου;", "Ποια είναι η μητέρα σου;", "ποιος concuerda: femenino ποια."),
             ("Πόσο ώρες;", "Πόσες ώρες;", "πόσος concuerda con el sustantivo.")],
            [("Πώς σε λένε;", "¿Cómo te llamas?"), ("Πόσο κάνει αυτό;", "¿Cuánto cuesta esto?"), ("Γιατί δεν ήρθες;", "¿Por qué no viniste?")],
            tables=["el:table:question-words"], related=ids(L, "πώς", "πού", "πότε", "γιατί", "πόσος", "ποιος"),
            exams=["Ellinomatheia A1: pedir información"], refs=[f"{REFS_H}, cap. 8"]),

        topic("el", "numbers-agreement", "Números y concordancia", "A1", """
Solo varían los números **1, 3, 4** (y sus compuestos: 13, 14, 21, 23…) y las **centenas a partir de 200** y **1000**:

- 1: **ένας** (m.), **μία/μια** (f.), **ένα** (n.); es también el artículo indefinido.
- 3: **τρεις** (m./f.), **τρία** (n.); 4: **τέσσερις** (m./f.), **τέσσερα** (n.).
- 200–900: διακόσιοι, -ες, -α; 1000: χίλιοι, χίλιες, χίλια.

Las **horas** son femeninas (η ώρα): *στις τρεις, στη μία*. Los **euros** son neutros e indeclinables: *τρία ευρώ, τέσσερα ευρώ*. Los años: *το 2024 = το δύο χιλιάδες είκοσι τέσσερα*.
""", ["Concordar los números variables", "Decir la hora y los precios"],
            [("τρεις ευρώ", "τρία ευρώ", "ευρώ es neutro."),
             ("στις τρία", "στις τρεις", "Las horas son femeninas."),
             ("διακόσια γυναίκες", "διακόσιες γυναίκες", "Las centenas concuerdan en género.")],
            [("Έχω τρία παιδιά.", "Tengo tres hijos."), ("Το τρένο φεύγει στις τέσσερις.", "El tren sale a las cuatro."), ("Κάνει τέσσερα ευρώ.", "Cuesta cuatro euros.")],
            tables=["el:table:numbers"], related=ids(L, "ένας", "τρεις", "τέσσερις", "ώρα", "ευρώ"),
            exams=["Ellinomatheia A1: números, horas, precios"], refs=[f"{REFS_H}, cap. 3 (numerales)"]),

        topic("el", "possessives-demonstratives", "Posesivos y demostrativos", "A1", """
**Posesión.** Se expresa con el **genitivo débil** del pronombre **detrás** del sustantivo, que lleva artículo: *το σπίτι μου* (mi casa), *η μητέρα σου* (tu madre), *τα παιδιά τους* (sus hijos, de ellos). Para énfasis: **δικός μου, δική μου, δικό μου** (mío): *Αυτό είναι δικό μου.*

**Demostrativos:** **αυτός, αυτή, αυτό** (este / ese) y **εκείνος, εκείνη, εκείνο** (aquel). Van con **artículo**: *αυτό το βιβλίο* (este libro), *εκείνη η μέρα* (aquel día). **τέτοιος** = tal, así; **τόσος** = tanto.
""", ["Expresar posesión con μου, σου…", "Usar δικός μου", "Usar demostrativos con artículo"],
            [("μου σπίτι", "το σπίτι μου", "El posesivo débil va detrás del nombre con artículo."),
             ("αυτό βιβλίο", "αυτό το βιβλίο", "El demostrativo exige artículo."),
             ("Είναι μου.", "Είναι δικό μου.", "Posesivo predicativo: δικός.")],
            [("Η αδερφή μου μένει στη Θεσσαλονίκη.", "Mi hermana vive en Salónica."), ("Αυτό το σπίτι είναι δικό μας.", "Esta casa es nuestra."), ("Θυμάσαι εκείνη τη μέρα;", "¿Recuerdas aquel día?")],
            related=ids(L, "δικός", "αυτός", "εκείνος", "τέτοιος", "τόσος"),
            exams=["Ellinomatheia A1: hablar de la familia"], refs=[f"{REFS_H}, cap. 3"]),

        topic("el", "comparison", "Comparativo y superlativo", "A2", """
**Comparativo:**
- Analítico: **πιο** + adjetivo: *πιο μεγάλος* (más grande).
- Sintético: raíz + **-ότερος / -ύτερος**: *μεγαλύτερος, ωραιότερος, καλύτερος* (irregular), *χειρότερος* (peor).

El segundo término va con **από + acusativo** o **παρά + nominativo/caso del primer término** (más culto): *Ο Γιάννης είναι πιο ψηλός από τον Πέτρο.*

**Superlativo relativo:** artículo + comparativo: *ο πιο μεγάλος, ο μεγαλύτερος* (el más grande).
**Superlativo absoluto:** **πολύ** + adjetivo o la forma en **-ότατος**: *πολύ καλός, άριστος, ελάχιστος*.
""", ["Formar comparativos analíticos y sintéticos", "Construir el segundo término con από"],
            [("πιο καλύτερος", "καλύτερος / πιο καλός", "No se combinan πιο y -ότερος."),
             ("πιο μεγάλος από ο Πέτρος", "πιο μεγάλος από τον Πέτρο", "από rige acusativo."),
             ("ο πιο καλό", "το πιο καλό", "El artículo concuerda.")],
            [("Η Αθήνα είναι μεγαλύτερη από τη Θεσσαλονίκη.", "Atenas es más grande que Salónica."), ("Είναι ο καλύτερος φίλος μου.", "Es mi mejor amigo.")],
            related=ids(L, "πιο", "καλύτερος", "χειρότερος", "μεγάλος"),
            exams=["Ellinomatheia A2: comparar"], refs=[f"{REFS_H}, cap. 3 (comparación)"]),

        topic("el", "imperative", "El imperativo", "A2", """
El imperativo existe en **2.ª persona** (singular y plural) y en los dos aspectos:

- **Perfectivo** (orden puntual, el más frecuente): *γράψε, γράψτε; διάβασε, διαβάστε*.
- **Imperfectivo** (acción continua o repetida): *γράφε, γράφετε; διάβαζε*.

Muchos verbos de altísima frecuencia tienen **imperativos irregulares**: *έλα / ελάτε* (ven), *πες / πείτε* (di), *δες / δείτε* (mira), *φέρε / φέρτε* (trae), *πιες / πιείτε* (bebe), *βγες / βγείτε* (sal), *μπες / μπείτε* (entra), *φάε / φάτε* (come).

Para las demás personas y para la negación se usa **ας** / **να** / **μην + subjuntivo**: *Ας πάμε!* (¡vamos!), *Μην το πεις!*
""", ["Formar el imperativo perfectivo e imperfectivo", "Usar imperativos irregulares", "Exhortar con ας"],
            [("Δεν γράψε!", "Μη γράψεις!", "El imperativo no se niega: μην + subjuntivo."),
             ("Έρχεσε!", "Έλα!", "έρχομαι tiene imperativo irregular."),
             ("Ας πηγαίνουμε! (para irse ahora)", "Ας πάμε!", "Exhortación puntual: subjuntivo perfectivo.")],
            [("Έλα εδώ!", "¡Ven aquí!"), ("Διάβασε αυτό το βιβλίο.", "Lee este libro."), ("Πείτε μου την αλήθεια.", "Díganme la verdad.")],
            tables=["el:table:imp-grafo", "el:table:imp-diavazo", "el:table:imp-agapo"], related=ids(L, "έρχομαι", "λέω", "βλέπω", "φέρνω", "πίνω"),
            exams=["Ellinomatheia A2: dar instrucciones"], refs=[f"{REFS_H}, cap. 5 (imperativo)"]),
    ]
    return G, T, []
