"""Fase 7: temas añadidos tras revisar la alineación con el Certificado de Griego (no sustituyen a ninguno de la fase 4)."""
from gram_common import *

REFS_H = "Holton, Mackridge, Philippaki-Warburton, Greek: A Comprehensive Grammar (2.ª ed.)"
REFS_T = "Triantafyllidis, Νεοελληνική Γραμματική (1941, reed.)"
REFS_K = "Κλαίρης, Μπαμπινιώτης, Γραμματική της Νέας Ελληνικής (Ελληνικά Γράμματα)"


def ids(L, *ws):
    out = []
    for w in ws:
        try:
            out.append(find(L, w)["id"])
        except KeyError:
            pass
    return out


def build(L):
    T = [
        static_table("el", "time", "La hora",
            ["Griego", "Español"],
            [("1:00", "Είναι μία (η ώρα).", "Es la una."), ("3:00", "Είναι τρεις.", "Son las tres."),
             ("3:15", "τρεις και τέταρτο", "las tres y cuarto"), ("3:30", "τρεισήμισι / τρεις και μισή", "las tres y media"),
             ("3:45", "τέσσερις παρά τέταρτο", "las cuatro menos cuarto"), ("3:50", "τέσσερις παρά δέκα", "las cuatro menos diez"),
             ("1:30, 2:30", "μιάμιση, δυόμισι", "la una y media, las dos y media"), ("a las 4", "στις τέσσερις", "a las cuatro")],
            note="Las horas concuerdan con ώρα (femenino): μία, τρεις, τέσσερις; no ένα, τρία, τέσσερα."),
        static_table("el", "ordinals", "Ordinales",
            ["Masculino", "Femenino", "Neutro"],
            [("1.º", "πρώτος", "πρώτη", "πρώτο"), ("2.º", "δεύτερος", "δεύτερη", "δεύτερο"), ("3.º", "τρίτος", "τρίτη", "τρίτο"),
             ("4.º", "τέταρτος", "τέταρτη", "τέταρτο"), ("5.º", "πέμπτος", "πέμπτη", "πέμπτο"), ("6.º", "έκτος", "έκτη", "έκτο"),
             ("7.º", "έβδομος", "έβδομη", "έβδομο"), ("8.º", "όγδοος", "όγδοη", "όγδοο"), ("9.º", "ένατος", "ένατη", "ένατο"),
             ("10.º", "δέκατος", "δέκατη", "δέκατο")],
            note="Se declinan como adjetivos en -ος, -η, -ο. Abreviatura: 1ος, 1η, 1ο."),
    ]
    G = [
        topic("el", "time-dates", "La hora, los días y las fechas", "A1", """
**La hora.** Se pregunta *Τι ώρα είναι;* y se responde con el número en **femenino**, porque concuerda con *ώρα*: *Είναι μία. Είναι τρεις. Είναι τέσσερις.* Para indicar a qué hora ocurre algo se usa **στις** (σε + τις): *Το μάθημα αρχίζει **στις** εννιά.* Ver la tabla para cuartos y medias; las medias se escriben en una palabra: *μιάμιση, δυόμισι, τρεισήμισι*.

**Los días.** Con artículo en acusativo indican cuándo: ***τη** Δευτέρα* (el lunes), ***το** Σάββατο*. En plural, costumbre: *τις Κυριακές* (los domingos).

**Las fechas.** El día se dice con número **cardinal** y el mes en **genitivo**: *Σήμερα είναι Τρίτη, **δύο Μαρτίου***. Para «el día X» se usa *στις*: *Γεννήθηκα **στις** δεκαπέντε Αυγούστου.* Solo el día 1 lleva **ordinal**: ***την πρώτη** Μαΐου* (η Πρωτομαγιά).

**Los años** se dicen con artículo neutro: *το 2025* (*το δύο χιλιάδες είκοσι πέντε*), *τη δεκαετία του '90*.

**Ordinales** (ver tabla): se usan para pisos, siglos, puestos: *στον τρίτο όροφο, τον εικοστό αιώνα*.
""",
              ["Preguntar y decir la hora", "Dar la fecha con el mes en genitivo", "Usar los ordinales básicos"],
              [("Είναι τρία η ώρα.", "Είναι τρεις η ώρα.", "Concuerda con ώρα (femenino)."),
               ("σε τις πέντε", "στις πέντε", "σε + τις se contrae en στις."),
               ("στις μία Μαΐου", "την πρώτη Μαΐου", "El día 1 se dice con ordinal."),
               ("δύο Μάρτιος", "δύο Μαρτίου", "El mes va en genitivo."),
               ("τρεισήμιση", "τρεισήμισι", "La terminación es -μισι.")],
              [("Τι ώρα φεύγει το τρένο; — Στις επτά και τέταρτο.", "¿A qué hora sale el tren? — A las siete y cuarto."),
               ("Τα γενέθλιά μου είναι στις είκοσι Απριλίου.", "Mi cumpleaños es el veinte de abril."),
               ("Μένω στον δεύτερο όροφο.", "Vivo en el segundo piso.")],
              tables=["el:table:time", "el:table:ordinals"],
              related=ids(L, "ώρα", "τέταρτο", "μισός", "πρώτος", "δεύτερος", "τρίτος", "Δευτέρα", "Κυριακή", "μήνας", "χρόνος"),
              exams=["Ellinomatheia A1: números, horas, precios", "Ellinomatheia A1: pedir información"],
              refs=[REFS_H, REFS_T]),

        topic("el", "genitive-uses", "Usos del genitivo", "A2", """
El genitivo griego cumple funciones que en español hacen «de», «a / le» y otras construcciones:

**Posesión y pertenencia**: el poseedor va detrás: *το σπίτι **του Νίκου**, η πόρτα **του σπιτιού***.

**Posesivos átonos** (μου, σου, του, της, μας, σας, τους): van **detrás del sustantivo** (*ο φίλος **μου***); si hay adjetivo delante, pueden ir tras el adjetivo: *ο καλός **μου** φίλος*.

**Complemento indirecto con pronombre átono**: *Μου έδωσε το βιβλίο* (me dio), *Δώσε **μου** το νερό*. Con sustantivo se usa normalmente **σε + acusativo**: *Έδωσα το βιβλίο **στη** Μαρία* = *Της έδωσα το βιβλίο*.

**Verbos como αρέσει**: el experimentador va en genitivo: ***Μου** αρέσει η μουσική* (me gusta); *Της αρέσουν τα ταξίδια*.

**Edad**: *Πόσων χρονών είσαι; — Είμαι είκοσι **χρονών*** (o *είκοσι χρόνων*).

**Expresiones temporales**: *του χρόνου* (el año que viene) y el mes en las fechas: *δύο Μαρτίου*.

**Ojo**: en las expresiones de **cantidad** el sustantivo **no** va en genitivo: *ένα ποτήρι νερό, ένα κιλό ντομάτες* (como «un vaso de agua» sin «de»).
""",
              ["Expresar posesión", "Colocar los posesivos átonos", "Usar el genitivo con αρέσει y para la edad"],
              [("ο μου φίλος", "ο φίλος μου", "El posesivo átono va detrás del sustantivo."),
               ("ένα ποτήρι του νερού", "ένα ποτήρι νερό", "Tras palabras de cantidad, el sustantivo no va en genitivo."),
               ("Εγώ αρέσει η μουσική.", "Μου αρέσει η μουσική.", "Con αρέσει, la persona va en genitivo."),
               ("Είμαι είκοσι χρόνια.", "Είμαι είκοσι χρονών.", "La edad se dice con genitivo."),
               ("Έδωσα το βιβλίο τη Μαρία.", "Έδωσα το βιβλίο στη Μαρία.", "Complemento indirecto nominal: σε + acusativo.")],
              [("Αυτό είναι το αυτοκίνητο του πατέρα μου.", "Este es el coche de mi padre."),
               ("Της αρέσει πολύ να διαβάζει.", "Le gusta mucho leer."),
               ("Του χρόνου θα πάμε στην Κρήτη.", "El año que viene iremos a Creta.")],
              related=ids(L, "αρέσω", "δίνω", "χρόνος", "ποτήρι", "νερό", "φίλος"),
              exams=["Ellinomatheia A1-A2: uso del genitivo posesivo", "Ellinomatheia A2: uso correcto del sistema de casos en sintagmas nominales"],
              refs=[REFS_H, REFS_K], difficulty=True),

        topic("el", "reflexive-reciprocal", "Reflexivo y recíproco: ο εαυτός μου, ο ένας τον άλλον, μόνος μου, ο ίδιος", "B1", """
**Voz medio-pasiva.** La mayoría de las acciones que el español expresa con «se» reflexivo se dicen en griego con la **voz medio-pasiva**: *πλένομαι* (me lavo), *ντύνομαι* (me visto), *ξυρίζομαι* (me afeito). También muchos recíprocos: *φιλιούνται* (se besan), *αγκαλιάστηκαν* (se abrazaron).

**Ο εαυτός μου** («yo mismo, a mí mismo») se usa cuando hace falta un complemento reflexivo explícito, sobre todo con verbos de percepción, sentimiento u opinión. Se declina como sustantivo masculino y lleva el posesivo de la persona: *Αγαπάει **τον εαυτό της**. Μιλάει **με τον εαυτό του**. Το έκανα για **τον εαυτό μου**.*

**Ο ένας τον άλλον** expresa reciprocidad explícita y **concuerda** en género con los referentes: *Βοηθάμε **ο ένας τον άλλον**. Οι δύο αδελφές αγαπούν **η μία την άλλη**.*

**Μόνος μου** = «yo solo, por mí mismo» (concuerda con el sujeto): *Το έφτιαξα **μόνος μου** / **μόνη μου***.

**Ο ίδιος** = «el mismo, en persona» (enfático): *Μου το είπε **ο ίδιος**.* También «el mismo» de identidad: *Έχουμε **το ίδιο** αυτοκίνητο.*
""",
              ["Elegir entre voz medio-pasiva y ο εαυτός μου", "Expresar reciprocidad con concordancia", "Usar μόνος μου y ο ίδιος"],
              [("Πλένω τον εαυτό μου κάθε πρωί.", "Πλένομαι κάθε πρωί.", "Las acciones reflexivas habituales se expresan con la voz medio-pasiva."),
               ("Οι δύο αδελφές αγαπούν ο ένας τον άλλον.", "Οι δύο αδελφές αγαπούν η μία την άλλη.", "El recíproco concuerda en género con los referentes."),
               ("Η Μαρία το έφτιαξε μόνος της.", "Η Μαρία το έφτιαξε μόνη της.", "μόνος concuerda con el sujeto."),
               ("Αγαπάει τον εαυτό του (hablando de una mujer).", "Αγαπάει τον εαυτό της.", "El posesivo concuerda con el referente; εαυτός sigue en masculino.")],
              [("Πρέπει να προσέχεις τον εαυτό σου.", "Tienes que cuidarte."),
               ("Γνωριστήκαμε πέρσι στην Αθήνα.", "Nos conocimos el año pasado en Atenas."),
               ("Ο ίδιος ο διευθυντής μάς υποδέχτηκε.", "El propio director nos recibió.")],
              related=ids(L, "εαυτός", "μόνος", "ίδιος", "άλλος", "πλένω", "ντύνω"),
              exams=["Ellinomatheia B1: uso de pronombres", "Ellinomatheia B1"],
              refs=[REFS_H, REFS_K], difficulty=True),
    ]
    return G, T, []
