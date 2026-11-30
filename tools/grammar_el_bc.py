"""Fase 4 · bloques 2-4: gramática griega B1, B2 y C1."""
from gram_common import *
from grammar_el_a import ids, P, REFS_H, REFS_T

KLAIRIS = "Κλαίρης & Μπαμπινιώτης, Γραμματική της Νέας Ελληνικής (Ελληνικά Γράμματα, 2004)"
CGL = "Centro de Lengua Griega (ΚΕΓ), descriptores del Certificado de Griego (Ellinomatheia)"


def build(L):
    T, G = [], []
    for lem, tid in (("αγαπώ", "agapo"), ("θεωρώ", "theoro"), ("πληρώνω", "plirono")):
        lx = find(L, lem, "verb")
        T.append(table("el", f"pass-{tid}", f"{lem} — voz medio-pasiva", lx, ["Presente", "Imperfecto", "Aoristo", "Subj. perf."],
                       [(l, [["V", "IND", "PRS", "IPFV", "PASS", p, n], ["V", "IND", "PST", "IPFV", "PASS", p, n],
                             ["V", "IND", "PST", "PFV", "PASS", p, n], ["V", "SBJV", "NPST", "PFV", "PASS", p, n]]) for l, p, n in P],
                       note=f"Participio pasivo: {cell(lx, ['V.PTCP', 'PASS', 'PRF'])[0]}."))
    for lem, tid in (("θυμάμαι", "thymamai"), ("φοβάμαι", "fovamai"), ("κοιμάμαι", "koimamai")):
        lx = find(L, lem, "verb")
        T.append(table("el", f"dep-{tid}", f"{lem} — presente, imperfecto y aoristo", lx, ["Presente", "Imperfecto", "Aoristo"],
                       [(l, [["V", "IND", "PRS", "IPFV", "PASS", p, n], ["V", "IND", "PST", "IPFV", "PASS", p, n],
                             ["V", "IND", "PST", "PFV", "PASS", p, n]]) for l, p, n in P]))
    T.append(static_table("el", "perfect-tenses", "Tiempos compuestos",
        ["Formación", "Ejemplo"],
        [("Perfecto", "έχω + forma invariable (απαρέμφατο)", "έχω γράψει, έχω γραφτεί"),
         ("Pluscuamperfecto", "είχα + forma invariable", "είχα γράψει"),
         ("Futuro perfecto", "θα έχω + forma invariable", "θα έχω γράψει"),
         ("Perfecto resultativo (alternativo)", "έχω / είμαι + participio pasivo", "το έχω γραμμένο, είναι γραμμένο")],
        note="La forma invariable coincide con la 3.ª sg. del subjuntivo perfectivo: γράψει, αγαπήσει; pasiva: γραφτεί, αγαπηθεί."))
    T.append(static_table("el", "conditionals", "Oraciones condicionales",
        ["Prótasis (αν / εάν)", "Apódosis", "Ejemplo"],
        [("Real (presente / general)", "αν + presente", "presente / imperativo", "Αν βρέχει, μένω σπίτι."),
         ("Real (futuro)", "αν + subjuntivo perf.", "θα + subjuntivo perf.", "Αν έρθεις, θα φάμε μαζί."),
         ("Potencial / irreal de presente", "αν + imperfecto", "θα + imperfecto", "Αν είχα λεφτά, θα αγόραζα σπίτι."),
         ("Irreal de pasado", "αν + pluscuamperfecto (o imperf.)", "θα + pluscuamperfecto (o imperf.)", "Αν είχες έρθει, θα τον είχες δει.")],
        note="En el habla el irreal de pasado se forma a menudo con imperfecto en ambas partes: Αν ερχόσουν, θα τον έβλεπες."))
    T.append(static_table("el", "connectors", "Conectores del discurso",
        ["Valor", "Conectores"],
        [("Adición", "επίσης, επιπλέον, επιπροσθέτως, εξάλλου, ακόμη"), ("Oposición", "αλλά, όμως, ωστόσο, εντούτοις, αντίθετα, ενώ"),
         ("Concesión", "αν και, παρόλο που, μολονότι, έστω κι αν, παρά το γεγονός ότι"), ("Causa", "επειδή, γιατί, αφού, καθώς, διότι (culto)"),
         ("Consecuencia", "οπότε, επομένως, συνεπώς, άρα, γι' αυτό, ώστε"), ("Finalidad", "για να, ώστε να, προκειμένου να"),
         ("Reformulación / conclusión", "δηλαδή, με άλλα λόγια, εν κατακλείδι, συμπερασματικά")]))
    T.append(static_table("el", "learned-declension", "Declinaciones cultas frecuentes",
        ["Nom. sg.", "Gen. sg.", "Nom. pl.", "Gen. pl."],
        [("Femeninos en -ος", "η μέθοδος", "της μεθόδου", "οι μέθοδοι", "των μεθόδων"),
         ("Femeninos en -η (culto)", "η πόλη", "της πόλης / πόλεως", "οι πόλεις", "των πόλεων"),
         ("Neutros en -ος", "το μέγεθος", "του μεγέθους", "τα μεγέθη", "των μεγεθών"),
         ("Neutros en -ον", "το καθήκον", "του καθήκοντος", "τα καθήκοντα", "των καθηκόντων"),
         ("Neutros en -ός / -ώς", "το γεγονός", "του γεγονότος", "τα γεγονότα", "των γεγονότων"),
         ("Adjetivos en -ων", "ενδιαφέρων", "ενδιαφέροντος", "ενδιαφέροντες", "ενδιαφερόντων")],
        note="Formas heredadas de la katharévousa, normales en la lengua escrita y en el registro formal oral."))

    B1 = [
        topic("el", "passive-voice", "La voz medio-pasiva", "B1", """
Los verbos en **-ομαι / -ιέμαι / -ούμαι** tienen valor **pasivo** (*Το σπίτι χτίστηκε το 1990*), **reflexivo** (*ντύνομαι*, me visto), **recíproco** (*φιλιούνται*, se besan) o son **deponentes** sin activa (*έρχομαι, σκέφτομαι*).

**Formación** (ver tablas):
- Presente: γράφομαι, αγαπιέμαι / αγαπώμαι, θεωρούμαι.
- Imperfecto: γραφόμουν, αγαπιόμουν, θεωρούμουν.
- Aoristo: raíz pasiva + **-ηκα**: γράφτηκα, αγαπήθηκα, θεωρήθηκα, πληρώθηκα.
- Subjuntivo perfectivo: **-τώ / -θώ** tónico: να γραφτώ, να αγαπηθώ.

**El agente** se introduce con **από + acusativo**: *Το βιβλίο γράφτηκε από έναν νέο συγγραφέα.* En el habla se prefiere la activa.

Los **deponentes en -άμαι** (θυμάμαι, φοβάμαι, κοιμάμαι, λυπάμαι) tienen un paradigma propio: θυμάμαι, θυμάσαι, θυμάται, θυμόμαστε, θυμάστε, θυμούνται.
""", ["Conjugar la voz medio-pasiva", "Formar el aoristo pasivo", "Introducir el agente con από"],
            [("Το σπίτι χτίσθηκε.", "Το σπίτι χτίστηκε.", "La forma estándar moderna es -στ-; -σθ- es culta."),
             ("θυμάμε", "θυμόμαστε", "1.ª pl. de los verbos en -άμαι."),
             ("να αγαπήθω", "να αγαπηθώ", "El subjuntivo pasivo lleva el acento en la terminación.")],
            [("Ο νόμος ψηφίστηκε χθες.", "La ley se aprobó ayer."), ("Δεν θυμάμαι το όνομά του.", "No recuerdo su nombre."), ("Φοβάμαι τα σκυλιά.", "Me dan miedo los perros.")],
            tables=["el:table:pass-agapo", "el:table:pass-theoro", "el:table:pass-plirono", "el:table:dep-thymamai", "el:table:dep-fovamai", "el:table:dep-koimamai"],
            related=ids(L, "θυμάμαι", "φοβάμαι", "κοιμάμαι", "λυπάμαι", "έρχομαι", "σκέφτομαι"),
            exams=["Ellinomatheia B1: comprensión de textos informativos"], refs=[f"{REFS_H}, cap. 5", f"{REFS_T}, §§ 560-620"], difficulty=True),

        topic("el", "perfect-tenses", "Perfecto, pluscuamperfecto y futuro perfecto", "B1", """
Los tiempos compuestos se forman con **έχω** + una **forma invariable** (el antiguo infinitivo, απαρέμφατο), idéntica a la 3.ª persona del subjuntivo perfectivo: *έχω γράψει, έχει φύγει, έχουμε αγαπηθεί*.

**Uso del perfecto**: se usa **mucho menos** que el pretérito perfecto español. Expresa un resultado presente o una experiencia: *Έχεις πάει στην Κρήτη;* (¿has estado en Creta?). Para hechos de hoy se prefiere el aoristo: *Σήμερα δούλεψα πολύ.*

**Pluscuamperfecto**: *Όταν έφτασα, το τρένο είχε φύγει.*

**Futuro perfecto**: *Ως τις οκτώ θα έχω τελειώσει.*

Existe también una construcción **resultativa** con el participio pasivo: *Έχω το τραπέζι στρωμένο. Η πόρτα είναι κλειστή / κλειδωμένη.*
""", ["Formar los tiempos compuestos", "Elegir entre aoristo y perfecto"],
            [("Έχω γράψω.", "Έχω γράψει.", "Tras έχω va la forma invariable en -ει."),
             ("Σήμερα έχω ξυπνήσει νωρίς (narración).", "Σήμερα ξύπνησα νωρίς.", "Para hechos concluidos de hoy se prefiere el aoristo."),
             ("Είχα φύγω.", "Είχα φύγει.", "Pluscuamperfecto: είχα + forma invariable.")],
            [("Έχεις δει αυτή την ταινία;", "¿Has visto esta película?"), ("Όταν φτάσαμε, είχε ήδη φύγει.", "Cuando llegamos, ya se había ido."), ("Μέχρι αύριο θα έχω τελειώσει.", "Para mañana habré terminado.")],
            tables=["el:table:perfect-tenses"], related=ids(L, "έχω", "ήδη", "ακόμα"),
            exams=["Ellinomatheia B1: narración con anterioridad"], refs=[f"{REFS_H}, cap. 4 § perfect"], difficulty=True),

        topic("el", "participles-gerund", "Participio pasivo y gerundio", "B1", """
**Participio pasivo en -μένος, -μένη, -μένο**: se declina como un adjetivo y expresa estado resultante: *ανοιχτός / ανοιγμένος, γραμμένος, κουρασμένος, παντρεμένος*. Se forma sobre la raíz del aoristo pasivo: γράφτηκα → γραμμένος (con asimilación), πληρώθηκα → πληρωμένος, αγαπήθηκα → αγαπημένος.

**Gerundio (μετοχή ενεργητική) en -οντας / -ώντας**: invariable, se forma sobre la raíz del **presente**: γράφοντας, αγαπώντας, μπορώντας. Indica simultaneidad, modo o causa, y su sujeto debe ser el de la oración principal: *Περπατώντας, σκεφτόμουν.* Los pronombres débiles van **detrás**: *Βλέποντάς τον, χάρηκα.*

En el registro culto aparecen participios activos de presente en **-ων, -ουσα, -ον** (ενδιαφέρων, μέλλων) y pasivos en **-όμενος** (ερχόμενος, επόμενος): se ven en C1.
""", ["Formar y declinar el participio pasivo", "Usar el gerundio con su mismo sujeto"],
            [("Ήρθε τρέχοντα.", "Ήρθε τρέχοντας.", "El gerundio es invariable."),
             ("Τον βλέποντας…", "Βλέποντάς τον…", "Con gerundio el débil va detrás (con acento de enclisis)."),
             ("Η πόρτα είναι ανοιγμένος.", "Η πόρτα είναι ανοιγμένη.", "El participio concuerda en género.")],
            [("Είμαι πολύ κουρασμένος.", "Estoy muy cansado."), ("Μιλώντας με φίλους, ξεχνάω τα προβλήματα.", "Hablando con amigos, olvido los problemas."), ("Η αγαπημένη μου ταινία.", "Mi película favorita.")],
            related=ids(L, "κουρασμένος", "παντρεμένος", "αγαπημένος", "κλειστός"),
            exams=["Ellinomatheia B1"], refs=[f"{REFS_H}, cap. 5 (participles)"]),

        topic("el", "relative-clauses", "Oraciones de relativo: που, ο οποίος, όποιος, ό,τι", "B1", """
**που** es el relativo general e invariable, para personas y cosas, sujeto u objeto: *Ο φίλος που ήρθε. Το βιβλίο που διαβάζω.* Cuando el relativo es complemento indirecto o genitivo, se **retoma con un pronombre débil**: *Ο φίλος που του έδωσα το βιβλίο* (el amigo al que di el libro).

**ο οποίος, η οποία, το οποίο** se declina y es más formal; es obligatorio tras preposición: *Η εταιρεία για την οποία δουλεύω.* *Ο άνθρωπος με τον οποίο μίλησα.*

**Relativos libres**: **όποιος** (quien, el que), **ό,τι** (lo que, todo lo que; con coma para distinguirlo de ότι «que»), **όπου** (donde), **όπως** (como), **όσος** (cuanto): *Όποιος θέλει, να έρθει. Κάνε ό,τι θέλεις.*
""", ["Usar που con pronombre de retoma", "Usar ο οποίος tras preposición", "Distinguir ό,τι y ότι"],
            [("Η εταιρεία για που δουλεύω.", "Η εταιρεία για την οποία δουλεύω.", "Tras preposición: ο οποίος."),
             ("Κάνε ότι θέλεις.", "Κάνε ό,τι θέλεις.", "«lo que» se escribe ό,τι."),
             ("Ο φίλος που έδωσα το βιβλίο.", "Ο φίλος που του έδωσα το βιβλίο.", "Complemento indirecto: se retoma con του.")],
            [("Αυτή είναι η γυναίκα που σου είπα.", "Esta es la mujer de la que te hablé."), ("Όποιος βιάζεται σκοντάφτει.", "Quien tiene prisa tropieza."), ("Το σπίτι στο οποίο μένω είναι παλιό.", "La casa en la que vivo es vieja.")],
            related=ids(L, "που", "οποίος", "όποιος", "όπου", "όπως"),
            exams=["Ellinomatheia B1-B2: cohesión textual"], refs=[f"{REFS_H}, cap. 9 (relative clauses)"], difficulty=True),

        topic("el", "conditionals", "Oraciones condicionales", "B1", """
Las condicionales se introducen con **αν** (más culto: **εάν**). El sistema se basa en el **aspecto** y en el **imperfecto como irreal**:

- **Real**: αν + presente / subjuntivo → presente / θα + subjuntivo: *Αν έρθεις, θα πάμε σινεμά.*
- **Potencial e irreal de presente**: αν + **imperfecto** → θα + **imperfecto**: *Αν είχα χρόνο, θα διάβαζα περισσότερο.*
- **Irreal de pasado**: αν + pluscuamperfecto → θα + pluscuamperfecto: *Αν είχες έρθει, θα τον είχες γνωρίσει.*

Atención: a diferencia del español, **no hay subjuntivo imperfecto**; la irrealidad se marca con el imperfecto de indicativo. **θα** nunca aparece en la prótasis.

Otras conjunciones: **εκτός αν** (a menos que), **σε περίπτωση που** (en caso de que), **φτάνει να** (con tal de que).
""", ["Formar condicionales reales e irreales", "Evitar θα en la prótasis"],
            [("Αν θα έρθεις, θα πάμε σινεμά.", "Αν έρθεις, θα πάμε σινεμά.", "θα no va tras αν."),
             ("Αν έχω λεφτά, θα αγόραζα αυτοκίνητο.", "Αν είχα λεφτά, θα αγόραζα αυτοκίνητο.", "Irreal: imperfecto en ambas partes."),
             ("Αν είχες έρθεις…", "Αν είχες έρθει…", "Pluscuamperfecto: είχα + forma invariable.")],
            [("Αν βρέξει, δεν θα βγούμε.", "Si llueve, no saldremos."), ("Αν ήμουν στη θέση σου, θα το δεχόμουν.", "Si estuviera en tu lugar, lo aceptaría."), ("Εκτός αν αλλάξει ο καιρός.", "A menos que cambie el tiempo.")],
            tables=["el:table:conditionals"], related=ids(L, "αν", "εκτός", "περίπτωση"),
            exams=["Ellinomatheia B1-B2: formular hipótesis"], refs=[f"{REFS_H}, cap. 9 (conditional clauses)"], difficulty=True),

        topic("el", "complement-clauses", "Completivas y estilo indirecto: ότι, πως, να, αν", "B1", """
- **ότι / πως** + indicativo: hechos, opiniones y estilo indirecto: *Λέει ότι είναι άρρωστος. Νομίζω πως έχεις δίκιο.*
- **να** + subjuntivo: deseo, voluntad, mandato, capacidad: *Θέλω να έρθεις. Μου είπε να περιμένω.*
- **αν** (si) + indicativo: interrogativas indirectas totales: *Ρώτησε αν θα έρθω.*
- **που** tras verbos de emoción: *Χαίρομαι που ήρθες.* (me alegro de que hayas venido) — con indicativo, no con να.
- **μήπως / μην** tras verbos de temor: *Φοβάμαι μήπως αργήσουμε.*

En el **estilo indirecto** griego **no hay concordancia de tiempos** obligatoria: *Είπε ότι είναι κουρασμένος* (dijo que estaba cansado) mantiene el presente.

**λέω** cambia de significado: *λέω ότι* (digo que), *λέω να* (pienso / tengo intención de): *Λέω να φύγω.*
""", ["Elegir ότι, να, αν o που", "Construir el estilo indirecto sin concordancia de tiempos"],
            [("Χαίρομαι να ήρθες.", "Χαίρομαι που ήρθες.", "Emoción sobre un hecho: που + indicativo."),
             ("Μου είπε ότι να περιμένω.", "Μου είπε να περιμένω.", "Mandato indirecto: να."),
             ("Ρώτησε ότι θα έρθω.", "Ρώτησε αν θα έρθω.", "Interrogativa indirecta: αν.")],
            [("Νομίζω ότι έχεις δίκιο.", "Creo que tienes razón."), ("Χαίρομαι που σε βλέπω.", "Me alegro de verte."), ("Τον ρώτησα αν θέλει καφέ.", "Le pregunté si quería café.")],
            related=ids(L, "ότι", "πως", "νομίζω", "χαίρομαι", "μήπως"),
            exams=["Ellinomatheia B1: transmitir información"], refs=[f"{REFS_H}, cap. 9"], difficulty=True),

        topic("el", "temporal-causal", "Subordinadas temporales, causales y finales", "B1", """
**Temporales**: όταν (cuando), μόλις (en cuanto), αφού (después de que), πριν (να) (antes de que), ενώ / καθώς (mientras), ώσπου / μέχρι να (hasta que), από τότε που (desde que).
Con **valor futuro** llevan **subjuntivo perfectivo**, nunca θα: *Όταν τελειώσω, θα σε πάρω τηλέφωνο.* Tras **πριν** y **μέχρι** va **να**: *Πριν να φύγεις, πες μου.*

**Causales**: επειδή, γιατί, αφού (puesto que), καθώς, μια και (ya que). **αφού** es temporal (después de) o causal (puesto que) según el contexto.

**Finales**: **για να** + subjuntivo (para): *Ήρθα για να σε δω.* Con el mismo o distinto sujeto: el verbo concuerda siempre. Más formal: **προκειμένου να**.

**Consecutivas**: **ώστε (να)**, **που** tras τόσο: *Ήταν τόσο κουρασμένος που αποκοιμήθηκε.*
""", ["Usar el subjuntivo en temporales de futuro", "Expresar finalidad con για να"],
            [("Όταν θα τελειώσω, θα σε πάρω.", "Όταν τελειώσω, θα σε πάρω.", "Temporal de futuro: subjuntivo sin θα."),
             ("Ήρθα για σε δω.", "Ήρθα για να σε δω.", "Finalidad: για να."),
             ("Πριν θα φύγεις, πες μου.", "Πριν (να) φύγεις, πες μου.", "Tras πριν, subjuntivo sin θα.")],
            [("Μόλις φτάσεις, στείλε μου μήνυμα.", "En cuanto llegues, mándame un mensaje."), ("Πήγα στην Αθήνα για να βρω δουλειά.", "Fui a Atenas para buscar trabajo."), ("Αφού δεν θέλεις, δεν θα πάμε.", "Puesto que no quieres, no iremos.")],
            related=ids(L, "όταν", "μόλις", "αφού", "επειδή", "ώστε"),
            exams=["Ellinomatheia B1: relatos y argumentos sencillos"], refs=[f"{REFS_H}, cap. 9"], difficulty=True),

        topic("el", "adverbs", "Adverbios: formación y grados", "B1", """
Los adverbios de modo se forman sobre el **neutro plural** del adjetivo: *καλός → καλά, ωραίος → ωραία, γρήγορος → γρήγορα*. Los adjetivos cultos en **-ής** y algunos otros forman adverbios en **-ώς**: *ακριβής → ακριβώς, σαφής → σαφώς, ευτυχής → ευτυχώς*. Algunos tienen las dos formas con matiz distinto: *απλά* (de manera sencilla) / *απλώς* (simplemente); *τελευταία* (últimamente) / *τελευταίως* (culto).

**Comparación**: *πιο καλά / καλύτερα* (mejor), *πιο πολύ / περισσότερο* (más), *λιγότερο* (menos). Superlativo absoluto: *πάρα πολύ, άριστα, ελάχιστα*.

**Posición**: el adverbio suele ir tras el verbo: *Μιλάει καλά ελληνικά.*
""", ["Formar adverbios en -α y -ως", "Comparar adverbios"],
            [("Μιλάει καλός.", "Μιλάει καλά.", "El adverbio se forma con -α."),
             ("ακριβά (exactamente)", "ακριβώς", "ακριβά = caro; ακριβώς = exactamente."),
             ("πιο καλύτερα", "καλύτερα / πιο καλά", "No se combinan πιο y la forma sintética.")],
            [("Ευτυχώς δεν έβρεξε.", "Por suerte no llovió."), ("Είναι ακριβώς στις οκτώ.", "Son exactamente las ocho."), ("Οδηγεί πολύ γρήγορα.", "Conduce muy rápido.")],
            related=ids(L, "καλά", "ακριβώς", "ευτυχώς", "απλώς", "γρήγορα"),
            exams=["Ellinomatheia B1"], refs=[f"{REFS_H}, cap. 7 (adverbs)"]),

        topic("el", "impersonal", "Verbos y construcciones impersonales", "B1", """
Varios verbos se usan solo en **3.ª persona del singular**, con una completiva como sujeto:

- **πρέπει να** (hay que, tener que): *Πρέπει να φύγουμε.* Pasado: *έπρεπε να*. Probabilidad: *Πρέπει να είναι άρρωστος* (debe de estar enfermo).
- **χρειάζεται να** (es necesario): *Δεν χρειάζεται να έρθεις.*
- **φαίνεται ότι / πως** (parece que); **μου φαίνεται** (me parece).
- **αξίζει να** (vale la pena); **συμφέρει** (conviene); **επιτρέπεται / απαγορεύεται** (se permite / se prohíbe).
- **μου αρέσει** (me gusta), **μου λείπει** (lo echo de menos): la persona va en **genitivo débil** y lo que gusta es el sujeto: *Μου αρέσουν τα ταξίδια. Μου λείπεις.*

Fenómenos atmosféricos: *βρέχει, χιονίζει, φυσάει*.
""", ["Usar πρέπει να en presente y pasado", "Construir αρέσει y λείπει"],
            [("Πρέπουμε να φύγουμε.", "Πρέπει να φύγουμε.", "πρέπει es invariable."),
             ("Μου αρέσει τα ταξίδια.", "Μου αρέσουν τα ταξίδια.", "El verbo concuerda con lo que gusta."),
             ("Σε λείπω. (= te echo de menos)", "Μου λείπεις.", "Quien echa de menos va en genitivo débil; lo que falta es el sujeto.")],
            [("Δεν χρειάζεται να ανησυχείς.", "No hace falta que te preocupes."), ("Μου λείπει η θάλασσα.", "Echo de menos el mar."), ("Αξίζει να δεις αυτή την ταινία.", "Vale la pena que veas esta película.")],
            related=ids(L, "πρέπει", "χρειάζεται", "φαίνεται", "αξίζει", "αρέσω", "λείπω"),
            exams=["Ellinomatheia B1"], refs=[f"{REFS_H}, cap. 8"], difficulty=True),

        topic("el", "time-expressions", "Expresiones de tiempo y frecuencia", "B1", """
- **Fechas**: *στις 25 Μαρτίου* (el 25 de marzo; mes en genitivo), *το 1821* (en 1821), *τον Μάιο* (en mayo, acusativo sin preposición).
- **Duración**: *για δύο ώρες*, *επί δέκα χρόνια* (culto). **εδώ και** = desde hace: *Μένω εδώ και τρία χρόνια.* Con presente, como en español.
- **Hace**: *πριν από δύο μέρες / πριν δύο μέρες*.
- **Dentro de**: *σε δύο μέρες, μέσα σε μια ώρα*.
- **Frecuencia**: *κάθε μέρα, μια φορά τη βδομάδα, πότε πότε, σπάνια, συνήθως*.
- Muchos complementos temporales van en **acusativo sin preposición**: *Το πρωί πίνω καφέ. Τη Δευτέρα δουλεύω.*
""", ["Expresar fechas, duración y frecuencia"],
            [("Μένω εδώ από τρία χρόνια.", "Μένω εδώ εδώ και τρία χρόνια.", "«desde hace» = εδώ και."),
             ("στις 25 Μάρτιος", "στις 25 Μαρτίου", "El mes va en genitivo."),
             ("στη Δευτέρα (cada lunes)", "τη Δευτέρα", "Complemento temporal en acusativo sin σε.")],
            [("Ήρθε πριν από δύο ώρες.", "Llegó hace dos horas."), ("Θα γυρίσω σε μια βδομάδα.", "Volveré dentro de una semana."), ("Πηγαίνω στο γυμναστήριο δύο φορές τη βδομάδα.", "Voy al gimnasio dos veces por semana.")],
            related=ids(L, "εδώ", "πριν", "φορά", "συνήθως", "σπάνια"),
            exams=["Ellinomatheia A2-B1"], refs=[f"{REFS_H}, cap. 6"]),
    ]

    B2 = [
        topic("el", "subjunctive-uses", "Usos avanzados del subjuntivo: ας, μήπως, να independiente", "B2", """
El subjuntivo (να / ας + verbo) aparece también en **oraciones independientes**:

- **Deseo**: *Να είσαι καλά!* (¡que estés bien!), *Να ζήσετε!* (fórmula de boda).
- **Exhortación y concesión con ας**: *Ας πάμε! Ας έρθει, δεν με νοιάζει.* (que venga, me da igual).
- **Deseo irrealizable**: **να** / **μακάρι να** + imperfecto o pluscuamperfecto: *Μακάρι να ήσουν εδώ!* (¡ojalá estuvieras aquí!). *Μακάρι να το είχα ξέρει!*
- **Pregunta dubitativa**: *Τι να κάνω;* (¿qué voy a hacer?).
- **Temor y sospecha con μήπως**: *Μήπως ξέρεις πού είναι;* (¿por casualidad sabes…?), *Φοβάμαι μήπως αργήσει.*
- **Probabilidad en el pasado**: **θα** + aoristo / pluscuamperfecto: *Θα το ξέχασε.* (se le habrá olvidado).
""", ["Expresar deseos realizables e irrealizables", "Usar ας y μήπως"],
            [("Μακάρι είσαι εδώ!", "Μακάρι να ήσουν εδώ!", "Deseo irreal: μακάρι να + imperfecto."),
             ("Ας δεν αργήσουμε.", "Ας μην αργήσουμε.", "Negación tras ας: μην."),
             ("Ξέρετε πού είναι; (algo brusco con desconocidos)", "Μήπως ξέρετε πού είναι;", "μήπως suaviza la pregunta.")],
            [("Μακάρι να είχα περισσότερο χρόνο!", "¡Ojalá tuviera más tiempo!"), ("Ας ελπίσουμε ότι θα πάει καλά.", "Esperemos que salga bien."), ("Μήπως είδες τα κλειδιά μου;", "¿No habrás visto mis llaves?")],
            related=ids(L, "μακάρι", "ας", "μήπως"),
            exams=["Ellinomatheia B2: expresar actitud del hablante"], refs=[f"{REFS_H}, cap. 5 (subjunctive)", KLAIRIS], difficulty=True),

        topic("el", "concessive-contrast", "Concesión y contraste", "B2", """
- **αν και, παρόλο που, μολονότι, ενώ** + indicativo: *Αν και ήταν άρρωστος, ήρθε.* (aunque estaba enfermo, vino).
- **έστω κι αν / ακόμα κι αν** + indicativo o subjuntivo: concesión hipotética: *Ακόμα κι αν βρέξει, θα πάμε.* (aunque llueva…).
- **παρά** + acusativo (a pesar de): *Παρά τη βροχή, βγήκαμε.* **Παρά το γεγονός ότι** + indicativo (culto).
- **όσο κι αν** (por mucho que): *Όσο κι αν προσπαθήσω, δεν μπορώ.*
- **ωστόσο, όμως, εντούτοις, παρ' όλα αυτά** conectan oraciones independientes.

Diferencia con el español: el griego distingue el hecho real (**αν και** + indicativo) del hipotético (**ακόμα κι αν**), no por el modo sino por la conjunción.
""", ["Expresar concesión real e hipotética", "Usar παρά + acusativo"],
            [("Παρά της βροχής", "Παρά τη βροχή", "παρά concesivo rige acusativo."),
             ("Αν και θα βρέξει, θα πάμε (hipotético).", "Ακόμα κι αν βρέξει, θα πάμε.", "Concesión hipotética: ακόμα κι αν."),
             ("Όσο και προσπαθήσω", "Όσο κι αν προσπαθήσω", "Fórmula fija: όσο κι αν.")],
            [("Παρόλο που ήταν κουρασμένη, συνέχισε να δουλεύει.", "Aunque estaba cansada, siguió trabajando."), ("Παρά τις δυσκολίες, τα καταφέραμε.", "A pesar de las dificultades, lo conseguimos.")],
            tables=["el:table:connectors"], related=ids(L, "παρόλο", "ωστόσο", "εντούτοις", "παρά"),
            exams=["Ellinomatheia B2: textos argumentativos"], refs=[KLAIRIS, f"{REFS_H}, cap. 9"]),

        topic("el", "word-formation", "Formación de palabras: prefijos y sufijos", "B2", """
El griego forma vocabulario culto con gran regularidad; conocer los elementos multiplica la comprensión:

**Prefijos frecuentes**: **α(ν)-** negación (*άγνωστος, ανίκανος*), **ξανα-** repetición (*ξαναλέω*), **παρα-** exceso (*παρατρώω*), **κακο-** / **καλο-** (*κακοπέρασα, καλοπερνάω*), **συν-** (*συνεργάζομαι*), **υπερ-** / **υπο-** (*υπερβολή, υποτιμώ*), **αντι-** (*αντίθετος*), **δια-, επι-, προ-, απο-, εκ-/εξ-**.

**Sufijos**: **-της / -τρια** agente (*οδηγός → οδηγήτρια; ποδηλάτης*), **-ση / -ξη / -ψη** acción (*λύση, έκπληξη, σύλληψη*), **-μα** resultado (*γράμμα, πρόβλημα*), **-ότητα / -ία / -οσύνη** cualidad (*ταχύτητα, ελευθερία, καλοσύνη*), **-ικός / -ινός / -ένιος** adjetivos (*ιστορικός, πρωινός, ξύλινος, χρυσαφένιος*), **-άκι / -ίτσα / -ούλα** diminutivos.

**Compuestos**: dos raíces unidas por **-ο-**: *αγριογούρουνο, νυχτοπούλι, ξενοδοχείο*.
""", ["Reconocer prefijos y sufijos productivos", "Deducir el significado de palabras derivadas"],
            [("ανκαθαρός", "ακάθαρτος", "α- privativo con la raíz culta."),
             ("ξαναλέω = decir mal", "ξαναλέω = volver a decir", "ξανα- indica repetición."),
             ("η καλοσύνη = la belleza", "η καλοσύνη = la bondad", "-οσύνη forma cualidades a partir de καλός (bueno).")],
            [("Είναι άγνωστο πού βρίσκεται.", "Se desconoce dónde está."), ("Δεν θέλω να το ξαναπώ.", "No quiero repetirlo."), ("Ευχαριστώ για την καλοσύνη σας.", "Gracias por su amabilidad.")],
            related=ids(L, "άγνωστος", "ξαναλέω", "καλοσύνη", "ελευθερία", "λύση"),
            exams=["Ellinomatheia B2-C1: deducir vocabulario"], refs=["Ράλλη, Μορφολογία (Πατάκης, 2005)", f"{REFS_H}, cap. 11"]),

        topic("el", "learned-declension", "Declinaciones cultas: -ος femenino, -ος neutro, -ον, -ων, -εως", "B2", """
La lengua escrita y formal conserva **declinaciones heredadas de la katharévousa** que el estudiante de B2 debe reconocer y producir:

- **Femeninos en -ος**: *η μέθοδος, η οδός, η είσοδος, η έξοδος, η περίοδος, η διάλεκτος*. Se declinan como masculinos en -ος pero con artículo femenino.
- **Neutros en -ος** (*το μέγεθος, το πλήθος, το έθνος*): gen. *-ους*, pl. *-η*, gen. pl. *-ών*.
- **Neutros en -ον / -όν / -ός** (*το καθήκον, το προϊόν, το γεγονός*): radical en **-οντ- / -οτ-**: του καθήκοντος, τα προϊόντα, τα γεγονότα.
- **Genitivo culto en -εως** de los femeninos en -η / -ις: *της πόλεως, της τάξεως* en expresiones fijas: *εν τάξει, λόγω της θέσεως*.
- **Adjetivos y participios en -ων, -ουσα, -ον**: *ενδιαφέρων, μέλλων, τρέχων*.
""", ["Declinar femeninos y neutros en -ος", "Reconocer genitivos cultos"],
            [("ο μέθοδος", "η μέθοδος", "μέθοδος es femenino."),
             ("του μεγέθου", "του μεγέθους", "Neutro en -ος: genitivo -ους."),
             ("τα γεγονός", "τα γεγονότα", "Plural con el radical -οτ-.")],
            [("Η μέθοδος αυτή είναι αποτελεσματική.", "Este método es eficaz."), ("Τα προϊόντα της εταιρείας.", "Los productos de la empresa."), ("Είναι ένα ενδιαφέρον βιβλίο.", "Es un libro interesante.")],
            tables=["el:table:learned-declension"], related=ids(L, "μέθοδος", "μέγεθος", "καθήκον", "προϊόν", "γεγονός", "ενδιαφέρων"),
            exams=["Ellinomatheia B2-C1: textos periodísticos y administrativos"], refs=[f"{REFS_T}, §§ 300-420", f"{REFS_H}, cap. 2"], difficulty=True),

        topic("el", "aspect-nuances", "Matices del aspecto", "B2", """
La oposición **imperfectivo / perfectivo** recorre todo el verbo griego y tiene matices que van más allá del pasado:

- **Imperativo**: el perfectivo es una orden puntual (*Κλείσε την πόρτα*); el imperfectivo, una instrucción general o insistente (*Κλείνε την πόρτα όταν βγαίνεις*; *Έλα, μίλα!*).
- **Negación del imperativo**: *Μην ανοίξεις!* (no abras ahora) frente a *Μην ανοίγεις!* (deja de abrir / no abras nunca).
- **Tras να**: *Μπορείς να μου γράψεις;* (una vez) / *Μπορείς να μου γράφεις;* (regularmente).
- **Futuro**: *Θα σου τηλεφωνώ* (te llamaré a menudo) / *Θα σου τηλεφωνήσω* (te llamaré).
- **Verbos de inicio y fin** (*αρχίζω, σταματώ, συνεχίζω*) van con **να + imperfectivo**: *Άρχισε να βρέχει.*
""", ["Elegir aspecto en imperativo, futuro y tras να"],
            [("Άρχισε να βρέξει.", "Άρχισε να βρέχει.", "Tras αρχίζω: imperfectivo."),
             ("Σταμάτα να φωνάξεις!", "Σταμάτα να φωνάζεις!", "Tras σταματώ: imperfectivo."),
             ("Θα σου τηλεφωνώ αύριο (una vez).", "Θα σου τηλεφωνήσω αύριο.", "Acción única: perfectivo.")],
            [("Σταμάτησε να καπνίζει.", "Dejó de fumar."), ("Μην ανησυχείς, θα σου γράφω κάθε μέρα.", "No te preocupes, te escribiré cada día.")],
            related=ids(L, "αρχίζω", "σταματώ", "συνεχίζω"),
            exams=["Ellinomatheia B2"], refs=[f"{REFS_H}, cap. 4", "Mackridge, The Modern Greek Language (OUP, 1985), cap. 5"], difficulty=True),

        topic("el", "pronouns-indefinite", "Indefinidos y cuantificadores", "B2", """
- **κάποιος** (alguien, algún), **κανείς / κανένας** (nadie, ningún; en preguntas y condicionales, «alguno»): *Ήρθε κανείς;* (¿ha venido alguien?), *Δεν ήρθε κανείς.*
- **τίποτα** (nada; en preguntas, «algo»): *Θέλεις τίποτα;*
- **κάτι** (algo), **κάθε** (cada, invariable), **καθένας** (cada uno), **όλος** (todo, con artículo: *όλη η μέρα*), **άλλος** (otro, sin indefinido: *άλλος ένας* = uno más).
- **ο ίδιος** (el mismo; él mismo): *ο ίδιος άνθρωπος* / *το είπε ο ίδιος*.
- **μόνος** (solo): *μόνος μου* (yo solo), *μόνο* (solamente).
- **ο ένας τον άλλον** (el uno al otro): recíproco.

**κανείς** con verbo negado requiere **δεν**, como en español.
""", ["Usar κάποιος / κανείς / τίποτα según la polaridad", "Usar ο ίδιος y μόνος μου"],
            [("Δεν ήρθε κάποιος.", "Δεν ήρθε κανείς.", "Con negación: κανείς."),
             ("όλος μέρα", "όλη τη μέρα", "όλος concuerda y lleva artículo."),
             ("Το έκανα μόνος.", "Το έκανα μόνος μου.", "«yo solo» = μόνος μου.")],
            [("Δεν είδα κανέναν.", "No vi a nadie."), ("Το είπε ο ίδιος ο υπουργός.", "Lo dijo el propio ministro."), ("Βοηθάμε ο ένας τον άλλον.", "Nos ayudamos el uno al otro.")],
            related=ids(L, "κάποιος", "κανείς", "τίποτα", "κάτι", "καθένας", "ίδιος", "μόνος"),
            exams=["Ellinomatheia B2"], refs=[f"{REFS_H}, cap. 3 (quantifiers)"]),

        topic("el", "verbs-prepositions", "Régimen verbal: casos y preposiciones", "B2", """
Muchos verbos griegos tienen un régimen distinto del español:

- **Acusativo directo** donde el español usa «a» o preposición: *τηλεφωνώ κάποιον* (llamar a alguien, también *σε κάποιον*), *ρωτάω κάποιον*, *βοηθάω κάποιον*.
- **Genitivo débil** del destinatario: *Του μίλησα* (le hablé), *Της έστειλα γράμμα*.
- **Dos acusativos**: *Τον ρώτησα την ώρα. Μου έμαθε ελληνικά / Με έμαθε ελληνικά* (ambas existen).
- **Preposición fija**: *εξαρτάται από* (depende de), *συμμετέχω σε* (participo en), *ασχολούμαι με* (me ocupo de), *μοιάζω σε / με* (me parezco a), *πιστεύω σε* (creo en), *ενδιαφέρομαι για* (me intereso por).
- **Verbos cultos con genitivo**: *ηγούμαι* (encabezar), *στερούμαι* (carecer de), *απολαμβάνω* (con acusativo en griego moderno).
""", ["Usar el régimen correcto de verbos frecuentes"],
            [("Ενδιαφέρομαι σε αυτό.", "Ενδιαφέρομαι γι' αυτό.", "ενδιαφέρομαι για."),
             ("Ασχολούμαι για την πολιτική.", "Ασχολούμαι με την πολιτική.", "ασχολούμαι με."),
             ("Μίλησα του.", "Του μίλησα.", "El débil va delante del verbo.")],
            [("Εξαρτάται από τον καιρό.", "Depende del tiempo."), ("Συμμετέχω σε ένα πρόγραμμα.", "Participo en un programa."), ("Μοιάζει πολύ στη μητέρα του.", "Se parece mucho a su madre.")],
            related=ids(L, "ασχολούμαι", "ενδιαφέρομαι", "συμμετέχω", "μοιάζω", "πιστεύω"),
            exams=["Ellinomatheia B2"], refs=[KLAIRIS]),

        topic("el", "nominalisation", "Nominalización: το να, το ότι, το + adjetivo", "B2", """
El artículo neutro **το** convierte en sustantivo cualquier elemento:

- **το να** + subjuntivo (el hecho de + infinitivo): *Το να μαθαίνεις γλώσσες είναι χρήσιμο.* (aprender idiomas es útil).
- **το ότι** + indicativo (el hecho de que): *Το ότι δεν ήρθε με στενοχώρησε.*
- **το** + adjetivo (lo + adjetivo): *Το σημαντικό είναι να είσαι καλά.*
- **το** + pregunta indirecta: *Το πού θα πάμε δεν έχει σημασία.*
- **τα** + adverbio o expresión: *τα πάνω κάτω* (todo patas arriba).

En la escritura formal se prefieren los **sustantivos verbales** (-ση, -μός): *η αύξηση των τιμών* en vez de *ότι αυξάνονται οι τιμές*.
""", ["Nominalizar con το να / το ότι", "Usar sustantivos verbales en registro formal"],
            [("Μαθαίνω γλώσσες είναι χρήσιμο.", "Το να μαθαίνεις γλώσσες είναι χρήσιμο.", "No hay infinitivo: το να + verbo."),
             ("Το ότι να έρθει…", "Το ότι ήρθε…", "το ότι + indicativo."),
             ("Σημαντικό είναι…", "Το σημαντικό είναι…", "«lo importante» lleva artículo.")],
            [("Το να διαβάζεις κάθε μέρα βοηθάει.", "Leer cada día ayuda."), ("Το ότι έχεις δίκιο δεν σημαίνει ότι θα σε ακούσουν.", "Que tengas razón no significa que te vayan a escuchar.")],
            related=ids(L, "σημαντικός", "αύξηση"),
            exams=["Ellinomatheia B2-C1: textos formales"], refs=[f"{REFS_H}, cap. 9"]),
    ]

    C1 = [
        topic("el", "learned-verbs", "Verbos cultos: aumento interno y formas heredadas", "C1", """
Los verbos compuestos con preposición culta (**απο-, δια-, εκ-, εν-, επι-, κατα-, παρα-, περι-, προ-, συν-, υπο-**) conservan el **aumento interno** en pasado: el aumento se coloca **entre el prefijo y la raíz** y la vocal final del prefijo cae o se transforma:

- *διαθέτω → διέθεσα, εκθέτω → εξέθεσα, παραδίδω → παρέδωσα, συλλαμβάνω → συνέλαβα, υποβάλλω → υπέβαλα, εμπνέω → ενέπνευσα, εκλέγω → εξέλεξα*.
- El aumento interno **solo** aparece cuando el acento caería sobre él; en formas largas desaparece: *παρέδωσα* pero *παραδώσαμε*. En el imperfecto se conserva a menudo en todas las personas: *περιείχε, κατείχαν*.

Otros restos cultos: aoristo pasivo en **-ην** en fórmulas (*εξελέγη*, fue elegido), **-θηκε / -χθηκε** en vez de -στηκε / -χτηκε (*αναπτύχθηκε, εκλέχτηκε / εξελέγη*), verbos en **-ω contractos cultos** (*δέον, πρόκειται*).
""", ["Formar el pasado de verbos con aumento interno", "Reconocer formas verbales cultas"],
            [("εξεθέσαμε", "εκθέσαμε", "Si el acento no cae sobre el aumento, este desaparece."),
             ("διαθέτησα", "διέθεσα", "Aoristo culto con aumento interno."),
             ("παράδωσα", "παρέδωσα", "El aumento interno lleva el acento.")],
            [("Η εταιρεία διέθεσε νέα προϊόντα.", "La empresa sacó al mercado nuevos productos."), ("Ο ζωγράφος εξέθεσε τα έργα του.", "El pintor expuso sus obras."), ("Η αστυνομία συνέλαβε τον ύποπτο.", "La policía detuvo al sospechoso.")],
            tables=["el:table:principal-parts"], related=ids(L, "διαθέτω", "εκθέτω", "παραδίδω", "υποβάλλω", "εμπνέω"),
            exams=["Ellinomatheia C1: comprensión de prensa y textos administrativos"], refs=[f"{REFS_T}, §§ 640-660", f"{REFS_H}, cap. 5 (internal augment)"], difficulty=True),

        topic("el", "learned-participles", "Participios cultos y construcciones participiales", "C1", """
En el registro escrito y formal aparecen participios heredados:

- **Activos de presente en -ων, -ουσα, -ον** (gen. -οντος): *ενδιαφέρων, μέλλων, τρέχων, παρών*. Muy frecuentes sustantivados: *οι παρόντες* (los presentes), *το μέλλον* (el futuro). Los activos de aoristo (*ο συντάξας*, el redactor) solo aparecen en fórmulas.
- **Pasivos de presente en -όμενος / -ούμενος / -ώμενος**: *ο επόμενος, ο ενδιαφερόμενος, τα δημοσιευόμενα στοιχεία, οι εμπλεκόμενοι*.
- **Pasivos de perfecto con reduplicación**: *δεδομένος, πεπεισμένος, τετριμμένος, εκπεφρασμένος*.

**Construcción absoluta**: *Δεδομένου ότι…* (dado que…), *Λαμβανομένου υπόψη…* (teniendo en cuenta), *Εξαιρουμένων των…* (exceptuando a…). Son genitivos absolutos fosilizados, propios de textos jurídicos y periodísticos.
""", ["Reconocer participios cultos", "Usar construcciones absolutas fijas"],
            [("Δεδομένο ότι…", "Δεδομένου ότι…", "Fórmula fija en genitivo."),
             ("οι ενδιαφερομένοι", "οι ενδιαφερόμενοι", "Acento en la antepenúltima: -όμενοι."),
             ("Είμαι πεπεισμένο.", "Είμαι πεπεισμένος.", "El participio concuerda con el sujeto.")],
            [("Οι ενδιαφερόμενοι μπορούν να υποβάλουν αίτηση.", "Los interesados pueden presentar una solicitud."), ("Δεδομένου ότι δεν υπάρχει χρόνος, θα αποφασίσουμε τώρα.", "Dado que no hay tiempo, decidiremos ahora."), ("Είμαι πεπεισμένος ότι έχεις δίκιο.", "Estoy convencido de que tienes razón.")],
            related=ids(L, "επόμενος", "δεδομένος", "ενδιαφέρων", "μέλλων"),
            exams=["Ellinomatheia C1: textos administrativos"], refs=[f"{REFS_T}, §§ 680-700", KLAIRIS], difficulty=True),

        topic("el", "register", "Registros: lengua popular y lengua culta", "C1", """
El griego moderno estándar (**κοινή νεοελληνική**) integra elementos de la tradición **popular (δημοτική)** y de la **culta (καθαρεύουσα)**, abolida oficialmente en 1976 pero viva en el registro formal. Un hablante C1 elige entre dobletes según el contexto:

| Coloquial | Formal |
|---|---|
| γιατί | διότι |
| σπίτι | οικία |
| νερό | ύδωρ (en compuestos: υδραυλικός) |
| ψάρι | ιχθύς (en compuestos: ιχθυοπωλείο) |
| μετά από | κατόπιν |
| από τότε | έκτοτε |

**Fórmulas fijas cultas** de uso corriente: *εν τω μεταξύ* (mientras tanto), *εν πάση περιπτώσει* (en cualquier caso), *εκ των υστέρων* (a posteriori), *κατά κύριο λόγο* (principalmente), *εν ολίγοις* (en pocas palabras), *επί τη ευκαιρία* (con ocasión de).

**Registro coloquial**: elisión (*τ' αυτί, σ' αγαπώ*), formas largas (*ήτανε, έχουνε*), diminutivos afectivos (*καφεδάκι, ψωμάκι*), partículas (*ρε, μωρέ, βρε, δα*).
""", ["Elegir registro", "Usar fórmulas cultas fijas", "Reconocer marcas de lo coloquial"],
            [("Πάω στην οικία μου. (en una conversación)", "Πάω σπίτι μου.", "οικία es formal o administrativo."),
             ("διότι (en conversación informal)", "γιατί", "διότι es formal."),
             ("ρε κύριε (a un desconocido)", "κύριε", "ρε es coloquial y puede resultar descortés.")],
            [("Εν τω μεταξύ, άρχισε να βρέχει.", "Mientras tanto, empezó a llover."), ("Εν πάση περιπτώσει, θα σε ενημερώσω.", "En cualquier caso, te informaré."), ("Θέλεις ένα καφεδάκι;", "¿Quieres un cafelito?")],
            related=ids(L, "διότι", "οικία", "έκτοτε", "καφεδάκι"),
            exams=["Ellinomatheia C1: adecuación al registro"], refs=["Mackridge, Language and National Identity in Greece, 1766-1976 (OUP, 2009)", KLAIRIS], difficulty=True),

        topic("el", "spelling-difficulties", "Ortografía avanzada: homófonos y acentuación", "C1", """
La ortografía histórica obliga a distinguir **homófonos** por la escritura:

- **ότι** (que) / **ό,τι** (lo que); **όταν** / **ό, τι**; **πως** (que) / **πώς** (cómo).
- **ή** (o) / **η** (la); **είναι / ήταν** frente a terminaciones **-ει / -ι**: *λύνει* (resuelve) / *λύνη* (no existe).
- **-ω / -ο** en verbos y sustantivos: *να γράφω* (subj.) frente a *το γράφο* (no existe); *τον βλέπω* / *το βλέπω*.
- **κλείνω** (cerrar) / **κλίνω** (inclinar, declinar); **λύρα / λίρα**; **τοίχος** (pared) / **τείχος** (muralla); **χήρα** (viuda) / **χείρα** (mano, culto).

**Acentuación**: doble acento de enclisis (*ο δάσκαλός μου*), diéresis (*καΐκι, Μαΐου*), y **no acentuación** de los monosílabos (*μου, σου, να, θα, δεν*), salvo **πού, πώς, ή**.

**La -ν final**: en el artículo y en **δεν, μην, τον, την, έναν** se mantiene ante vocal y ante oclusiva / africada (κ, π, τ, μπ, ντ, γκ, τσ, τζ, ξ, ψ).
""", ["Distinguir homófonos", "Aplicar las reglas de la -ν final", "Acentuar correctamente"],
            [("Κάνε ότι θέλεις.", "Κάνε ό,τι θέλεις.", "ό,τι = lo que."),
             ("τη πόρτα", "την πόρτα", "-ν final ante π."),
             ("Δε ξέρω.", "Δεν ξέρω.", "Ante ξ se mantiene la -ν de δεν."),
             ("ο τείχος του σπιτιού", "ο τοίχος του σπιτιού", "τοίχος = pared; τείχος = muralla.")],
            [("Πού είναι το σπίτι που αγόρασες;", "¿Dónde está la casa que compraste?"), ("Κλείσε την πόρτα.", "Cierra la puerta."), ("Το τείχος της πόλης είναι αρχαίο.", "La muralla de la ciudad es antigua.")],
            related=ids(L, "ότι", "κλείνω", "τοίχος", "τείχος"),
            exams=["Ellinomatheia C1: producción escrita"], refs=["Μπαμπινιώτης, Ορθογραφικό Λεξικό της Νέας Ελληνικής Γλώσσας", f"{REFS_T}, §§ 70-120"], difficulty=True),

        topic("el", "discourse-cohesion", "Cohesión y estructuración del discurso", "C1", """
Un texto C1 se organiza con conectores variados y precisos (ver tabla). Recursos clave:

- **Introducir y ordenar**: *καταρχάς, αρχικά, στη συνέχεια, κατόπιν, τέλος, εν κατακλείδι*.
- **Matizar**: *σε κάποιο βαθμό, κατά κάποιον τρόπο, ως έναν βαθμό, με την έννοια ότι*.
- **Dar ejemplos**: *για παράδειγμα, λόγου χάρη (λ.χ.), όπως, ειδικότερα*.
- **Resumir y concluir**: *συνοψίζοντας, συμπερασματικά, με λίγα λόγια*.
- **Referencia anafórica**: *ο τελευταίος / ο πρώτος, το εν λόγω (el mencionado), το παραπάνω, τα ανωτέρω (culto)*.

En la **expresión escrita** del examen (Ellinomatheia C1) se valora la **variedad** de conectores, la adecuación del registro y la estructura en párrafos con frase temática.
""", ["Organizar un texto argumentativo", "Usar referencias anafóricas"],
            [("Και επίσης και επιπλέον…", "Επιπλέον, …", "Evitar la acumulación de conectores."),
             ("Συμπερασματικά, στην αρχή…", "Αρχικά, … Συμπερασματικά, …", "Cada conector en su lugar del texto."),
             ("το εν λόγο", "το εν λόγω", "Fórmula culta con dativo fosilizado.")],
            [("Συνοψίζοντας, θα έλεγα ότι η πρόταση είναι ρεαλιστική.", "En resumen, diría que la propuesta es realista."), ("Το εν λόγω σχέδιο δεν εγκρίθηκε.", "El plan mencionado no se aprobó.")],
            tables=["el:table:connectors"], related=ids(L, "συνεπώς", "επιπλέον", "ωστόσο", "εντούτοις"),
            exams=["Ellinomatheia C1: producción escrita argumentativa"], refs=[KLAIRIS, CGL]),

        topic("el", "diminutives-augmentatives", "Diminutivos, aumentativos y valor afectivo", "C1", """
Los **diminutivos** son muy productivos y suavizan o expresan afecto, ironía o cortesía:

- **-άκι** (neutro, el más productivo): *σπιτάκι, καφεδάκι, λεπτάκι* (un minutito).
- **-ούλης / -ούλα / -ούλι**: *μικρούλης, γατούλα, μπαμπακούλης*.
- **-ίτσα** (fem.): *κουκλίτσα, ωρίτσα*.
- **-όπουλο** (cría o procedencia): *λυκόπουλο, ελληνόπουλο*.

**Aumentativos** (a menudo peyorativos o humorísticos): **-άρα, -αρόνα**: *φωνάρα* (vozarrón), *μυαλάρα* (cerebrito, a menudo irónico), *σπιταρόνα* (casona).

**Uso pragmático**: un camarero ofrece *ένα κρασάκι*, una tienda pide *ένα λεπτάκι*: no se refieren al tamaño, sino al tono amable.
""", ["Formar diminutivos", "Interpretar el valor afectivo"],
            [("το καφεδάκια μου", "τα καφεδάκια μου", "Los diminutivos en -άκι son neutros: plural -άκια."),
             ("η σπιτάκι", "το σπιτάκι", "-άκι es siempre neutro."),
             ("Ένα λεπτάκι = una hoja pequeña", "Ένα λεπτάκι = un minutito", "Valor pragmático de cortesía.")],
            [("Μένουμε σε ένα σπιτάκι κοντά στη θάλασσα.", "Vivimos en una casita cerca del mar."), ("Πάμε για ένα καφεδάκι;", "¿Vamos a tomar un cafecito?")],
            related=ids(L, "σπιτάκι", "καφεδάκι", "λεπτό"),
            exams=["Ellinomatheia C1: comprensión de matices"], refs=[f"{REFS_H}, cap. 11 (diminutives)"]),

        topic("el", "word-order-focus", "Orden de palabras, foco y tópico", "C1", """
El orden básico es **SVO**, pero el griego tiene un orden **muy flexible** regido por la información:

- **Tópico** (lo ya sabido) al principio, a menudo **duplicado** con un débil: *Το βιβλίο το διάβασα.* (el libro, lo he leído).
- **Foco contrastivo** delante del verbo, sin duplicación: *ΤΟ ΒΙΒΛΙΟ διάβασα, όχι το περιοδικό.*
- **VSO** es natural en narración y noticias: *Έφτασε ο πρωθυπουργός στις Βρυξέλλες.*
- El **sujeto pronominal** solo se expresa para contrastar: *Εγώ πάντως δεν πάω.*

El orden y la **entonación** sustituyen recursos que el español expresa con «es… quien», «lo que…»: *Ο Γιάννης το έσπασε* (fue Juan quien lo rompió).
""", ["Usar la duplicación de tópico", "Expresar foco por posición"],
            [("Το βιβλίο διάβασα (tema conocido, sin contraste).", "Το βιβλίο το διάβασα.", "Tópico antepuesto: se duplica con el débil."),
             ("Εγώ πάω στο σπίτι εγώ.", "Εγώ πάω στο σπίτι.", "El pronombre no se repite."),
             ("Ήταν ο Γιάννης που το έσπασε (calco).", "Ο Γιάννης το έσπασε.", "En griego basta el orden y la entonación.")],
            [("Τη Μαρία την ξέρω από παλιά.", "A María la conozco desde hace tiempo."), ("Έφτασαν χθες οι φίλοι μας.", "Llegaron ayer nuestros amigos.")],
            related=ids(L, "ξέρω", "φτάνω"),
            exams=["Ellinomatheia C1"], refs=[f"{REFS_H}, cap. 12 (word order)", "Alexiadou, Clitic doubling and topic (Lingua, 1997)"]),

        topic("el", "phrasal-idioms", "Locuciones verbales y expresiones idiomáticas", "C1", """
El griego tiene muchas **construcciones verbales fijas** con pronombre débil neutro o femenino que no se traducen literalmente:

- **τα καταφέρνω** (conseguirlo), **τα βγάζω πέρα** (arreglármelas), **τα παρατάω** (rendirme), **τα έχω χαμένα** (estar desconcertado), **τα βρίσκω με κάποιον** (llevarse bien, reconciliarse), **τα χαλάω με κάποιον** (enfadarse).
- **την παθαίνω** (salir escaldado), **την πέφτω σε κάποιον** (ligar con, regañar), **τη βγάζω** (pasarlo, apañármelas): *Πώς τη βγάζεις;*
- Con **το**: **το παίρνω απόφαση** (resignarse), **το ρίχνω στο διάβασμα** (ponerse a estudiar).

El pronombre es **invariable** y obligatorio; su posición sigue las reglas de los débiles: *Δεν τα κατάφερα. Μην τα παρατάς!*
""", ["Usar locuciones con τα / τη / το"],
            [("Δεν τις κατάφερα.", "Δεν τα κατάφερα.", "La locución usa el neutro plural τα."),
             ("Μην παρατάς τα!", "Μην τα παρατάς!", "Con μην el débil va delante."),
             ("Τα βρήκα με τον Γιάννη = encontré cosas", "Τα βρήκα με τον Γιάννη = me reconcilié con Juan", "Sentido idiomático.")],
            [("Στο τέλος τα καταφέραμε.", "Al final lo conseguimos."), ("Μην τα παρατάς τώρα!", "¡No te rindas ahora!"), ("Τα έχω χαμένα με όλα αυτά.", "Estoy desconcertado con todo esto.")],
            related=ids(L, "καταφέρνω", "παρατάω", "βρίσκω", "χαλάω"),
            exams=["Ellinomatheia C1: comprensión oral de registro coloquial"], refs=["Μπαμπινιώτης, Λεξικό της Νέας Ελληνικής Γλώσσας (4.ª ed.)"], difficulty=True),
    ]
    G = B1 + B2 + C1
    return G, T, []
