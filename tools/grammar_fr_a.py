"""Fase 4 · bloque 1: gramática francesa A1–A2."""
from gram_common import *

P = [("je", "1", "SG"), ("tu", "2", "SG"), ("il / elle", "3", "SG"), ("nous", "1", "PL"), ("vous", "2", "PL"), ("ils / elles", "3", "PL")]
GREV = "Grevisse & Goosse, Le Bon Usage (16.ª ed., 2016)"
RIEGEL = "Riegel, Pellat, Rioul, Grammaire méthodique du français (PUF, 7.ª ed.)"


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
    for lem in ("parler", "finir", "manger", "lever", "appeler", "acheter"):
        lx = find(L, lem, "verb")
        T.append(table("fr", f"prs-{lem}", f"{lem} — presente, imperfecto y futuro", lx, ["Presente", "Imperfecto", "Futuro"],
                       [(l, [["V", "IND", "PRS", p, n], ["V", "IND", "PST", "IPFV", p, n], ["V", "IND", "FUT", p, n]]) for l, p, n in P],
                       note=f"Participio pasado: {cell(lx, ['V.PTCP', 'PST'])[0]}."))
    for lem in ("être", "avoir", "aller", "faire"):
        lx = find(L, lem, "verb")
        T.append(table("fr", f"fut-{lem}", f"{lem} — futuro y condicional", lx, ["Futuro", "Condicional"],
                       [(l, [["V", "IND", "FUT", p, n], ["V", "COND", p, n]]) for l, p, n in P]))
    for lem in ("grand", "beau", "nouveau", "vieux", "blanc", "heureux"):
        lx = find(L, lem, "adj")
        T.append(table("fr", f"adj-{lem}", f"Adjetivo {lem}", lx, ["Singular", "Plural"],
                       [("Masculino", [["ADJ", "MASC", "SG"], ["ADJ", "MASC", "PL"]]), ("Femenino", [["ADJ", "FEM", "SG"], ["ADJ", "FEM", "PL"]])]))
    T.append(static_table("fr", "articles", "Artículos y contracciones",
        ["Masc. sg.", "Fem. sg.", "Ante vocal / h muda", "Plural"],
        [("Definido", "le", "la", "l'", "les"), ("Indefinido", "un", "une", "un / une", "des"), ("Partitivo", "du", "de la", "de l'", "des"),
         ("à + definido", "au", "à la", "à l'", "aux"), ("de + definido", "du", "de la", "de l'", "des")],
        note="Solo se contraen le y les: à le → au, à les → aux, de le → du, de les → des."))
    T.append(static_table("fr", "nasals", "Vocales nasales",
        ["Grafías", "Ejemplos"],
        [("[ɑ̃]", "an, am, en, em", "enfant, chambre, temps"), ("[ɔ̃]", "on, om", "bon, nom, tomber"),
         ("[ɛ̃]", "in, im, ain, ein, un, um, (i)en", "vin, pain, plein, un, bien"), ("[œ̃] (en retroceso)", "un, um", "un, parfum (hoy suele confundirse con [ɛ̃])")],
        note="No hay nasal si la n/m va seguida de vocal o se duplica: bonne [bɔn], année [ane], immense [imɑ̃s]."))
    T.append(static_table("fr", "etre-verbs", "Verbos que forman el passé composé con être",
        ["Participio", "Ejemplo"],
        [("aller / venir", "allé / venu", "Elle est allée à Paris."), ("arriver / partir", "arrivé / parti", "Ils sont partis tôt."),
         ("entrer / sortir", "entré / sorti", "Nous sommes sortis."), ("monter / descendre", "monté / descendu", "Elle est descendue."),
         ("naître / mourir", "né / mort", "Il est né en 1990."), ("rester / tomber", "resté / tombé", "Je suis tombé."),
         ("retourner / devenir / revenir", "retourné / devenu / revenu", "Elle est devenue médecin."), ("passer (por un lugar)", "passé", "Il est passé par Lyon."),
         ("Todos los pronominales", "—", "Elle s'est levée.")],
        note="monter, descendre, sortir, entrer, passer, retourner usan avoir cuando tienen complemento directo: Il a monté les valises."))
    T.append(static_table("fr", "object-pronouns", "Pronombres complemento y su orden",
        ["Orden ante el verbo"],
        [("1", "me, te, se, nous, vous"), ("2", "le, la, les"), ("3", "lui, leur"), ("4", "y"), ("5", "en")],
        note="Ejemplos: Il me le donne. Je le lui dis. Il y en a. En el imperativo afirmativo van detrás, unidos por guion, y me/te → moi/toi: Donne-le-moi."))

    G += [
        topic("fr", "pronunciation", "Pronunciación: e muda, nasales y consonantes finales", "A1", """
La ortografía francesa tiene muchas letras que **no se pronuncian**:

- **Consonantes finales** casi siempre mudas: *petit, grand, temps, trop, nous*. Se suelen pronunciar **c, r, f, l** («CaReFuL»): *sac, mer, neuf, sel* (pero no la -r de los infinitivos en -er: *parler* [paʁle]).
- La **-e final** es muda (*table, porte*) y hace sonar la consonante anterior: *petit* [pəti] / *petite* [pətit].
- Las terminaciones verbales **-es, -ent** del presente son mudas: *ils parlent* [ilpaʁl].

**La e caduca** [ə] puede caer en el habla: *samedi* [samdi], *je ne sais pas* [ʒənsepa].

**Vocales nasales** (ver tabla) y vocales sin equivalente en español: **u** [y] (*tu*), **eu** [ø]/[œ] (*deux, peur*), **ou** [u] (*tout*). **Distinguir u / ou** cambia el significado: *dessus / dessous, rue / roue*.

**Enchaînement y liaison**: las palabras se encadenan dentro del grupo rítmico. La liaison se estudia en su propio tema.
""", ["Reconocer letras mudas", "Pronunciar vocales nasales", "Distinguir [y] y [u]"],
            [("parlent [paʁlɑ̃]", "parlent [paʁl]", "La terminación -ent verbal es muda."),
             ("petit [petit]", "petit [pəti]", "La -t final es muda en masculino."),
             ("bonne [bɔ̃n]", "bonne [bɔn]", "nn ante vocal: no hay nasal."),
             ("dessus = dessous", "dessus [dəsy] ≠ dessous [dəsu]", "u [y] y ou [u] distinguen palabras.")],
            [("Ils parlent trop vite.", "Hablan demasiado rápido."), ("C'est une petite rue.", "Es una calle pequeña."), ("Mon enfant a un bon vin.", "Mi hijo tiene un buen vino.")],
            tables=["fr:table:nasals"], related=ids(L, "petit", "rue", "roue", "dessus", "dessous", "vin"),
            exams=["DELF A1: compréhension de l'oral"], refs=["Léon, Phonétisme et prononciations du français (Armand Colin)", f"{GREV}, §§ 20-40"], difficulty=True),

        topic("fr", "articles", "Artículos definidos, indefinidos y contracciones", "A1", """
El francés usa el artículo **más que el español**: casi ningún sustantivo aparece sin determinante.

- **Definido**: le, la, l', les. Se usa también para gustos y generalidades: *J'aime le café. Les enfants aiment jouer.*
- **Indefinido**: un, une, **des** (plural obligatorio: *J'ai des amis*, «tengo amigos»).
- **Partitivo** para cantidades indeterminadas de algo incontable: *du pain, de la soupe* (tema aparte).

**Elisión**: le / la → **l'** ante vocal o h muda: *l'ami, l'hôtel* (pero *le héros*, h aspirada).

**Contracción** con à y de: *au cinéma, aux États-Unis, le livre du professeur, la fin des vacances*.

Con **países**: *la France, le Portugal, les États-Unis*; con **días** para el hábito: *le lundi* (los lunes) frente a *lundi* (este lunes).
""", ["Elegir artículo", "Aplicar elisión y contracción", "Usar des en plural"],
            [("J'ai amis.", "J'ai des amis.", "El plural indefinido exige des."),
             ("à le cinéma", "au cinéma", "à + le = au."),
             ("le livre de le professeur", "le livre du professeur", "de + le = du."),
             ("J'aime café.", "J'aime le café.", "Gustos generales: artículo definido.")],
            [("Je vais au marché le samedi.", "Voy al mercado los sábados."), ("C'est la voiture des voisins.", "Es el coche de los vecinos.")],
            tables=["fr:table:articles"], related=ids(L, "le", "un", "marché", "voisin"),
            exams=["DELF A1"], refs=[f"{GREV}, §§ 581-590", f"{RIEGEL}, cap. VII"]),

        topic("fr", "gender-plural", "Género y número: sustantivos y adjetivos", "A1", """
**Femenino de los adjetivos** (y de muchos sustantivos de persona): se añade **-e**, que a menudo hace sonar la consonante final: *grand / grande, petit / petite*. Otros patrones:

- -e → invariable: *jeune, rouge*.
- -er → **-ère**: *cher / chère*; -eux → **-euse**: *heureux / heureuse*; -if → **-ive**: *sportif / sportive*.
- Duplicación: *bon / bonne, gentil / gentille, européen / européenne*.
- Irregulares: *blanc / blanche, frais / fraîche, long / longue, beau / belle, nouveau / nouvelle, vieux / vieille*.

**Plural**: se añade **-s** (mudo). -s, -x, -z no cambian (*gris, heureux*). **-al → -aux** (*national / nationaux*), **-eau → -eaux** (*beau / beaux*). Sustantivos: *journal / journaux, bateau / bateaux, œil / yeux*.

Como el plural no se oye, la marca oral está en el **determinante**: *le livre / les livres* [lə / le].
""", ["Formar el femenino de adjetivos", "Formar el plural", "Reconocer el número por el determinante"],
            [("une grand maison", "une grande maison", "Concordancia en femenino."),
             ("des journals", "des journaux", "-al → -aux."),
             ("une femme heureuxe", "une femme heureuse", "-eux → -euse."),
             ("des yeuxs", "des yeux", "œil tiene plural irregular.")],
            [("Elle est très heureuse.", "Ella es muy feliz."), ("Les journaux sont sur la table.", "Los periódicos están en la mesa.")],
            tables=["fr:table:adj-grand", "fr:table:adj-blanc", "fr:table:adj-heureux"], related=ids(L, "grand", "blanc", "heureux", "journal", "œil"),
            exams=["DELF A1"], refs=[f"{GREV}, §§ 527-545", f"{RIEGEL}, cap. XI"]),

        topic("fr", "adjective-position", "Posición del adjetivo; beau, nouveau, vieux", "A2", """
La mayoría de los adjetivos van **detrás** del sustantivo: *une voiture rouge, un livre intéressant*.

Un grupo breve y muy frecuente va **delante** (regla «BAGS»: *beauté, âge, bonté, size*): **beau, joli, jeune, vieux, nouveau, bon, mauvais, grand, petit, gros, long**, y los ordinales: *une belle maison, un petit village, le premier jour*.

**beau, nouveau, vieux** tienen una forma especial **ante vocal o h muda** en masculino singular: **bel, nouvel, vieil**: *un bel homme, un nouvel ami, un vieil hôtel*.

Algunos adjetivos **cambian de sentido** según la posición: *un grand homme* (un gran hombre) / *un homme grand* (un hombre alto); *mon ancien professeur* (mi antiguo profesor) / *un meuble ancien* (un mueble antiguo); *un pauvre homme* (desgraciado) / *un homme pauvre* (sin dinero); *ma propre voiture* / *une voiture propre* (limpia).

**des → de** ante adjetivo antepuesto en registro cuidado: *de beaux jardins*.
""", ["Colocar el adjetivo", "Usar bel, nouvel, vieil", "Distinguir los cambios de sentido"],
            [("un beau homme", "un bel homme", "beau → bel ante vocal / h muda."),
             ("une rouge voiture", "une voiture rouge", "Los colores van detrás."),
             ("un nouveau ami", "un nouvel ami", "nouveau → nouvel ante vocal."),
             ("des beaux jardins (escrito cuidado)", "de beaux jardins", "des → de ante adjetivo antepuesto.")],
            [("C'est un vieil ami.", "Es un viejo amigo."), ("Ils ont acheté une belle maison.", "Han comprado una casa bonita."), ("Victor Hugo était un grand homme.", "Victor Hugo fue un gran hombre.")],
            tables=["fr:table:adj-beau", "fr:table:adj-nouveau", "fr:table:adj-vieux"], related=ids(L, "beau", "nouveau", "vieux", "ancien", "pauvre", "propre"),
            exams=["DELF A2: describir"], refs=[f"{GREV}, §§ 330-335", f"{RIEGEL}, cap. XI § 3"], difficulty=True),

        topic("fr", "present-regular", "El presente de los verbos regulares y sus cambios ortográficos", "A1", """
**Verbos en -er** (90 % de los verbos): *je parle, tu parles, il parle, nous parlons, vous parlez, ils parlent*. Oralmente, cuatro personas suenan igual [paʁl].

**Verbos en -ir con -iss-** (finir, choisir, réussir): *je finis, nous finissons, ils finissent*.

**Cambios ortográficos** en verbos en -er:
- **-ger / -cer**: se mantiene el sonido suave ante a / o: *nous mangeons, nous commençons*.
- **e / é + consonante + er** abren la vocal en las formas con terminación muda: *je lève, j'achète, je préfère* (pero *nous levons*).
- **-eler / -eter**: duplican la consonante (*j'appelle, je jette*) salvo excepciones (*j'achète, je gèle*).
- **-yer**: y → i ante e muda: *je paie / paye, j'envoie*.
""", ["Conjugar -er e -ir", "Aplicar los cambios ortográficos"],
            [("nous mangons", "nous mangeons", "-ger mantiene la e ante o."),
             ("je leve", "je lève", "e → è ante sílaba muda."),
             ("j'appele", "j'appelle", "-eler duplica la l."),
             ("nous finons", "nous finissons", "Verbos en -ir del 2.º grupo: -iss-.")],
            [("Nous mangeons à midi.", "Comemos a mediodía."), ("Je m'appelle Pierre.", "Me llamo Pierre."), ("Ils finissent à six heures.", "Terminan a las seis.")],
            tables=[f"fr:table:prs-{w}" for w in ("parler", "finir", "manger", "lever", "appeler", "acheter")],
            related=ids(L, "parler", "finir", "manger", "lever", "appeler", "acheter"),
            exams=["DELF A1"], refs=["Bescherelle, La conjugaison pour tous (Hatier)", f"{GREV}, §§ 791-805"]),

        topic("fr", "negation", "La negación", "A1", """
La negación tiene **dos partes** que rodean el verbo conjugado: **ne … pas**. *Je ne sais pas.* Ante vocal: **n'**: *Il n'aime pas.*

Otras negaciones: **ne … plus** (ya no), **ne … jamais** (nunca), **ne … rien** (nada), **ne … personne** (nadie), **ne … que** (solo, restrictiva), **ne … ni … ni** (ni… ni).

**Posición**: en tiempos compuestos rodea el **auxiliar**: *Je n'ai pas mangé.* Pero *personne* va detrás del participio: *Je n'ai vu personne.* Con infinitivo, las dos partes van juntas delante: *Je préfère ne pas venir.*

**En el habla** el *ne* suele omitirse: *Je sais pas* [ʃɛpa]. En la escritura y en los exámenes debe mantenerse.

**si** responde afirmativamente a una pregunta negativa: *Tu ne viens pas ? — Si !*
""", ["Formar la negación", "Situar la negación en tiempos compuestos", "Usar si"],
            [("Je ne ai pas faim.", "Je n'ai pas faim.", "Elisión: n'."),
             ("Je n'ai mangé pas.", "Je n'ai pas mangé.", "pas va tras el auxiliar."),
             ("Je n'ai pas vu personne.", "Je n'ai vu personne.", "No se combinan pas y personne."),
             ("Tu ne viens pas ? — Oui !", "Tu ne viens pas ? — Si !", "Respuesta afirmativa a pregunta negativa: si.")],
            [("Je ne fume plus.", "Ya no fumo."), ("Il ne mange jamais de viande.", "Nunca come carne."), ("Je n'ai que dix euros.", "Solo tengo diez euros.")],
            related=ids(L, "ne", "pas", "plus", "jamais", "rien", "personne", "si"),
            exams=["DELF A1"], refs=[f"{GREV}, §§ 1014-1030"]),

        topic("fr", "questions", "La interrogación", "A1", """
Tres maneras de preguntar, de menos a más formal:

1. **Entonación**: *Tu viens ?* (oral).
2. **Est-ce que**: *Est-ce que tu viens ? Où est-ce que tu habites ?* (neutra).
3. **Inversión** sujeto-verbo: *Viens-tu ? Où habitez-vous ?* (escrita y formal). Con 3.ª sg. terminada en vocal se intercala **-t-**: *A-t-il faim ? Parle-t-elle français ?* Con sujeto nominal se repite el pronombre: *Marie vient-elle ?*

**Interrogativos**: qui, que / quoi, où, quand, comment, pourquoi, combien, **quel / quelle / quels / quelles** (concuerda): *Quelle heure est-il ?*

**Qu'est-ce que** (¿qué?, objeto) frente a **qu'est-ce qui** (¿qué?, sujeto): *Qu'est-ce que tu fais ? Qu'est-ce qui se passe ?*
""", ["Formular preguntas en tres registros", "Usar quel y qu'est-ce que/qui"],
            [("A il faim ?", "A-t-il faim ?", "Inversión con -t- entre vocales."),
             ("Qu'est-ce que se passe ?", "Qu'est-ce qui se passe ?", "Sujeto: qu'est-ce qui."),
             ("Quel heure est-il ?", "Quelle heure est-il ?", "quel concuerda con heure (fem.)."),
             ("Où tu habites est-ce que ?", "Où est-ce que tu habites ?", "est-ce que va tras el interrogativo.")],
            [("Comment vous appelez-vous ?", "¿Cómo se llama usted?"), ("Qu'est-ce que tu veux manger ?", "¿Qué quieres comer?"), ("Quelle heure est-il ?", "¿Qué hora es?")],
            related=ids(L, "quel", "comment", "pourquoi", "combien", "où"),
            exams=["DELF A1: pedir información"], refs=[f"{GREV}, §§ 395-400", f"{RIEGEL}, cap. XIV"]),

        topic("fr", "passe-compose", "El passé composé y la concordancia del participio", "A2", """
El **passé composé** = **avoir / être** en presente + **participio pasado**. Es el tiempo normal del pasado en la lengua hablada y en la escritura corriente (equivale al indefinido español y al pretérito perfecto).

**Con être**: los verbos de movimiento y cambio de estado de la tabla y **todos los pronominales**. El participio **concuerda con el sujeto**: *Elle est partie. Ils se sont levés.*

**Con avoir**: todos los demás. El participio **no concuerda** con el sujeto, pero sí con el **complemento directo si va delante**: *J'ai vu les filles* → *Je les ai vues. Les lettres que j'ai écrites.*

**Participios irregulares** frecuentes: *été, eu, fait, dit, pris, mis, vu, lu, bu, su, pu, voulu, dû, ouvert, écrit, venu, né, mort*.
""", ["Elegir avoir o être", "Concordar el participio"],
            [("J'ai allé à Paris.", "Je suis allé(e) à Paris.", "aller va con être."),
             ("Elle est parti.", "Elle est partie.", "Con être el participio concuerda con el sujeto."),
             ("Les photos que j'ai pris.", "Les photos que j'ai prises.", "CD antepuesto (que = les photos): concordancia."),
             ("Ils se sont lavé.", "Ils se sont lavés.", "Pronominal con CD = se: concordancia.")],
            [("Hier, je suis allé au cinéma.", "Ayer fui al cine."), ("Elle a fini son travail.", "Ella ha terminado su trabajo."), ("Nous nous sommes levés tôt.", "Nos levantamos temprano.")],
            tables=["fr:table:etre-verbs"], related=ids(L, "aller", "partir", "venir", "naître", "mourir", "tomber", "rester"),
            exams=["DELF A2: relatar experiencias"], refs=[f"{GREV}, §§ 939-958 (accord du participe)", "Bescherelle"], difficulty=True),

        topic("fr", "imparfait-vs-pc", "Imparfait frente a passé composé", "A2", """
El reparto es muy parecido al del español entre **imperfecto** e **indefinido / perfecto**:

- **Imparfait**: descripción, fondo, hábito en el pasado, acción en curso interrumpida. *Il faisait beau. Quand j'étais petit, je jouais au foot.*
- **Passé composé**: acción puntual, completa, que hace avanzar el relato. *Soudain, le téléphone a sonné.*

**Formación del imparfait**: raíz de la 1.ª pl. del presente (*nous parl-ons*) + **-ais, -ais, -ait, -ions, -iez, -aient**. Única excepción: **être** → *j'étais*.

**Diferencia con el español**: el francés **no tiene** un pasado simple oral equivalente al indefinido; el *passé simple* (*il parla*) es literario. Por eso «ayer comí» = *hier j'ai mangé*.

Expresiones útiles: **être en train de** + infinitivo (*j'étais en train de lire*) para la acción en curso; **venir de** + infinitivo para el pasado inmediato (*je viens de manger*).
""", ["Elegir imparfait o passé composé", "Formar el imparfait"],
            [("Quand j'ai été petit, je jouais au foot.", "Quand j'étais petit, je jouais au foot.", "Descripción de una etapa: imparfait."),
             ("Hier je mangeais une pizza (y la terminé).", "Hier j'ai mangé une pizza.", "Acción completa: passé composé."),
             ("nous étaions", "nous étions", "Imparfait de être: ét- + -ions.")],
            [("Je lisais quand tu as appelé.", "Estaba leyendo cuando llamaste."), ("Il faisait froid et il pleuvait.", "Hacía frío y llovía."), ("Je viens de finir.", "Acabo de terminar.")],
            tables=["fr:table:prs-parler", "fr:table:prs-finir"], related=ids(L, "être", "faire", "pleuvoir"),
            exams=["DELF A2: relatar un recuerdo"], refs=[f"{RIEGEL}, cap. X", f"{GREV}, §§ 886-890"], difficulty=True),

        topic("fr", "object-pronouns", "Pronombres complemento directo e indirecto", "A2", """
**Directos (COD)**: me, te, **le, la, les**, nous, vous. **Indirectos (COI)** con à + persona: me, te, **lui, leur**, nous, vous.

Van **delante del verbo conjugado** (o del auxiliar): *Je le vois. Je lui parle. Je l'ai vu.* Con infinitivo, delante del infinitivo: *Je vais le faire.*

**lui** sirve para masculino y femenino: *Je parle à Marie → Je lui parle.* **leur** (plural) no lleva -s: *Je leur écris.*

Cuando hay dos, el orden es fijo (ver tabla): *Il me le donne. Je le lui ai dit.*

**Atención**: verbos con régimen distinto del español: *aider quelqu'un* (directo: *je l'aide*), *téléphoner à quelqu'un* (indirecto: *je lui téléphone*), *écouter, attendre, chercher, regarder* son directos.
""", ["Sustituir complementos por pronombres", "Ordenar dos pronombres", "Usar lui / leur"],
            [("Je la parle.", "Je lui parle.", "parler à: indirecto."),
             ("Je lui aide.", "Je l'aide.", "aider es transitivo directo."),
             ("Je leurs écris.", "Je leur écris.", "leur pronombre es invariable."),
             ("Il le me donne.", "Il me le donne.", "me antes que le.")],
            [("Tu as vu Paul ? — Oui, je l'ai vu hier.", "¿Has visto a Paul? — Sí, lo vi ayer."), ("Je lui ai téléphoné ce matin.", "La llamé esta mañana."), ("Donne-le-moi !", "¡Dámelo!")],
            tables=["fr:table:object-pronouns"], related=ids(L, "aider", "téléphoner", "attendre", "écouter", "chercher"),
            exams=["DELF A2"], refs=[f"{GREV}, §§ 678-685", f"{RIEGEL}, cap. VII § 5"], difficulty=True),

        topic("fr", "y-en", "Los pronombres y y en", "A2", """
**en** sustituye a **de + complemento**:
- Cantidades y partitivos: *Tu as du pain ? — Oui, j'en ai. J'en ai trois.* La cantidad se repite al final.
- Verbos con **de**: *parler de, avoir besoin de, se souvenir de*: *J'en parle. J'en ai besoin.*
- Procedencia: *Tu viens de Paris ? — Oui, j'en viens.*

**y** sustituye a **à + cosa** y a un **lugar** (à, en, dans, chez…):
- *Tu vas à Lyon ? — Oui, j'y vais.*
- *Tu penses à ton examen ? — Oui, j'y pense.*

Con **personas** se usan pronombres tónicos o lui/leur: *Je pense à elle. Je parle de lui.*

Expresiones fijas: **il y a**, **ça y est**, **je m'en vais**, **j'en ai marre** (coloq.), **on y va**.
""", ["Sustituir con y y en", "Repetir la cantidad con en"],
            [("J'ai trois.", "J'en ai trois.", "La cantidad exige en."),
             ("Je vais là.", "J'y vais.", "Lugar ya mencionado: y."),
             ("Je pense à lui (a un examen).", "J'y pense.", "à + cosa: y."),
             ("J'en pense (a mi madre).", "Je pense à elle.", "Con personas: pronombre tónico.")],
            [("Il y a du café ? — Oui, il y en a.", "¿Hay café? — Sí, hay."), ("Tu es allé en Italie ? — Oui, j'y suis allé l'été dernier.", "¿Has ido a Italia? — Sí, fui el verano pasado.")],
            tables=["fr:table:object-pronouns"], related=ids(L, "penser", "besoin", "parler", "souvenir"),
            exams=["DELF A2-B1"], refs=[f"{GREV}, §§ 676-679"], difficulty=True),

        topic("fr", "future", "Futuro próximo y futuro simple", "A2", """
**Futur proche** = **aller** en presente + infinitivo: *Je vais partir.* Es el futuro más frecuente en la lengua hablada, para intenciones y hechos cercanos.

**Futur simple** = infinitivo + **-ai, -as, -a, -ons, -ez, -ont** (los verbos en -re pierden la -e: *prendre → je prendrai*). Se usa para previsiones, promesas y en la escritura: *Demain, il fera beau.*

**Raíces irregulares** (se comparten con el condicional): *être → ser-, avoir → aur-, aller → ir-, faire → fer-, venir → viendr-, voir → verr-, pouvoir → pourr-, vouloir → voudr-, devoir → devr-, savoir → saur-, falloir → faudr-*.

**Tras quand / lorsque / dès que** con valor futuro, el francés usa **futuro** (el español, subjuntivo): *Quand tu viendras, on ira au cinéma.* (cuando vengas)
""", ["Formar el futuro próximo y el simple", "Usar futuro tras quand"],
            [("Quand tu viens demain, on ira au cinéma.", "Quand tu viendras demain, on ira au cinéma.", "Tras quand con valor futuro: futuro."),
             ("j'aurerai", "j'aurai", "avoir: raíz aur-."),
             ("je vais aller partir", "je vais partir", "aller + infinitivo, sin repetir aller.")],
            [("Demain, il va pleuvoir.", "Mañana va a llover."), ("Je te téléphonerai quand j'arriverai.", "Te llamaré cuando llegue."), ("Nous ferons la fête samedi.", "Haremos una fiesta el sábado.")],
            tables=[f"fr:table:fut-{w}" for w in ("être", "avoir", "aller", "faire")], related=ids(L, "aller", "quand", "demain"),
            exams=["DELF A2: hablar de proyectos"], refs=["Bescherelle", f"{GREV}, § 887"], difficulty=True),

        topic("fr", "possessives-demonstratives", "Posesivos y demostrativos", "A1", """
**Posesivos**: concuerdan con **lo poseído**, no con el poseedor:

| | Masc. | Fem. | Plural |
|---|---|---|---|
| yo | mon | ma | mes |
| tú | ton | ta | tes |
| él / ella | son | sa | ses |
| nosotros | notre | notre | nos |
| vosotros / usted | votre | votre | vos |
| ellos | leur | leur | leurs |

Ante **vocal o h muda** el femenino usa **mon, ton, son**: *mon amie, son école*.

*son / sa / ses* = «su» de él o de ella indistintamente: *Pierre et sa mère, Marie et sa mère*.

**Demostrativos**: **ce** (masc.), **cet** (masc. ante vocal / h muda), **cette** (fem.), **ces** (plural): *ce livre, cet homme, cette ville, ces enfants*. Para precisar: **-ci / -là**: *ce livre-ci, cette maison-là*.
""", ["Elegir el posesivo", "Usar mon ante vocal", "Usar ce / cet / cette / ces"],
            [("ma amie", "mon amie", "Femenino ante vocal: mon."),
             ("ce homme", "cet homme", "Masculino ante h muda: cet."),
             ("Pierre et son mère", "Pierre et sa mère", "Concuerda con mère (fem.)."),
             ("leurs voiture", "leur voiture", "leur en singular.")],
            [("C'est mon école.", "Es mi escuela."), ("Cet été, nous allons en Espagne.", "Este verano vamos a España."), ("Ils aiment leurs enfants.", "Quieren a sus hijos.")],
            related=ids(L, "mon", "ce", "cet", "leur"),
            exams=["DELF A1"], refs=[f"{GREV}, §§ 615-625"]),

        topic("fr", "reflexive-verbs", "Verbos pronominales", "A2", """
Los verbos pronominales llevan un pronombre reflexivo que concuerda con el sujeto: **me, te, se, nous, vous, se**: *je me lève, tu te lèves, il se lève, nous nous levons, vous vous levez, ils se lèvent*.

Tipos: **reflexivos** (*se laver*), **recíprocos** (*ils s'aiment*), **de sentido pasivo** (*ça se vend bien*) y **esencialmente pronominales** (*se souvenir, s'en aller*).

- **Tiempos compuestos con être**: *Je me suis levé(e).*
- **Negación**: *Je ne me lève pas.*
- **Infinitivo**: el pronombre concuerda con el sujeto: *Je vais me coucher. Nous allons nous coucher.*
- **Imperativo afirmativo**: *Lève-toi ! Levez-vous !*; negativo: *Ne te lève pas !*

Diferencias con el español: *s'appeler* (llamarse), pero *rester* (quedarse) **no** es pronominal; *se promener* (pasear).
""", ["Conjugar verbos pronominales", "Usar être en tiempos compuestos", "Formar el imperativo pronominal"],
            [("Je me suis levé (dicho por una mujer).", "Je me suis levée.", "Concordancia del participio con el sujeto."),
             ("Je vais se coucher.", "Je vais me coucher.", "El pronombre concuerda con el sujeto."),
             ("Je me reste à la maison.", "Je reste à la maison.", "rester no es pronominal."),
             ("Te lève !", "Lève-toi !", "Imperativo afirmativo: verbo + toi.")],
            [("Je me lève à sept heures.", "Me levanto a las siete."), ("Elle s'est promenée dans le parc.", "Ella paseó por el parque."), ("Dépêche-toi !", "¡Date prisa!")],
            tables=["fr:table:prs-lever"], related=ids(L, "lever", "appeler", "promener", "souvenir", "dépêcher"),
            exams=["DELF A2: la rutina diaria"], refs=[f"{GREV}, §§ 778-783"]),

        topic("fr", "c-est-il-est", "C'est frente a il / elle est", "A2", """
Para presentar o describir, el francés elige entre **c'est** e **il / elle est**:

- **C'est** + determinante + sustantivo: *C'est un médecin. C'est mon frère. C'est une bonne idée.*
- **Il / elle est** + **profesión, nacionalidad o religión sin artículo**: *Il est médecin. Elle est française.*
- **Il / elle est** + adjetivo referido a una persona o cosa concreta: *Elle est gentille. Ce livre ? Il est intéressant.*
- **C'est** + adjetivo para valorar una situación o algo general (adjetivo en masculino): *Paris, c'est beau. C'est difficile de répondre.*

En plural: **ce sont / ils sont**. En la lengua hablada *c'est* + plural es frecuente: *C'est mes amis.*
""", ["Elegir c'est o il est", "Usar la profesión sin artículo"],
            [("Il est un médecin.", "Il est médecin. / C'est un médecin.", "Con artículo: c'est."),
             ("Elle est une bonne idée.", "C'est une bonne idée.", "Determinante + nombre: c'est."),
             ("La plage, elle est belle (valoración general).", "La plage, c'est beau.", "Valoración general: c'est + masculino.")],
            [("C'est mon frère. Il est professeur.", "Es mi hermano. Es profesor."), ("C'est difficile à comprendre.", "Es difícil de entender.")],
            related=ids(L, "être", "médecin", "professeur"),
            exams=["DELF A1-A2: presentar a alguien"], refs=[f"{GREV}, § 702", f"{RIEGEL}, cap. VII"], difficulty=True),

        topic("fr", "imperative", "El imperativo", "A2", """
El imperativo tiene tres personas (**tu, nous, vous**) y no lleva sujeto: *Viens ! Partons ! Écoutez !*

- Verbos en **-er** pierden la **-s** de la 2.ª sg.: *Parle ! Mange !* (salvo ante y / en: *Vas-y ! Manges-en !*).
- Irregulares: *être → sois, soyons, soyez; avoir → aie, ayons, ayez; savoir → sache; vouloir → veuillez* (fórmula de cortesía: *Veuillez patienter*).

**Pronombres**: en afirmativo van **detrás** con guion (*Regarde-moi ! Dis-le-lui !*); en negativo, delante: *Ne me regarde pas !*

Para órdenes atenuadas se usa a menudo el condicional o una pregunta: *Tu pourrais fermer la porte ?*
""", ["Formar el imperativo", "Colocar los pronombres en el imperativo"],
            [("Manges !", "Mange !", "Verbos en -er: sin -s en tu."),
             ("Me regarde !", "Regarde-moi !", "Afirmativo: pronombre detrás."),
             ("Sois pas en retard !", "Ne sois pas en retard !", "Negación completa en la escritura."),
             ("Va-y !", "Vas-y !", "La -s reaparece ante y / en.")],
            [("Ouvre la fenêtre, s'il te plaît.", "Abre la ventana, por favor."), ("Ne t'inquiète pas !", "¡No te preocupes!"), ("Soyez patients.", "Sean pacientes.")],
            related=ids(L, "être", "avoir", "savoir", "vouloir"),
            exams=["DELF A2: dar instrucciones"], refs=["Bescherelle", f"{GREV}, § 885"]),
    ]
    return G, T, []
