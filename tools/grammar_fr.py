from gram_common import *

EXTRA = ["grammar_fr_a", "grammar_fr_bc", "grammar_fr_f7"]  # módulos de la fase 4, por nivel

P = [("je", "1", "SG"), ("tu", "2", "SG"), ("il/elle", "3", "SG"), ("nous", "1", "PL"), ("vous", "2", "PL"), ("ils/elles", "3", "PL")]


def conj_table(L, lem):
    lx = find(L, lem, "verb")
    return table("fr", f"conj-{lem}", f"{lem} — tiempos simples", lx,
                 ["Presente", "Imperfecto", "Futuro", "Condicional", "Subj. presente"],
                 [(l, [["V", "IND", "PRS", p, n], ["V", "IND", "PST", "IPFV", p, n], ["V", "IND", "FUT", p, n],
                       ["V", "COND", p, n], ["V", "SBJV", "PRS", p, n]]) for l, p, n in P],
                 note=f"Passé composé: auxiliar {lx['principal_parts']['aux']} + participio {lx['principal_parts']['participe_passé']}.")


def build(L):
    T = [conj_table(L, v) for v in ("être", "avoir", "aller", "faire", "pouvoir", "vouloir", "venir", "prendre")]
    T.append(static_table("fr", "liaison", "Liaison: contextos",
        ["Ejemplos", "Pronunciación"],
        [("Obligatoria: determinante + nombre/adjetivo", "les amis, un enfant, mes enfants, deux heures", "[lez‿ami], [œ̃n‿ɑ̃fɑ̃]"),
         ("Obligatoria: pronombre + verbo (y verbo + pronombre)", "nous avons, ils ont, vont-ils, on a", "[nuz‿avɔ̃], [ilz‿ɔ̃]"),
         ("Obligatoria: adjetivo antepuesto + nombre", "un petit ami, un grand homme", "[pətit‿ami], [ɡʁɑ̃t‿ɔm]"),
         ("Obligatoria: tras preposiciones y adverbios monosílabos", "chez eux, en été, très important", "[ʃez‿ø], [tʁɛz‿ɛ̃pɔʁtɑ̃]"),
         ("Prohibida: tras «et»", "et / un", "[e œ̃], nunca *[et‿œ̃]"),
         ("Prohibida: ante h aspirada", "les / héros, en / haut", "[le eʁo]"),
         ("Prohibida: tras nombre singular", "un étudiant / anglais", "[œ̃n‿etydjɑ̃ ɑ̃ɡlɛ]"),
         ("Facultativa (registro cuidado)", "pas encore, je suis allé, des amis anglais", "[pɑz‿ɑ̃kɔʁ] o [pɑ ɑ̃kɔʁ]")],
        note="Al enlazar, -s/-x/-z suenan [z], -d suena [t], -n nasal se desnasaliza parcialmente en algunos adjetivos (bon ami [bɔn‿ami])."))
    G = [
        topic("fr", "liaison", "La liaison: obligatoria, prohibida y facultativa", "A2",
              """
La **liaison** consiste en pronunciar una consonante final normalmente muda cuando la palabra siguiente empieza por vocal o **h muda**: *les amis* [lez‿ami].

La consonante enlazada cambia a veces de sonido: **-s, -x, -z → [z]** (*deux ans* [døz‿ɑ̃]); **-d → [t]** (*grand homme* [ɡʁɑ̃t‿ɔm]); **-f → [v]** solo en *neuf ans, neuf heures*.

La regla práctica: la liaison es **obligatoria** dentro de un grupo muy cohesionado (determinante + nombre, pronombre + verbo), **prohibida** entre grupos distintos o tras *et*, y **facultativa** en los demás casos, donde enlazar suena más cuidado o formal.

**H aspirada.** No se pronuncia, pero bloquea la liaison y la elisión: *le héros, les / héros, la haine*. Hay que aprender qué palabras la tienen (los diccionarios la marcan con un asterisco o un apóstrofo: *'héros*).
""",
              ["Aplicar la liaison obligatoria", "Evitar la liaison prohibida", "Reconocer la h aspirada"],
              [("les‿héros [lez‿eʁo]", "les / héros [le eʁo]", "H aspirada: no hay liaison."),
               ("et‿un [et‿œ̃]", "et / un [e œ̃]", "Nunca se enlaza tras «et»."),
               ("les / amis [le ami]", "les‿amis [lez‿ami]", "Determinante + nombre: liaison obligatoria."),
               ("grand‿homme [ɡʁɑ̃d‿ɔm]", "grand‿homme [ɡʁɑ̃t‿ɔm]", "La -d final enlaza como [t].")],
              [("Ils ont deux enfants.", "Tienen dos hijos.")],
              tables=["fr:table:liaison"],
              exams=["DELF A2/B1: producción oral — pronunciación y prosodia", "DALF C1: fluidez y registro"],
              refs=["Léon, Phonétisme et prononciations du français", "Grevisse & Goosse, Le Bon Usage (16.ª ed.), §§ 41-43"],
              difficulty=True),
        topic("fr", "irregular-verbs", "Verbos irregulares de alta frecuencia", "A1",
              """
Los verbos más usados del francés son **irregulares** y conviene memorizarlos como bloque, porque además sirven de modelo a muchos otros:

- **être** y **avoir** — también auxiliares del *passé composé*.
- **aller** — tres raíces distintas: *v-* (je vais), *all-* (nous allons), *ir-* (j'irai).
- **faire** — *vous faites, ils font*; futuro *je ferai*.
- **pouvoir / vouloir** — alternancia vocálica *peu-/pouv-*, *veu-/voul-* (je peux, nous pouvons, ils peuvent).
- **venir** — modelo de *revenir, devenir, tenir*: *je viens, nous venons, ils viennent*; futuro *je viendrai*.
- **prendre** — modelo de *apprendre, comprendre*: *nous prenons, ils prennent*.

**Auxiliar être** para los verbos de movimiento/cambio de estado (aller, venir, partir, sortir, rester, mourir…) y todos los pronominales; el participio concuerda con el sujeto: *elle est allée*.
""",
              ["Conjugar los irregulares básicos en los tiempos simples", "Elegir el auxiliar del passé composé", "Concordar el participio con être"],
              [("vous faisez", "vous faites", "Forma irregular."),
               ("j'ai allé", "je suis allé(e)", "aller usa el auxiliar être."),
               ("ils prendent", "ils prennent", "La n se duplica en la 3.ª persona del plural."),
               ("je vais aller (por «iré», contexto formal escrito)", "j'irai", "Futuro simple irregular de aller.")],
              [("Nous sommes allés au cinéma hier.", "Ayer fuimos al cine.")],
              tables=[f"fr:table:conj-{v}" for v in ("être", "avoir", "aller", "faire", "pouvoir", "vouloir", "venir", "prendre")],
              related=[find(L, v)["id"] for v in ("être", "avoir", "aller", "faire", "pouvoir", "vouloir", "venir", "prendre")],
              exams=["DELF A1-A2: presente, passé composé y futuro de los verbos frecuentes"],
              refs=["Bescherelle, La conjugaison pour tous", "Grevisse & Goosse, Le Bon Usage, §§ 810-830"]),
        topic("fr", "partitive", "Artículos partitivos y la negación (du, de la, des → de)", "A1",
              """
El francés usa un **artículo partitivo** ante sustantivos no contables donde el español no pone artículo: *Je mange **du** pain* (como pan), *Je bois **de l'**eau*.

| Masc. | Fem. | Ante vocal | Plural |
|---|---|---|---|
| du | de la | de l' | des |

**En la negación** (y tras expresiones de cantidad) el partitivo y el indefinido se reducen a **de / d'**: *Je ne mange **pas de** viande*, *Il n'a **pas d'**argent*, *beaucoup **de** travail*. Excepción: con *être* se mantiene el artículo (*Ce n'est pas du vin*).

Para hispanohablantes es una fuente constante de errores: el español no tiene partitivo y además permite el sustantivo «desnudo».
""",
              ["Elegir du / de la / de l' / des", "Aplicar la reducción a de tras negación y cantidad"],
              [("Je mange pain.", "Je mange du pain.", "El francés exige determinante ante el nombre."),
               ("Je ne mange pas de la viande.", "Je ne mange pas de viande.", "Tras negación: de."),
               ("beaucoup des amis", "beaucoup d'amis", "Tras expresión de cantidad: de / d'."),
               ("Ce n'est pas de vin.", "Ce n'est pas du vin.", "Con être se mantiene el artículo.")],
              [("Tu veux du café ? — Non merci, je ne bois pas de café.", "¿Quieres café? — No, gracias, no tomo café.")],
              related=[find(L, w)["id"] for w in ("pain", "viande", "eau", "lait", "argent", "beaucoup")],
              exams=["DELF A1: expresar cantidades y gustos (alimentación)"],
              refs=["Grevisse & Goosse, Le Bon Usage, §§ 584-586"], difficulty=True),
    ]
    PR = [prep("fr", p, c, m, ex) for p, c, m, ex in [
        ("à", "ciudad", "en / a (ciudades)", [("J'habite à Lyon.", "Vivo en Lyon.")]),
        ("en", "país femenino o con vocal", "en / a", [("Je vais en France.", "Voy a Francia."), ("en Iran", "en Irán")]),
        ("au", "país masculino", "en / a", [("Il travaille au Portugal.", "Trabaja en Portugal.")]),
        ("aux", "país plural", "en / a", [("Ils vivent aux États-Unis.", "Viven en Estados Unidos.")]),
        ("chez", "persona", "a / en casa de; en (consulta, tienda)", [("Je vais chez le médecin.", "Voy al médico.")]),
        ("depuis", "duración / punto de origen", "desde; desde hace", [("J'apprends le français depuis un an.", "Aprendo francés desde hace un año.")]),
        ("pendant", "duración", "durante", [("J'ai dormi pendant le film.", "Dormí durante la película.")]),
        ("dans", "plazo futuro / interior", "dentro de; en", [("Le train part dans cinq minutes.", "El tren sale dentro de cinco minutos.")]),
    ]]
    for mod in EXTRA:
        g, t, pr = __import__(mod).build(L)
        G += g; T += t; PR += pr
    return G, T, PR
