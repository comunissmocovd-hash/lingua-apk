"""Fase 7: temas añadidos tras revisar la alineación con DELF/DALF (no sustituyen a ninguno de la fase 4)."""
from gram_common import *

GREV = "Grevisse & Goosse, Le Bon Usage (16.ª ed., 2016)"
RIEGEL = "Riegel, Pellat, Rioul, Grammaire méthodique du français (PUF, 7.ª ed.)"
RECT = "Conseil supérieur de la langue française, Les rectifications de l'orthographe (1990)"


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
        static_table("fr", "numbers", "Números: formación",
            ["Escritura", "Observación"],
            [("17–19", "dix-sept, dix-huit, dix-neuf", "dix + unidad"),
             ("21, 31… 61", "vingt et un, trente et un… soixante et un", "con «et» y sin guion (ortografía tradicional)"),
             ("22–29", "vingt-deux… vingt-neuf", "con guion"),
             ("70–79", "soixante-dix, soixante et onze, soixante-douze…", "60 + 10…19"),
             ("80", "quatre-vingts", "lleva -s porque no le sigue otro número"),
             ("81–89", "quatre-vingt-un, quatre-vingt-deux…", "sin «et» y sin -s"),
             ("90–99", "quatre-vingt-dix, quatre-vingt-onze…", "80 + 10…19"),
             ("100, 200, 201", "cent, deux cents, deux cent un", "cent solo lleva -s si se multiplica y no le sigue otro número"),
             ("1000, 2000", "mille, deux mille", "mille es invariable"),
             ("1 000 000", "un million, deux millions de…", "million es un sustantivo: lleva -s y «de»")],
            note="En Bélgica y Suiza se usan septante (70) y nonante (90); en parte de Suiza también huitante (80). "
                 "La reforma ortográfica de 1990 permite unir con guiones todos los elementos: vingt-et-un, deux-cents."),
        static_table("fr", "time", "La hora",
            ["Lengua corriente", "Lengua oficial (24 h)"],
            [("3:00", "Il est trois heures.", "quinze heures"), ("3:15", "trois heures et quart", "quinze heures quinze"),
             ("3:30", "trois heures et demie", "quinze heures trente"), ("3:45", "quatre heures moins le quart", "quinze heures quarante-cinq"),
             ("3:50", "quatre heures moins dix", "quinze heures cinquante"), ("12:00", "midi / minuit", "douze heures / zéro heure"),
             ("12:30", "midi et demi", "douze heures trente")],
            note="Demie concuerda con heure (femenino): trois heures et demie. Detrás de midi y minuit se escribe demi."),
        static_table("fr", "geo-prep", "Preposiciones con nombres de lugar",
            ["Estar en / ir a", "Venir de"],
            [("Ciudad", "à Paris, au Havre, au Caire", "de Paris, du Havre"),
             ("País o región femeninos", "en France, en Bretagne", "de France, de Bretagne"),
             ("País masculino que empieza por vocal", "en Iran, en Israël", "d'Iran, d'Israël"),
             ("País masculino que empieza por consonante", "au Portugal, au Japon, au Mexique", "du Portugal, du Japon"),
             ("País en plural", "aux États-Unis, aux Pays-Bas", "des États-Unis, des Pays-Bas"),
             ("Isla pequeña (sin artículo)", "à Cuba, à Malte, à Madagascar", "de Cuba, de Malte")],
            note="Casi todos los países terminados en -e son femeninos (la France, l'Espagne); excepciones: le Mexique, le Cambodge, le Mozambique, le Zimbabwe."),
        static_table("fr", "indefinis", "Indefinidos y sus negativos",
            ["Afirmativo", "Negativo"],
            [("Personas", "quelqu'un", "ne … personne / personne ne"), ("Cosas", "quelque chose", "ne … rien / rien ne"),
             ("Lugar", "quelque part", "ne … nulle part"), ("Tiempo", "toujours, quelquefois, déjà", "ne … jamais / ne … pas encore"),
             ("Cantidad", "quelques, plusieurs, certains", "ne … aucun(e) / aucun(e) ne")]),
    ]
    G = [
        topic("fr", "numbers-time", "Números, fechas y la hora", "A1", """
Los números del francés de Francia son regulares hasta 69; a partir de ahí se cuentan **por veintenas**: 70 = *soixante-dix* (60 + 10), 80 = *quatre-vingts* (4 × 20), 90 = *quatre-vingt-dix* (4 × 20 + 10). Ver la tabla.

**Pronunciación.** *Six* y *dix* se pronuncian [sis], [dis] solos, [si], [di] ante consonante (*six livres*) y [siz], [diz] ante vocal (*six ans*). *Huit* pierde la -t ante consonante (*huit jours* [ɥi ʒuʁ]). *Neuf* suena [nœv] en *neuf ans* y *neuf heures*.

**Fechas.** El día se dice con número cardinal y artículo, salvo el primero: *le **premier** mai (le 1er mai)*, pero *le **deux** mai*. Días y meses van **en minúscula**: *lundi 3 mars*. Para preguntar la fecha: *On est le combien ? — On est le 12.* Meses y años con **en**: *en mai, en 2025* (también *au mois de mai*).

**Días de la semana.** Sin artículo designan un día concreto (*Je pars lundi* = este lunes); con artículo, una costumbre (*Le lundi, je vais à la piscine* = los lunes).

**La hora** se dice con *Il est … heure(s)*; en horarios, radio o transportes se usa el sistema de 24 h (ver tabla).
""",
              ["Decir y entender números, precios y cantidades", "Dar la fecha y la hora", "Pronunciar six, dix, huit, neuf según el contexto"],
              [("quatre-vingts-deux", "quatre-vingt-deux", "quatre-vingts pierde la -s cuando le sigue otro número."),
               ("deux milles", "deux mille", "mille es invariable."),
               ("le un mai", "le premier mai", "El día 1 se dice con ordinal."),
               ("trois heures et demi", "trois heures et demie", "demie concuerda con heure."),
               ("Lundi, le 3 Mars", "lundi 3 mars", "Días y meses en minúscula; no se necesita artículo tras el día de la semana.")],
              [("Le train part à seize heures trente.", "El tren sale a las cuatro y media de la tarde."),
               ("Mon anniversaire, c'est le premier avril.", "Mi cumpleaños es el uno de abril."),
               ("Ça coûte quatre-vingt-dix euros.", "Cuesta noventa euros.")],
              tables=["fr:table:numbers", "fr:table:time"],
              related=ids(L, "heure", "minute", "jour", "mois", "année", "lundi", "premier", "midi", "minuit", "quart", "demi"),
              exams=["DELF A1: números, horas, precios", "DELF A1: compréhension de l'oral"],
              refs=[GREV, RECT]),

        topic("fr", "pronoms-toniques", "Pronombres tónicos: moi, toi, lui, elle, nous, vous, eux, elles", "A1", """
Los **pronombres tónicos** (*moi, toi, lui, elle, nous, vous, eux, elles*; y *soi* para *on, chacun, tout le monde*) se usan cuando el pronombre **no va pegado al verbo**:

- **Tras preposición**: *avec moi, chez lui, pour elles, à côté de toi*.
- **Solos o en respuestas breves**: *Qui a fini ? — Moi. — Et toi ? — Moi aussi / Moi non plus.*
- **Tras c'est / ce sont**: *C'est moi. C'est lui qui l'a dit. Ce sont eux.*
- **Para insistir** (el pronombre átono se mantiene): ***Moi**, je préfère le thé.*
- **En comparaciones**: *Il est plus grand que **moi**.*
- **Sujetos coordinados**: *Paul et moi, nous partons demain.*
- **Con -même**: *moi-même, eux-mêmes*.
- **Posesión con être à**: *Ce livre est à moi.*

Con verbos como **penser à, s'intéresser à, faire attention à**, si el complemento es una **persona** se usa *à + tónico* (*Je pense à lui*); si es una cosa, *y* (*J'y pense*).

**Moi non plus** equivale a «yo tampoco»: *Je n'aime pas ça. — Moi non plus.*
""",
              ["Usar el pronombre correcto tras preposición y c'est", "Expresar acuerdo con aussi / non plus", "Distinguir à lui de y con penser à"],
              [("avec je", "avec moi", "Tras preposición: pronombre tónico."),
               ("C'est je.", "C'est moi.", "Tras c'est: pronombre tónico."),
               ("Je n'aime pas ça. — Moi aussi.", "Je n'aime pas ça. — Moi non plus.", "En negativo se responde con non plus."),
               ("Il est plus grand que je.", "Il est plus grand que moi.", "En comparaciones: tónico."),
               ("Je lui pense.", "Je pense à lui.", "penser à + persona: à + pronombre tónico.")],
              [("Tu viens avec nous ? — Oui, j'arrive !", "¿Vienes con nosotros? — Sí, ¡ya voy!"),
               ("Moi, je ne suis pas d'accord.", "Yo no estoy de acuerdo."), ("C'est à toi, ce sac ?", "¿Es tuyo este bolso?")],
              related=ids(L, "moi", "toi", "lui", "eux", "même", "aussi"),
              exams=["DELF A1: presentarse", "DELF A2: expresar acuerdo y desacuerdo"],
              refs=[GREV, RIEGEL]),

        topic("fr", "geo-prepositions", "Preposiciones con ciudades, países y regiones", "A2", """
Donde el español usa siempre «en / a» y «de», el francés elige la preposición según el **tipo de lugar** y el **género del país** (ver tabla):

- **Ciudades**: *à* (*à Rome*); si el nombre lleva artículo, se contrae: *au Havre, au Caire*.
- **Países y regiones femeninos**: *en* (*en Espagne, en Normandie*); origen: *de* (*Je viens d'Italie*).
- **Países masculinos**: *au* (*au Canada*); origen: *du* (*du Brésil*). Si empiezan por vocal, *en / d'*: *en Iran, d'Iran*.
- **Plurales**: *aux / des* (*aux Philippines, des États-Unis*).
- **Islas**: las pequeñas sin artículo llevan *à* (*à Cuba*); las grandes o las que son regiones, *en* (*en Corse, en Sicile*).

**El género del país** se reconoce casi siempre por la terminación: en **-e** son femeninos (*la Grèce, la Russie*), los demás masculinos (*le Brésil, le Pérou*). Las excepciones más frecuentes son masculinos en -e: *le Mexique, le Cambodge, le Mozambique*.
""",
              ["Elegir à / en / au / aux", "Indicar procedencia con de / d' / du / des", "Reconocer el género de los países"],
              [("Je vais à France.", "Je vais en France.", "País femenino: en."),
               ("Il habite en Portugal.", "Il habite au Portugal.", "País masculino que empieza por consonante: au."),
               ("Elle travaille en Mexique.", "Elle travaille au Mexique.", "le Mexique es masculino pese a acabar en -e."),
               ("Je viens de le Japon.", "Je viens du Japon.", "de + le se contrae en du."),
               ("Nous allons à les États-Unis.", "Nous allons aux États-Unis.", "à + les se contrae en aux.")],
              [("Mes parents vivent au Canada, mais moi, j'habite en Belgique.", "Mis padres viven en Canadá, pero yo vivo en Bélgica."),
               ("Elle revient des Pays-Bas.", "Ella vuelve de los Países Bajos.")],
              tables=["fr:table:geo-prep"], related=ids(L, "pays", "ville", "région", "île", "France", "Espagne"),
              exams=["DELF A1-A2: presentar a alguien", "DELF A2: hablar de viajes"],
              refs=[GREV, RIEGEL], difficulty=True),

        topic("fr", "periphrases", "Perífrasis verbales: venir de, être en train de, être sur le point de", "A2", """
El francés no tiene un equivalente directo de «estar + gerundio» ni de «acabar de»; usa **perífrasis con infinitivo**:

- **Pasado reciente**: *venir de* + infinitivo = «acabar de». *Je **viens de** finir.* Solo se usa en presente y en imperfecto (*Il **venait de** partir* = acababa de irse).
- **Acción en curso**: *être en train de* + infinitivo = «estar + gerundio» cuando se quiere subrayar que la acción está ocurriendo: *Je **suis en train de** manger.* Muchas veces basta el presente: *Qu'est-ce que tu fais ? — Je mange.*
- **Futuro inminente**: *être sur le point de* + infinitivo = «estar a punto de». Para el futuro próximo general se usa *aller* + infinitivo (ver «Futuro próximo y futuro simple»).
- **Inicio, continuación y fin**: *commencer à, se mettre à* (ponerse a), *continuer à*, *arrêter de*, *finir de*.

Ojo: el gerundio francés (*en mangeant*) **no** sirve para la acción en curso; expresa simultaneidad o modo (ver «Gerundio y participio presente»).
""",
              ["Expresar el pasado reciente", "Expresar la acción en curso", "Indicar comienzo, continuación y fin de una acción"],
              [("Je suis mangeant.", "Je mange. / Je suis en train de manger.", "No existe «être + participio presente» para la acción en curso."),
               ("J'ai venu de finir.", "Je viens de finir.", "venir de solo se usa en presente o imperfecto."),
               ("Je suis à point de partir.", "Je suis sur le point de partir.", "«A punto de» = sur le point de."),
               ("J'arrête fumer.", "J'arrête de fumer.", "arrêter exige de ante infinitivo."),
               ("Il a commencé pleuvoir.", "Il a commencé à pleuvoir.", "commencer à + infinitivo.")],
              [("Le film vient de commencer.", "La película acaba de empezar."),
               ("Ne le dérange pas, il est en train de travailler.", "No lo molestes, está trabajando."),
               ("Quand je suis arrivé, elle venait de sortir.", "Cuando llegué, acababa de salir.")],
              related=ids(L, "venir", "train", "point", "commencer", "arrêter", "continuer", "finir"),
              exams=["DELF A2: contar acontecimientos recientes", "DELF A2-B1"],
              refs=[RIEGEL, GREV], difficulty=True),

        topic("fr", "indefinis", "Indefinidos: quelqu'un, personne, rien, chacun, aucun", "B1", """
**Afirmativo y negativo.** Cada indefinido tiene su contrapartida negativa, que se construye con **ne** (ver tabla): *J'ai vu quelqu'un / Je n'ai vu personne*.

**Posición en los tiempos compuestos.** *Rien* va **antes** del participio y *personne* **después**: *Je n'ai **rien** vu* / *Je n'ai vu **personne***. Lo mismo con el infinitivo: *Je ne veux rien dire / Je ne veux voir personne.*

**Como sujeto**: *Personne n'est venu. Rien ne marche.* — con *ne* pero **sin pas**.

**Con adjetivo**: *quelqu'un, quelque chose, personne, rien* + **de** + adjetivo masculino: *quelque chose **d'**intéressant, rien **de** nouveau, quelqu'un **de** sympa*.

**Chaque / chacun.** *Chaque* es determinante (*chaque jour*); *chacun / chacune* es pronombre (*chacun son tour*).

**Aucun(e)** («ningún/ninguno») se usa casi siempre en singular: *Je n'ai **aucune** idée.*

**N'importe qui / quoi / où / quand / comment** = «cualquiera, cualquier cosa, en cualquier sitio…»: *Ne dis pas n'importe quoi !*
""",
              ["Negar con personne, rien, aucun, jamais, nulle part", "Colocar rien y personne en tiempos compuestos", "Usar quelque chose de + adjetivo"],
              [("Je n'ai personne vu.", "Je n'ai vu personne.", "personne va detrás del participio."),
               ("Je n'ai vu rien.", "Je n'ai rien vu.", "rien va delante del participio."),
               ("Personne n'est pas venu.", "Personne n'est venu.", "Con personne / rien no se usa pas."),
               ("quelque chose intéressant", "quelque chose d'intéressant", "Indefinido + de + adjetivo."),
               ("Chaque a son avis.", "Chacun a son avis.", "chaque es determinante; el pronombre es chacun.")],
              [("Il n'y a personne à la maison.", "No hay nadie en casa."),
               ("Tu as entendu quelque chose ? — Non, rien.", "¿Has oído algo? — No, nada."),
               ("Je n'ai trouvé ton livre nulle part.", "No he encontrado tu libro en ninguna parte.")],
              tables=["fr:table:indefinis"], related=ids(L, "quelqu'un", "personne", "rien", "chaque", "chacun", "aucun", "plusieurs", "jamais"),
              exams=["DELF B1: transmitir información", "DELF A2-B1"],
              refs=[GREV, RIEGEL], difficulty=True),

        topic("fr", "subjonctif-passe", "El subjuntivo pasado y la anterioridad", "B2", """
**Formación**: *avoir* o *être* en subjuntivo presente + participio pasado (con las mismas reglas de auxiliar y concordancia que el *passé composé*): *que j'**aie** fini, qu'elle **soit** partie, que nous nous **soyons** levés*.

**Uso**: aparece donde el subjuntivo es obligatorio (ver «Subjuntivo o indicativo») cuando la acción subordinada es **anterior** a la principal o está terminada respecto a un momento:
- *Je suis content que tu **sois venu**.* (ya has venido)
- *Je doute qu'il **ait compris**.*
- *Bien qu'il **ait plu**, le match a eu lieu.*
- *Il faut que tu **aies fini** avant midi.* (acción terminada en un momento futuro)

Si la acción es simultánea o posterior se usa el **subjuntivo presente**: *Je suis content que tu **viennes**.*

**Après que / avant que.** La norma pide **indicativo** tras *après que* (*après qu'il **est** parti*), aunque en el uso se oye a menudo el subjuntivo; *avant que* rige subjuntivo (*avant qu'il **parte***), con *ne* expletivo opcional en registro cuidado.
""",
              ["Formar el subjuntivo pasado", "Elegir entre subjuntivo presente y pasado", "Aplicar la norma de après que / avant que"],
              [("Je suis content que tu es venu.", "Je suis content que tu sois venu.", "être content que exige subjuntivo; la acción es anterior: subjuntivo pasado."),
               ("Bien qu'il a plu…", "Bien qu'il ait plu…", "bien que + subjuntivo."),
               ("Je regrette qu'elle part hier.", "Je regrette qu'elle soit partie hier.", "regretter que + subjuntivo; hecho anterior: subjuntivo pasado."),
               ("après qu'il soit parti (registro escrito cuidado)", "après qu'il est parti", "La norma pide indicativo tras après que.")],
              [("Je ne crois pas qu'il ait reçu mon message.", "No creo que haya recibido mi mensaje."),
               ("C'est le meilleur film que j'aie jamais vu.", "Es la mejor película que he visto nunca.")],
              related=ids(L, "bien que", "avant", "après", "douter", "regretter", "content"),
              exams=["DELF B2: textos argumentativos", "DELF B2"],
              refs=[GREV, RIEGEL], difficulty=True),
    ]
    return G, T, []
