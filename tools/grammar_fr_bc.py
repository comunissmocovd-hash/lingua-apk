"""Fase 4 · bloques 2-4: gramática francesa B1, B2 y C1."""
from gram_common import *
from grammar_fr_a import ids, P, GREV, RIEGEL

CECR = "France Éducation international, Référentiel DELF-DALF (descriptores B1-C1)"


def build(L):
    T, G = [], []
    for lem in ("être", "avoir", "aller", "faire", "pouvoir", "savoir", "vouloir", "venir", "prendre", "finir"):
        lx = find(L, lem, "verb")
        T.append(table("fr", f"subj-{lem}", f"{lem} — subjuntivo presente y condicional", lx, ["Subjuntivo presente", "Condicional"],
                       [(f"(que) {l}" if l != "il / elle" else "(qu') il / elle", [["V", "SBJV", "PRS", p, n], ["V", "COND", p, n]]) for l, p, n in P]))
    for lem in ("être", "avoir", "faire", "parler", "venir"):
        lx = find(L, lem, "verb")
        T.append(table("fr", f"ps-{lem}", f"{lem} — passé simple y subjuntivo imperfecto", lx, ["Passé simple", "Subj. imperfecto"],
                       [(l, [["V", "IND", "PST", "PFV", p, n], ["V", "SBJV", "PST", p, n]]) for l, p, n in P]))
    T.append(static_table("fr", "relatives", "Pronombres relativos",
        ["Función", "Ejemplo"],
        [("qui", "sujeto", "L'homme qui parle."), ("que (qu')", "complemento directo", "Le livre que je lis."),
         ("où", "lugar y tiempo", "La ville où je vis. Le jour où il est venu."), ("dont", "complemento con de", "Le film dont je parle. L'ami dont le père est médecin."),
         ("lequel, laquelle, lesquels, lesquelles", "tras preposición (cosas; también personas)", "La table sur laquelle…"),
         ("auquel / à laquelle / auxquels", "à + lequel", "Le projet auquel je pense."), ("duquel / de laquelle / desquels", "de + lequel tras locución prepositiva", "Le parc près duquel j'habite."),
         ("préposition + qui", "personas", "La personne avec qui je travaille.")],
        note="ce qui / ce que / ce dont = lo que: Ce qui m'intéresse… Ce que je veux… Ce dont j'ai besoin…"))
    T.append(static_table("fr", "hypothesis", "La hipótesis con si",
        ["Subordinada", "Principal", "Ejemplo"],
        [("Real", "si + presente", "presente / futuro / imperativo", "S'il pleut, je reste."),
         ("Potencial / irreal de presente", "si + imperfecto", "condicional presente", "Si j'avais le temps, je voyagerais."),
         ("Irreal de pasado", "si + pluscuamperfecto", "condicional pasado", "Si j'avais su, je serais venu."),
         ("Mixta", "si + pluscuamperfecto", "condicional presente", "Si j'avais étudié, je serais médecin aujourd'hui.")],
        note="Nunca futuro ni condicional tras si condicional. si + il → s'il; si + elle no se elide."))
    T.append(static_table("fr", "subj-triggers", "¿Subjuntivo o indicativo?",
        ["Modo", "Ejemplos"],
        [("Voluntad, deseo, orden", "subjuntivo", "Je veux que tu viennes. J'exige qu'il parte."),
         ("Sentimiento", "subjuntivo", "Je suis content que tu sois là."), ("Necesidad, posibilidad", "subjuntivo", "Il faut que… Il est possible que…"),
         ("Duda, negación de opinión", "subjuntivo", "Je doute que… Je ne pense pas qu'il ait raison."),
         ("Opinión afirmativa, certeza, probabilidad", "indicativo", "Je pense qu'il a raison. Il est probable qu'il viendra."),
         ("Conjunciones", "subjuntivo", "bien que, pour que, avant que, à condition que, sans que, jusqu'à ce que, à moins que"),
         ("Conjunciones", "indicativo", "parce que, puisque, pendant que, après que, alors que, depuis que")],
        note="Con el mismo sujeto se prefiere el infinitivo: Je veux partir (no «je veux que je parte»)."))
    T.append(static_table("fr", "connectors", "Conectores lógicos",
        ["Valor", "Conectores"],
        [("Causa", "parce que, puisque, comme, car, étant donné que, vu que, grâce à, à cause de, en raison de"),
         ("Consecuencia", "donc, alors, c'est pourquoi, par conséquent, si bien que, de sorte que, d'où"),
         ("Oposición / concesión", "mais, cependant, pourtant, toutefois, néanmoins, alors que, tandis que, bien que, quoique, même si, malgré"),
         ("Finalidad", "pour (que), afin de / afin que, de peur que, en vue de"),
         ("Adición", "de plus, en outre, par ailleurs, d'ailleurs, non seulement… mais aussi"),
         ("Conclusión", "en somme, bref, en définitive, pour conclure, finalement")]))
    T.append(static_table("fr", "faux-amis", "Falsos amigos francés-español",
        ["Significa", "No significa"],
        [("constipé", "estreñido", "constipado (= enrhumé)"), ("embarrassé", "incómodo, apurado", "embarazada (= enceinte)"),
         ("sauvage", "salvaje; huraño", "—"), ("la salade", "lechuga; ensalada", "—"), ("le carton", "caja de cartón", "carta"),
         ("demander", "pedir; preguntar", "demandar (= poursuivre en justice)"), ("la tasse", "taza", "tasa (= le taux)"),
         ("large", "ancho", "largo (= long)"), ("la carte", "tarjeta, mapa, carta de restaurante", "carta postal (= la lettre)"),
         ("éventuellement", "posiblemente, si acaso", "eventualmente (= de façon fortuite)"), ("la nouvelle", "noticia; relato corto", "novela (= le roman)"),
         ("rester", "quedarse", "restar (= soustraire)"), ("le bureau", "oficina; escritorio", "buró"), ("la librairie", "librería (tienda)", "biblioteca (= la bibliothèque)")]))

    B1 = [
        topic("fr", "subjonctif-present", "El subjuntivo presente: formación y usos básicos", "B1", """
**Formación**: raíz de la **3.ª plural del presente** (*ils parl-ent, ils finiss-ent, ils prenn-ent*) + **-e, -es, -e, -ions, -iez, -ent**. Las formas *nous / vous* coinciden con el imperfecto.

**Irregulares** imprescindibles (ver tablas): *être* (que je sois), *avoir* (que j'aie), *aller* (que j'aille), *faire* (que je fasse), *pouvoir* (que je puisse), *savoir* (que je sache), *vouloir* (que je veuille).

**Usos básicos**: siempre en subordinada con **que**, tras expresiones de **voluntad** (*vouloir, souhaiter, demander que*), **necesidad** (*il faut que*), **sentimiento** (*être content que, avoir peur que*) y ciertas conjunciones (*pour que, avant que, bien que*).

Diferencias con el español: **espérer que** lleva **indicativo** (*J'espère qu'il viendra*). Con **el mismo sujeto** se usa infinitivo: *Je veux partir.*
""", ["Formar el subjuntivo presente", "Usarlo tras voluntad, necesidad y sentimiento"],
            [("Il faut que tu fais attention.", "Il faut que tu fasses attention.", "il faut que + subjuntivo."),
             ("J'espère qu'il vienne.", "J'espère qu'il viendra.", "espérer que + indicativo."),
             ("Je veux que je parte.", "Je veux partir.", "Mismo sujeto: infinitivo."),
             ("que j'ai (subj.)", "que j'aie", "Subjuntivo de avoir: aie.")],
            [("Je voudrais que tu viennes avec moi.", "Me gustaría que vinieras conmigo."), ("Il faut que nous partions tôt.", "Tenemos que irnos temprano."), ("Je suis content que tu sois là.", "Me alegro de que estés aquí.")],
            tables=[f"fr:table:subj-{w}" for w in ("être", "avoir", "aller", "faire", "pouvoir", "savoir", "vouloir", "venir", "prendre", "finir")],
            related=ids(L, "falloir", "vouloir", "souhaiter", "espérer"),
            exams=["DELF B1: expresar deseo, obligación y sentimientos"], refs=[f"{GREV}, §§ 1124-1135", "Bescherelle"], difficulty=True),

        topic("fr", "conditionnel", "El condicional presente", "B1", """
**Formación**: raíz del **futuro** + terminaciones del **imperfecto**: *je parlerais, tu parlerais, il parlerait, nous parlerions, vous parleriez, ils parleraient*. Las raíces irregulares son las del futuro: *serais, aurais, irais, ferais, pourrais, voudrais, devrais, viendrais*.

**Usos**:
- **Cortesía**: *Je voudrais un café. Pourriez-vous m'aider ?*
- **Deseo**: *J'aimerais voyager.*
- **Consejo**: *Tu devrais te reposer.*
- **Hipótesis** con si + imperfecto: *Si j'avais de l'argent, j'achèterais une maison.*
- **Información no confirmada** (prensa): *Le président serait malade.* (estaría enfermo, según fuentes).
- **Futuro en el pasado**: *Il a dit qu'il viendrait.*

Atención a la pronunciación: *je parlerai* [e] (futuro) / *je parlerais* [ɛ] (condicional); muchos hablantes ya no lo distinguen.
""", ["Formar el condicional", "Usarlo para cortesía, consejo e hipótesis"],
            [("Si j'aurais le temps…", "Si j'avais le temps…", "Tras si: imperfecto, no condicional."),
             ("Je voulais un café (pidiendo en un bar).", "Je voudrais un café.", "Cortesía: condicional."),
             ("Il a dit qu'il viendra.", "Il a dit qu'il viendrait.", "Futuro en el pasado: condicional.")],
            [("Pourriez-vous répéter, s'il vous plaît ?", "¿Podría repetir, por favor?"), ("Tu devrais dormir plus.", "Deberías dormir más."), ("À ta place, je partirais.", "En tu lugar, me iría.")],
            tables=["fr:table:subj-être", "fr:table:subj-avoir", "fr:table:subj-pouvoir", "fr:table:subj-vouloir"],
            related=ids(L, "vouloir", "pouvoir", "devoir", "aimer"),
            exams=["DELF B1: pedir, aconsejar, hacer hipótesis"], refs=[f"{GREV}, §§ 889-890", f"{RIEGEL}, cap. X"], difficulty=True),

        topic("fr", "relatives", "Pronombres relativos simples: qui, que, où, dont", "B1", """
- **qui**: sujeto (personas y cosas): *Le train qui part à midi.*
- **que**: complemento directo: *Le livre que tu m'as prêté.* (y concordancia del participio: *les lettres que j'ai écrites*).
- **où**: lugar y **tiempo**: *la maison où je suis né; le jour où je t'ai rencontré* (el español usa «en que / cuando»).
- **dont**: sustituye a **de + complemento**: con verbos (*parler de → le film dont je parle*), adjetivos (*fier de → le travail dont je suis fier*), sustantivos (*le père de l'ami → l'ami dont le père…*).

Con **ce** = «lo que»: *ce qui* (sujeto), *ce que* (objeto), *ce dont* (de lo que): *Ce dont j'ai besoin, c'est de dormir.*
""", ["Elegir qui, que, où o dont", "Usar ce qui / ce que / ce dont"],
            [("Le film que je parle.", "Le film dont je parle.", "parler de → dont."),
             ("Le jour que je suis arrivé.", "Le jour où je suis arrivé.", "Tiempo: où."),
             ("C'est ce que m'intéresse.", "C'est ce qui m'intéresse.", "Sujeto: ce qui."),
             ("L'homme qui je connais.", "L'homme que je connais.", "Complemento directo: que.")],
            [("C'est le livre dont tout le monde parle.", "Es el libro del que todo el mundo habla."), ("La ville où j'habite est petite.", "La ciudad en la que vivo es pequeña."), ("Dis-moi ce que tu veux.", "Dime lo que quieres.")],
            tables=["fr:table:relatives"], related=ids(L, "dont", "qui", "que", "où"),
            exams=["DELF B1"], refs=[f"{GREV}, §§ 717-730", f"{RIEGEL}, cap. XVI"], difficulty=True),

        topic("fr", "plus-que-parfait", "Pluscuamperfecto y anterioridad en el relato", "B1", """
**Plus-que-parfait** = auxiliar en **imperfecto** + participio: *j'avais mangé, elle était partie*. Expresa una acción **anterior** a otra pasada: *Quand je suis arrivé, le film avait déjà commencé.*

Usos:
- Anterioridad en el relato.
- Estilo indirecto en pasado: *Il m'a dit qu'il avait fini.*
- Hipótesis irreal de pasado: *Si j'avais su…*
- Reproche o lamento: *Si seulement tu m'avais écouté !*

Las mismas reglas de **avoir / être** y de **concordancia** del passé composé valen aquí.

**Expresiones de anterioridad**: *déjà, auparavant, la veille* (la víspera), *l'année précédente, plus tôt*.
""", ["Formar el plus-que-parfait", "Expresar anterioridad en un relato"],
            [("Quand je suis arrivé, le film a déjà commencé.", "Quand je suis arrivé, le film avait déjà commencé.", "Acción anterior a otra pasada: plus-que-parfait."),
             ("Elle avait parti.", "Elle était partie.", "partir va con être."),
             ("Il m'a dit qu'il a fini (estilo indirecto en pasado).", "Il m'a dit qu'il avait fini.", "Concordancia de tiempos.")],
            [("Il avait déjà mangé quand je l'ai appelé.", "Ya había comido cuando lo llamé."), ("Si seulement tu m'avais écouté !", "¡Si me hubieras hecho caso!")],
            related=ids(L, "déjà", "veille"), exams=["DELF B1: relatar"], refs=[f"{GREV}, § 893", "Bescherelle"]),

        topic("fr", "indirect-speech", "Estilo indirecto y concordancia de tiempos", "B1", """
Al transmitir palabras ajenas cambian **personas, tiempos y referencias**:

- **Verbo introductor en presente**: sin cambio de tiempos: *Il dit qu'il est fatigué.*
- **Verbo introductor en pasado**: presente → **imperfecto**; passé composé → **plus-que-parfait**; futuro → **condicional**; futuro anterior → condicional pasado. *Il a dit : « Je viendrai. » → Il a dit qu'il viendrait.*
- **Preguntas**: *si* para las totales (*Il demande si tu viens*); *ce qui / ce que* para «qué»: *Il demande ce que tu fais*; los demás interrogativos se mantienen (*où, quand, pourquoi*). **Sin inversión ni est-ce que**.
- **Órdenes**: *de* + infinitivo: *Il m'a dit de partir.*
- **Referencias temporales**: *aujourd'hui → ce jour-là, demain → le lendemain, hier → la veille, ici → là*.
""", ["Transformar estilo directo en indirecto", "Aplicar la concordancia de tiempos"],
            [("Il m'a demandé qu'est-ce que je faisais.", "Il m'a demandé ce que je faisais.", "Interrogativa indirecta: ce que, sin est-ce que."),
             ("Il a dit qu'il viendra demain.", "Il a dit qu'il viendrait le lendemain.", "Futuro → condicional; demain → le lendemain."),
             ("Il m'a dit que je parte.", "Il m'a dit de partir.", "Orden indirecta: de + infinitivo.")],
            [("Elle m'a demandé si j'étais libre.", "Me preguntó si estaba libre."), ("Il nous a dit de ne pas l'attendre.", "Nos dijo que no lo esperáramos.")],
            related=ids(L, "demander", "dire", "lendemain", "veille"),
            exams=["DELF B1-B2: transmitir información"], refs=[f"{GREV}, §§ 418-422", f"{RIEGEL}, cap. XXIII"], difficulty=True),

        topic("fr", "comparison", "Comparativo y superlativo", "B1", """
- **Adjetivos y adverbios**: *plus / moins / aussi* + adjetivo + *que*: *Il est plus grand que moi.*
- **Sustantivos**: *plus de / moins de / autant de* + sustantivo + *que*: *J'ai autant de travail que toi.*
- **Verbos**: verbo + *plus / moins / autant* (*que*): *Il travaille plus que moi.*

**Irregulares**: *bon → meilleur* (adjetivo) / *bien → mieux* (adverbio); *mauvais → pire* o *plus mauvais*; *mal → pis* (raro; se dice *plus mal*); *petit → moindre* (abstracto: *le moindre problème*).

**Superlativo**: *le / la / les plus* + adjetivo (+ *de*): *la plus belle ville du monde*. Si el adjetivo va detrás del sustantivo, se repite el artículo: *le film le plus intéressant*.

**meilleur / mieux** es una dificultad clásica: *C'est meilleur* (sabe mejor) / *C'est mieux* (está mejor, es preferible).
""", ["Comparar adjetivos, sustantivos y verbos", "Distinguir meilleur y mieux"],
            [("plus bon", "meilleur", "bon tiene comparativo irregular."),
             ("Il parle meilleur que moi.", "Il parle mieux que moi.", "Con verbo: mieux (adverbio)."),
             ("le film plus intéressant", "le film le plus intéressant", "Superlativo pospuesto: se repite el artículo."),
             ("autant que travail", "autant de travail", "Con sustantivo: autant de.")],
            [("Ce gâteau est meilleur que l'autre.", "Este pastel está más rico que el otro."), ("C'est la plus belle ville du monde.", "Es la ciudad más bonita del mundo."), ("Il vaut mieux attendre.", "Más vale esperar.")],
            related=ids(L, "meilleur", "mieux", "pire", "moindre"),
            exams=["DELF B1"], refs=[f"{GREV}, §§ 990-995"], difficulty=True),

        topic("fr", "gerondif-participe", "Gerundio y participio presente", "B1", """
**Participio presente**: raíz de *nous* del presente + **-ant**: *parlant, finissant, prenant*. Irregulares: *étant, ayant, sachant*. Es **invariable** y propio de la escritura: *Les étudiants ayant réussi l'examen…*

**Gerundio** = **en** + participio presente: *en parlant*. Su sujeto es el de la oración principal. Expresa:
- **Simultaneidad**: *Il chante en se douchant.*
- **Modo o medio**: *Il est entré en courant. On apprend en pratiquant.*
- **Condición**: *En partant maintenant, tu arriveras à l'heure.*
- **Oposición** con *tout en*: *Tout en étant riche, il vit simplement.*

**Adjetivo verbal**: concuerda y a veces cambia de ortografía: *fatigant* (adj.) / *fatiguant* (participio); *convaincant / convainquant; différent / différant; négligent / négligeant*.
""", ["Formar participio presente y gerundio", "Distinguir el adjetivo verbal"],
            [("Il est entré courant.", "Il est entré en courant.", "Gerundio: en + -ant."),
             ("En sortant du métro, la pluie a commencé.", "Quand je suis sorti du métro, la pluie a commencé.", "Gerundio: mismo sujeto."),
             ("un travail fatiguant", "un travail fatigant", "Adjetivo verbal: fatigant.")],
            [("J'écoute la radio en cuisinant.", "Escucho la radio mientras cocino."), ("C'est en forgeant qu'on devient forgeron.", "La práctica hace al maestro."), ("Tout en travaillant beaucoup, il trouve du temps pour sa famille.", "Aunque trabaja mucho, encuentra tiempo para su familia.")],
            related=ids(L, "fatigant", "convaincant", "différent"),
            exams=["DELF B1-B2"], refs=[f"{GREV}, §§ 920-930"], difficulty=True),

        topic("fr", "passive", "La voz pasiva", "B1", """
**Pasiva** = **être** conjugado + **participio** concordado con el sujeto: *La maison a été construite en 1900. Les résultats seront publiés demain.*

El **agente** va con **par** (acción) o **de** (estado, sentimiento, descripción): *Il a été arrêté par la police. Il est aimé de tous. La ville est entourée de murs.*

Alternativas frecuentes a la pasiva:
- **on** + activa: *On a construit la maison en 1900.* (la más usual en el habla).
- **Pronominal pasiva**: *Ce livre se vend bien. Le vin blanc se boit frais.*
- **se faire + infinitivo**: *Il s'est fait voler son portefeuille.* (le robaron la cartera).

Solo los verbos con **complemento directo** admiten pasiva: no se dice *«il a été obéi»* salvo excepciones arcaicas.
""", ["Formar la pasiva y su agente", "Usar on, la pasiva pronominal y se faire"],
            [("La maison a été construit.", "La maison a été construite.", "El participio concuerda con el sujeto."),
             ("Il est aimé par tous (registro cuidado).", "Il est aimé de tous.", "Verbos de sentimiento: de."),
             ("Il a été volé son portefeuille.", "Il s'est fait voler son portefeuille.", "Para la víctima: se faire + infinitivo.")],
            [("Le musée a été fondé en 1793.", "El museo fue fundado en 1793."), ("On parle français au Québec.", "En Quebec se habla francés."), ("Ce plat se mange chaud.", "Este plato se come caliente.")],
            related=ids(L, "construire", "fonder", "voler"),
            exams=["DELF B1-B2: textos informativos"], refs=[f"{GREV}, §§ 772-777", f"{RIEGEL}, cap. XII"]),

        topic("fr", "adverbs-ment", "Adverbios en -ment y su posición", "B1", """
**Formación**: femenino del adjetivo + **-ment**: *lent → lentement, heureux → heureusement*.
- Adjetivo terminado en **vocal**: masculino + -ment: *vrai → vraiment, poli → poliment*.
- **-ant / -ent** → **-amment / -emment** (ambos [amɑ̃]): *constant → constamment, évident → évidemment*.
- Irregulares: *gentil → gentiment, bref → brièvement*, y con **-ément**: *précis → précisément, énorme → énormément, profond → profondément*.

**Posición**: tras el verbo conjugado (*Il parle lentement*); en tiempos compuestos, los adverbios cortos y frecuentes van **entre auxiliar y participio** (*Il a bien mangé, j'ai déjà fini, tu as beaucoup travaillé*), los largos en -ment suelen ir al final.
""", ["Formar adverbios en -ment", "Colocarlos en tiempos compuestos"],
            [("évidentement", "évidemment", "-ent → -emment."),
             ("J'ai mangé bien.", "J'ai bien mangé.", "Adverbio corto entre auxiliar y participio."),
             ("gentillement", "gentiment", "Forma irregular.")],
            [("Parlez plus lentement, s'il vous plaît.", "Hable más despacio, por favor."), ("Évidemment, il a oublié.", "Evidentemente, se le ha olvidado."), ("J'ai déjà fini.", "Ya he terminado.")],
            related=ids(L, "évidemment", "lentement", "vraiment", "précisément"),
            exams=["DELF B1"], refs=[f"{GREV}, §§ 960-968"]),

        topic("fr", "time-prepositions", "Expresar el tiempo: depuis, il y a, pendant, en, dans", "B1", """
- **il y a** + duración = **hace** (punto en el pasado): *Je suis arrivé il y a deux ans.*
- **depuis** = **desde / desde hace** (acción que continúa) + **presente**: *J'habite ici depuis deux ans.* (= *Ça fait deux ans que j'habite ici*).
- **pendant** = **durante** (duración cerrada): *J'ai dormi pendant deux heures.*
- **pour** = duración **prevista**: *Je pars pour une semaine.*
- **en** = tiempo **empleado** en hacer algo: *J'ai fini en une heure.* También meses, años, estaciones: *en mai, en 2020, en hiver* (pero *au printemps*).
- **dans** = **dentro de** (futuro): *Je reviens dans dix minutes.*

Error típico: usar *depuis* con passé composé para una acción terminada.
""", ["Elegir la preposición temporal adecuada"],
            [("J'habite ici il y a deux ans.", "J'habite ici depuis deux ans.", "Acción que continúa: depuis + presente."),
             ("Je reviens en dix minutes (= dentro de).", "Je reviens dans dix minutes.", "«dentro de» = dans."),
             ("en printemps", "au printemps", "Excepción: au printemps.")],
            [("Je l'ai vu il y a trois jours.", "Lo vi hace tres días."), ("Il travaille ici depuis 2019.", "Trabaja aquí desde 2019."), ("J'ai lu ce livre en deux jours.", "Me leí este libro en dos días.")],
            related=ids(L, "depuis", "pendant", "dans"), exams=["DELF A2-B1"], refs=[f"{GREV}, § 1040"], difficulty=True),
    ]

    B2 = [
        topic("fr", "subj-vs-ind", "Subjuntivo o indicativo: opinión, duda y conjunciones", "B2", """
El reparto modal depende del **significado** del verbo o la conjunción (ver tabla):

- **Opinión afirmativa** (*penser, croire, trouver, être sûr*) → **indicativo**: *Je crois qu'il a raison.*
- **Opinión negada o interrogada por inversión** → **subjuntivo** (preferente): *Je ne crois pas qu'il ait raison. Crois-tu qu'il vienne ?*
- **Probabilidad** (*il est probable que*) → indicativo; **posibilidad** (*il est possible que*) → subjuntivo.
- **Conjunciones con subjuntivo**: *bien que, quoique, pour que, afin que, avant que, sans que, à condition que, à moins que, jusqu'à ce que, de peur que*.
- **Conjunciones con indicativo**: *parce que, puisque, pendant que, alors que, après que* (¡indicativo en la norma!, aunque el subjuntivo se extiende), *depuis que, dès que*.

**Subjuntivo en relativas**: tras superlativo o búsqueda de algo hipotético: *C'est le meilleur film que j'aie vu. Je cherche quelqu'un qui sache parler russe.*
""", ["Elegir modo tras verbos de opinión", "Elegir modo tras conjunciones"],
            [("Je pense qu'il soit malade.", "Je pense qu'il est malade.", "Opinión afirmativa: indicativo."),
             ("Bien qu'il est fatigué…", "Bien qu'il soit fatigué…", "bien que + subjuntivo."),
             ("Après qu'il soit parti (norma académica)", "Après qu'il est parti", "La norma exige indicativo tras après que."),
             ("Il est probable qu'il vienne.", "Il est probable qu'il viendra.", "Probabilidad: indicativo.")],
            [("Je ne pense pas que ce soit une bonne idée.", "No creo que sea buena idea."), ("Je t'explique pour que tu comprennes.", "Te lo explico para que lo entiendas."), ("C'est le meilleur livre que j'aie lu.", "Es el mejor libro que he leído.")],
            tables=["fr:table:subj-triggers"], related=ids(L, "penser", "croire", "douter", "bien que"),
            exams=["DELF B2: argumentar y matizar"], refs=[f"{GREV}, §§ 1123-1137", f"{RIEGEL}, cap. X § 2"], difficulty=True),

        topic("fr", "hypothesis", "Hipótesis y condicional pasado", "B2", """
**Condicional pasado** = auxiliar en condicional + participio: *j'aurais fait, elle serait venue*. Expresa lo que habría ocurrido, el reproche y la información no confirmada en pasado: *Tu aurais dû me prévenir. L'accident aurait fait trois victimes.*

**Sistema hipotético con si** (ver tabla): nunca **futuro ni condicional** tras *si* condicional. Las combinaciones mixtas son posibles: *Si tu avais pris ce train, tu serais déjà là.*

**Otras formas de expresar condición**:
- **au cas où** + **condicional**: *Au cas où il pleuvrait, prends un parapluie.*
- **à condition que / pourvu que / à moins que** + subjuntivo.
- **à condition de / à moins de** + infinitivo (mismo sujeto).
- **avec / sans** + sustantivo: *Sans ton aide, j'aurais échoué.*
- **même si** + indicativo (concesiva-condicional): *Même s'il pleut, on sortira.*
""", ["Formar el condicional pasado", "Construir hipótesis con si y alternativas"],
            [("Si j'aurais su…", "Si j'avais su…", "Tras si: pluscuamperfecto."),
             ("Au cas où il pleut…", "Au cas où il pleuvrait…", "au cas où + condicional."),
             ("Tu aurais du me le dire.", "Tu aurais dû me le dire.", "Participio de devoir: dû (con acento).")],
            [("Si j'avais su, je ne serais pas venu.", "Si lo hubiera sabido, no habría venido."), ("Sans toi, je n'aurais jamais réussi.", "Sin ti, nunca lo habría conseguido."), ("J'aurais aimé te voir.", "Me habría gustado verte.")],
            tables=["fr:table:hypothesis"], related=ids(L, "si", "cas", "condition"),
            exams=["DELF B2: hipótesis y reproches"], refs=[f"{GREV}, §§ 1157-1160", "Bescherelle"], difficulty=True),

        topic("fr", "relatives-composes", "Relativos compuestos: lequel, auquel, duquel", "B2", """
Tras **preposición**, el francés usa **lequel** (concordado: *lequel, laquelle, lesquels, lesquelles*) para cosas, y **qui** o *lequel* para personas:

- *La raison pour laquelle je suis venu.* (la razón por la que vine)
- *Le stylo avec lequel j'écris.*
- *La personne avec qui (avec laquelle) je travaille.*

**Contracciones** con **à** y **de**: *auquel, à laquelle, auxquels, auxquelles; duquel, de laquelle, desquels, desquelles*.
- *Le projet auquel je pense.* (penser à)
- *Le parc près duquel j'habite.* (près de: locución prepositiva → duquel, **no dont**)

**dont / duquel**: *dont* para **de** simple (*le livre dont je parle*); *duquel* tras locuciones prepositivas con *de* (*au milieu duquel, à côté duquel, près duquel*).

**quoi** tras preposición con antecedente neutro: *C'est ce à quoi je pense. Il n'a pas de quoi vivre.*
""", ["Usar lequel tras preposición", "Contraer con à y de", "Distinguir dont y duquel"],
            [("Le projet à lequel je pense.", "Le projet auquel je pense.", "à + lequel = auquel."),
             ("Le parc près dont j'habite.", "Le parc près duquel j'habite.", "Tras locución prepositiva: duquel."),
             ("La raison pour que je suis venu.", "La raison pour laquelle je suis venu.", "Tras preposición: lequel."),
             ("C'est ce à que je pense.", "C'est ce à quoi je pense.", "Neutro tras preposición: quoi.")],
            [("Voici l'entreprise pour laquelle je travaille.", "Esta es la empresa para la que trabajo."), ("Les questions auxquelles il a répondu étaient difficiles.", "Las preguntas a las que respondió eran difíciles.")],
            tables=["fr:table:relatives"], related=ids(L, "lequel", "auquel", "duquel", "quoi"),
            exams=["DELF B2: textos complejos"], refs=[f"{GREV}, §§ 723-728"], difficulty=True),

        topic("fr", "mise-en-relief", "Puesta de relieve y dislocación", "B2", """
El francés, de orden poco flexible, destaca elementos con **estructuras específicas**:

- **C'est … qui** (sujeto) / **C'est … que** (otros): *C'est Marie qui a gagné. C'est demain que je pars. C'est à toi que je parle.*
- **Ce qui / ce que … c'est**: *Ce qui m'énerve, c'est son retard. Ce que je veux, c'est partir.*
- **Dislocación** (muy frecuente en el habla): el elemento se adelanta o retrasa y se retoma con un pronombre: *Mon frère, il habite à Lyon. Le café, je l'adore. J'y vais souvent, à Paris.*
- **Voici / voilà ce que…**, **il y a … qui**: *Il y a quelqu'un qui t'attend.*

Concordancia: tras **c'est moi qui**, el verbo concuerda con el pronombre: *C'est moi qui ai raison. C'est nous qui sommes venus.*
""", ["Destacar con c'est … qui/que", "Usar la dislocación oral", "Concordar tras c'est moi qui"],
            [("C'est moi qui a raison.", "C'est moi qui ai raison.", "El verbo concuerda con moi (1.ª sg.)."),
             ("C'est demain où je pars.", "C'est demain que je pars.", "Complemento destacado: que."),
             ("Ce que m'énerve, c'est…", "Ce qui m'énerve, c'est…", "Sujeto: ce qui.")],
            [("C'est toi qui l'as dit !", "¡Lo has dicho tú!"), ("Le chocolat, je l'adore.", "El chocolate, me encanta."), ("Ce que j'aime, c'est voyager.", "Lo que me gusta es viajar.")],
            related=ids(L, "ce"), exams=["DELF B2: oral"], refs=[f"{RIEGEL}, cap. XXIII (emphase)", f"{GREV}, §§ 452-455"], difficulty=True),

        topic("fr", "futur-anterieur", "Futuro anterior y expresión de la anterioridad en el futuro", "B2", """
**Futuro anterior** = auxiliar en futuro + participio: *j'aurai fini, elle sera partie*.

Usos:
- **Acción futura anterior a otra futura**: *Quand tu auras fini, tu m'appelleras.* (cuando hayas terminado). El español usa subjuntivo; el francés, futuro anterior.
- **Plazo**: *J'aurai terminé avant ce soir.*
- **Suposición sobre el pasado**: *Il aura oublié.* (se le habrá olvidado).
- **Balance**: *Il aura tout essayé.* (lo habrá intentado todo, en una vida).

**Conjunciones**: *quand, lorsque, dès que, aussitôt que, après que, une fois que* + futuro anterior cuando la acción es anterior: *Dès que j'aurai reçu ta lettre, je te répondrai.*
""", ["Formar el futuro anterior", "Usarlo tras quand / dès que"],
            [("Quand tu as fini, appelle-moi (futuro).", "Quand tu auras fini, appelle-moi.", "Anterior a otra acción futura: futuro anterior."),
             ("Il oubliera, sans doute. (suposición sobre algo ya ocurrido)", "Il aura oublié.", "Suposición sobre el pasado: futuro anterior."),
             ("Dès que je recevrai ta lettre, je répondrai (anterioridad).", "Dès que j'aurai reçu ta lettre, je répondrai.", "Anterioridad en el futuro.")],
            [("Je t'appellerai dès que je serai arrivé.", "Te llamaré en cuanto haya llegado."), ("Il n'est pas là ? Il aura raté son train.", "¿No está? Habrá perdido el tren.")],
            related=ids(L, "dès", "lorsque"), exams=["DELF B2"], refs=[f"{GREV}, § 888", "Bescherelle"], difficulty=True),

        topic("fr", "connecteurs", "Conectores lógicos y argumentación", "B2", """
El DELF B2 evalúa la **cohesión** del texto argumentativo. Aspectos clave (ver tabla):

- **Causa**: *comme* va **al principio** (*Comme il pleuvait, nous sommes restés*); *car* (escrito) va en medio y no empieza frase; *puisque* presenta una causa conocida; *grâce à* (positiva) / *à cause de* (negativa) + sustantivo.
- **Consecuencia**: *donc* (tras el verbo en tiempos compuestos: *Il a donc décidé*), *par conséquent*, *si bien que* + indicativo, *de sorte que* (+ indic. consecuencia / + subj. finalidad).
- **Oposición**: *alors que, tandis que* (contraste) + indicativo; *pourtant, cependant, toutefois, néanmoins* (concesión) entre oraciones.
- **Concesión**: *bien que, quoique* + subjuntivo; *même si* + indicativo; *malgré* + sustantivo; *avoir beau* + infinitivo (C1).

Evitar **malgré que** en registro cuidado (se prefiere *bien que*).
""", ["Elegir conectores según la relación lógica", "Respetar su construcción"],
            [("Car il pleuvait, nous sommes restés.", "Comme il pleuvait, nous sommes restés.", "Causa al inicio: comme."),
             ("Malgré qu'il soit malade…", "Bien qu'il soit malade…", "En registro cuidado: bien que."),
             ("Même s'il pleuve…", "Même s'il pleut…", "même si + indicativo.")],
            [("Il est riche ; pourtant, il vit simplement.", "Es rico; sin embargo, vive con sencillez."), ("Comme il était tard, nous sommes partis.", "Como era tarde, nos fuimos."), ("Grâce à ton aide, j'ai réussi.", "Gracias a tu ayuda, lo conseguí.")],
            tables=["fr:table:connectors"], related=ids(L, "pourtant", "cependant", "néanmoins", "car", "grâce"),
            exams=["DELF B2: producción escrita argumentativa"], refs=[f"{RIEGEL}, cap. XVIII", CECR]),

        topic("fr", "accord-participe-avance", "Concordancia del participio: casos difíciles", "B2", """
Además de las reglas básicas (être → sujeto; avoir → CD antepuesto):

- **Verbos pronominales**: concuerdan con el **CD si va delante**. *Elle s'est lavée* (se = CD) / *Elle s'est lavé les mains* (CD = les mains, detrás) / *Les mains qu'elle s'est lavées*. Si **se** es **indirecto**, no hay concordancia: *Ils se sont parlé, ils se sont téléphoné, elles se sont souri.*
- **Pronominales esenciales** concuerdan con el sujeto: *Elles se sont souvenues, ils se sont enfuis.*
- **en** antepuesto: no hay concordancia: *Des pommes, j'en ai mangé.*
- **fait + infinitivo**: invariable: *Elle s'est fait couper les cheveux.* *La maison qu'il a fait construire.*
- **laissé + infinitivo**: invariable según la reforma de 1990 (aceptado): *Elle s'est laissé convaincre.*
- **Participios de verbos impersonales** invariables: *les chaleurs qu'il a fait*.
""", ["Concordar participios de verbos pronominales", "Aplicar las excepciones de en, faire y laisser"],
            [("Ils se sont parlés.", "Ils se sont parlé.", "parler à: se es indirecto, sin concordancia."),
             ("Elle s'est lavée les mains.", "Elle s'est lavé les mains.", "El CD (les mains) va detrás."),
             ("La maison qu'il a faite construire.", "La maison qu'il a fait construire.", "fait + infinitivo es invariable."),
             ("Des pommes, j'en ai mangées.", "Des pommes, j'en ai mangé.", "Con en, no hay concordancia.")],
            [("Elle s'est souvenue de tout.", "Ella se acordó de todo."), ("Ils se sont téléphoné hier.", "Se llamaron ayer."), ("Elle s'est fait couper les cheveux.", "Se cortó el pelo (en la peluquería).")],
            tables=["fr:table:etre-verbs"], related=ids(L, "laver", "parler", "souvenir", "faire"),
            exams=["DELF B2-DALF C1: corrección escrita"], refs=[f"{GREV}, §§ 950-958", "Rectifications de l'orthographe (Journal officiel, 1990)"], difficulty=True),

        topic("fr", "nominalisation", "Nominalización", "B2", """
La escritura formal francesa prefiere **sustantivos** a oraciones verbales:

- *Le gouvernement a décidé de réformer les retraites* → *la décision du gouvernement de réformer les retraites / la réforme des retraites*.
- *Les prix ont augmenté* → *l'augmentation des prix*.

**Sufijos frecuentes**: **-tion / -sion** (*réaliser → réalisation*), **-ment** (*développer → développement*), **-age** (*nettoyer → nettoyage*), **-ure** (*fermer → fermeture*), **-ance / -ence** (*résister → résistance*), **-ité** (*facile → facilité*), **-esse** (*tendre → tendresse*), **-eur** (*pâle → pâleur*). Y **sufijo cero** (*voler → le vol, choisir → le choix*).

Uso: titulares de prensa (*Hausse du chômage en mars*), resúmenes, informes, síntesis de documentos (DALF).
""", ["Transformar oraciones en grupos nominales", "Conocer los sufijos nominales"],
            [("la augmentation des prix", "l'augmentation des prix", "Elisión ante vocal."),
             ("le choisissement", "le choix", "choisir → choix (sufijo cero)."),
             ("la fermation", "la fermeture", "fermer → fermeture.")],
            [("La fermeture de l'usine a provoqué des manifestations.", "El cierre de la fábrica provocó manifestaciones."), ("Hausse des prix de l'énergie.", "Subida de los precios de la energía.")],
            related=ids(L, "augmentation", "fermeture", "développement", "choix"),
            exams=["DALF C1: síntesis de documentos"], refs=[f"{RIEGEL}, cap. XX (morphologie lexicale)"]),

        topic("fr", "pronoms-demonstratifs", "Pronombres demostrativos y posesivos", "B2", """
**Demostrativos**: **celui, celle, ceux, celles**, nunca solos:
- + **-ci / -là**: *Je préfère celui-ci.*
- + **de**: *la voiture de Paul et celle de Marie*.
- + **relativo**: *Ceux qui veulent partir peuvent partir. Celle dont je t'ai parlé.*
Neutros: **ceci, cela, ça**: *Cela m'étonne.* (*ça* en el habla).

**Posesivos**: **le mien, la mienne, les miens, les miennes; le tien…; le sien…; le nôtre, la nôtre, les nôtres; le vôtre…; le leur, la leur, les leurs**. Se contraen con à y de: *Je pense au mien. Il parle des siens.* *nôtre / vôtre* pronombres llevan **circunflejo** (frente al determinante *notre / votre*).
""", ["Usar celui de / celui qui", "Usar los pronombres posesivos"],
            [("Celui est très beau.", "Celui-ci est très beau.", "celui exige -ci/-là, de o relativo."),
             ("C'est la notre.", "C'est la nôtre.", "Pronombre: nôtre con circunflejo."),
             ("Je pense à le mien.", "Je pense au mien.", "à + le = au.")],
            [("Ta voiture est plus rapide que la mienne.", "Tu coche es más rápido que el mío."), ("Ceux qui le souhaitent peuvent rester.", "Quienes lo deseen pueden quedarse.")],
            related=ids(L, "celui", "mien", "cela"), exams=["DELF B2"], refs=[f"{GREV}, §§ 671-700"]),
    ]

    C1 = [
        topic("fr", "passe-simple", "Passé simple y subjuntivo imperfecto (comprensión)", "C1", """
El **passé simple** es el tiempo del **relato escrito** (novela, historia, biografía); no se usa en el habla. Un C1 debe **reconocerlo sin dudar** y poder usarlo en un relato literario.

**Formación**: tres tipos de terminaciones:
- **-ai**: verbos en -er: *je parlai, il parla, ils parlèrent*.
- **-is**: casi todos en -ir y -re: *il finit, il prit, il fit, il dit*.
- **-us**: *il fut, il eut, il put, il voulut, il sut, il lut*.
- **-ins**: *venir, tenir*: *il vint, ils vinrent*.

La 3.ª persona (sg. y pl.) es la más frecuente.

El **subjuntivo imperfecto** (*qu'il fût, qu'il eût, qu'il parlât*) aparece en la literatura clásica por concordancia de tiempos; hoy se sustituye por el subjuntivo presente. *Il fallait qu'il partît* (literario) = *Il fallait qu'il parte* (estándar).
""", ["Reconocer el passé simple", "Reconocer el subjuntivo imperfecto"],
            [("il venit", "il vint", "venir: passé simple en -in-."),
             ("ils parlirent", "ils parlèrent", "Verbos en -er: -èrent."),
             ("Hier, je fus au cinéma (oral).", "Hier, je suis allé au cinéma.", "En el habla se usa el passé composé.")],
            [("Il ouvrit la porte et sortit sans un mot.", "Abrió la puerta y salió sin decir palabra."), ("Ce fut une journée inoubliable.", "Fue un día inolvidable.")],
            tables=[f"fr:table:ps-{w}" for w in ("être", "avoir", "faire", "parler", "venir")],
            related=ids(L, "être", "avoir", "faire", "venir"),
            exams=["DALF C1: comprensión de textos literarios"], refs=[f"{GREV}, §§ 857-870", "Bescherelle"], difficulty=True),

        topic("fr", "registres", "Registros: familiar, corriente y cuidado", "C1", """
Un hablante C1 adapta **léxico, sintaxis y pronunciación** al contexto:

| Familiar | Corriente | Cuidado |
|---|---|---|
| T'as vu ? | Tu as vu ? | As-tu vu ? |
| J'sais pas. | Je ne sais pas. | Je l'ignore. |
| On y va ? | Nous y allons ? | Allons-y. |
| un mec, une nana | un homme, une femme | un individu, une dame |
| bosser, bouffer | travailler, manger | œuvrer, se restaurer |
| C'est super. | C'est très bien. | C'est remarquable. |

Rasgos del **familiar**: caída de *ne*, *on* por *nous*, *ça* por *cela*, dislocación, elisiones (*t'as*), **verlan** (*meuf, relou, chelou*) y abreviaciones (*le resto, la fac, l'appart*).

Rasgos del **cuidado**: inversión, *nous*, subjuntivo imperfecto en literatura, *ne* explétivo, léxico abstracto.

En los exámenes (DALF) el registro debe ser **coherente** a lo largo del texto.
""", ["Identificar el registro", "Mantener un registro coherente"],
            [("J'sais pas (en una carta formal).", "Je ne sais pas.", "En lo escrito se mantiene ne."),
             ("On est allés (en un informe formal).", "Nous sommes allés.", "Registro formal: nous."),
             ("C'est super (en una disertación).", "C'est remarquable.", "Léxico adecuado al registro.")],
            [("Je l'ignore, monsieur.", "Lo desconozco, señor."), ("On se voit demain ?", "¿Nos vemos mañana?")],
            related=ids(L, "mec", "bosser", "bouffer", "boulot"),
            exams=["DALF C1: adecuación sociolingüística"], refs=["Gadet, La variation sociale en français (Ophrys, 2007)", CECR], difficulty=True),

        topic("fr", "ne-expletif", "El ne explétivo y la negación avanzada", "C1", """
El **ne explétivo** es un *ne* **sin valor negativo** que aparece en registro cuidado tras:
- **craindre, avoir peur, de peur que, de crainte que**: *Je crains qu'il ne soit trop tard.* (temo que sea demasiado tarde)
- **avant que, à moins que**: *Partons avant qu'il ne pleuve.*
- **comparativos de desigualdad**: *Il est plus intelligent qu'on ne le croit.*
- **empêcher, éviter que**: *Évitez qu'il ne sorte.*

Es **facultativo** y no debe confundirse con la negación (*qu'il ne soit pas*).

**Negaciones avanzadas**:
- **ne … guère** (apenas), **ne … point** (literario), **ne … nullement** (en absoluto), **ne … aucunement**.
- **ne** solo (sin *pas*) con *cesser, oser, pouvoir, savoir* en registro cuidado: *Je ne saurais vous dire. Il n'ose répondre.*
- **sans** + negativos sin *ne*: *sans rien dire, sans voir personne*.
""", ["Reconocer el ne explétivo", "Usar negaciones de registro cuidado"],
            [("Je crains qu'il ne soit pas trop tard (= temo que sea tarde).", "Je crains qu'il ne soit trop tard.", "El ne explétivo no lleva pas."),
             ("Il est parti sans ne rien dire.", "Il est parti sans rien dire.", "Tras sans no se usa ne."),
             ("Je ne saurais pas vous dire (cuidado).", "Je ne saurais vous dire.", "Con savoir en condicional, ne solo.")],
            [("Partons avant qu'il ne fasse nuit.", "Vámonos antes de que se haga de noche."), ("Il n'y a guère de monde.", "Apenas hay gente."), ("C'est plus difficile qu'on ne le pense.", "Es más difícil de lo que se piensa.")],
            related=ids(L, "craindre", "guère", "oser"), exams=["DALF C1"], refs=[f"{GREV}, §§ 1023-1025"], difficulty=True),

        topic("fr", "concession-avancee", "Concesión avanzada: avoir beau, quoique, si … que, quel que", "C1", """
Estructuras concesivas propias del C1:

- **avoir beau** + infinitivo: *J'ai beau lui expliquer, il ne comprend pas.* (por más que se lo explico…)
- **si / aussi / quelque** + adjetivo + **que** + subjuntivo: *Si intelligent qu'il soit, il a échoué.*
- **quel que** + **être** en subjuntivo (concuerda con el sujeto): *Quelles que soient tes raisons…* (sean cuales sean).
- **quoi que** (lo que sea que) / **quoique** (aunque): *Quoi que tu dises, je pars. Quoiqu'il soit tard, je reste.*
- **où que, qui que**: *Où que tu ailles…*
- **pour autant**: *Il est riche ; il n'est pas heureux pour autant.*
- **toujours est-il que** (el caso es que), **n'empêche que** (aun así).
""", ["Usar avoir beau", "Distinguir quoique y quoi que", "Concordar quel que"],
            [("Quelque soient tes raisons…", "Quelles que soient tes raisons…", "quel que concuerda con raisons."),
             ("Quoique tu dises, je pars.", "Quoi que tu dises, je pars.", "«lo que sea que» = quoi que."),
             ("J'ai beau d'essayer.", "J'ai beau essayer.", "avoir beau + infinitivo sin de.")],
            [("J'ai beau chercher, je ne trouve pas mes clés.", "Por más que busco, no encuentro mis llaves."), ("Quelles que soient les difficultés, nous continuerons.", "Sean cuales sean las dificultades, seguiremos.")],
            related=ids(L, "beau", "quoique"), exams=["DALF C1: argumentación matizada"], refs=[f"{GREV}, §§ 1145-1155"], difficulty=True),

        topic("fr", "inversion", "Inversión del sujeto", "C1", """
Además de en la interrogación, el sujeto se **invierte** en el francés cuidado:

- **Tras ciertos adverbios** al principio de frase: *peut-être, sans doute, aussi* (= por eso), *ainsi, à peine, du moins, encore*: *Peut-être viendra-t-il. Aussi a-t-il décidé de partir. À peine était-il arrivé qu'il repartit.* (Inversión compleja con pronombre retomado si el sujeto es un nombre: *Sans doute Marie a-t-elle raison*.)
- **Incisos de discurso**: *« Viens ! », dit-il. « Je ne sais pas », répondit Marie.*
- **Relativas y comparativas** (estilística): *la maison où habitait mon grand-père; comme le dit le proverbe*.
- **Subjuntivo de deseo**: *Puisse-t-il réussir ! Vive la France !*

*Peut-être que* + orden normal es la alternativa corriente: *Peut-être qu'il viendra.*
""", ["Invertir tras adverbios", "Usar la inversión en incisos"],
            [("Peut-être il viendra.", "Peut-être viendra-t-il. / Peut-être qu'il viendra.", "Tras peut-être inicial: inversión o que."),
             ("« Viens ! », il dit.", "« Viens ! », dit-il.", "Inciso: inversión."),
             ("Aussi il a décidé de partir (= por eso).", "Aussi a-t-il décidé de partir.", "aussi consecutivo exige inversión.")],
            [("Sans doute a-t-il oublié.", "Seguramente se le ha olvidado."), ("« Je reviens », dit-elle en souriant.", "«Vuelvo», dijo ella sonriendo.")],
            related=ids(L, "peut-être", "aussi", "ainsi"), exams=["DALF C1: lectura de textos literarios y ensayísticos"], refs=[f"{GREV}, §§ 386-394"]),

        topic("fr", "accords-difficiles", "Concordancias difíciles: tout, même, demi, couleurs", "C1", """
- **tout**: adjetivo (*tout le monde, toute la journée*), pronombre (*tous* [tus]), adverbio = «totalmente», **invariable** salvo ante adjetivo femenino que empieza por consonante o h aspirada: *Ils sont tout contents. Elles sont tout émues. Elles sont toutes contentes* (= totalmente contentas).
- **même**: adjetivo concordado (*les mêmes livres, eux-mêmes*) / adverbio invariable = «incluso» (*Même les enfants ont compris*).
- **demi**: invariable delante con guion (*une demi-heure*), concuerda en género detrás (*deux heures et demie*).
- **Colores**: concuerdan si son adjetivos simples (*des robes vertes*); **invariables** si son sustantivos usados como color (*des chaussures marron, orange*) o compuestos (*des yeux bleu clair*). Excepciones: *rose, mauve, pourpre* concuerdan.
- **nu**: invariable delante (*nu-pieds*), concuerda detrás (*pieds nus*).
- **Números**: *vingt* y *cent* toman -s cuando son multiplicados y no seguidos de otro número (*quatre-vingts, deux cents* / *deux cent un*); *mille* invariable.
""", ["Concordar tout, même y demi", "Concordar adjetivos de color y numerales"],
            [("des chaussures marrons", "des chaussures marron", "Color tomado de un sustantivo: invariable."),
             ("une demie-heure", "une demi-heure", "demi delante: invariable."),
             ("deux cent euros", "deux cents euros", "cent multiplicado y final: -s."),
             ("Elles sont tout contentes (= totalmente).", "Elles sont toutes contentes.", "tout varía ante femenino con consonante.")],
            [("Il est rentré à minuit et demie.", "Volvió a las doce y media."), ("Même les experts se sont trompés.", "Incluso los expertos se equivocaron."), ("Elle a les yeux bleu clair.", "Tiene los ojos azul claro.")],
            related=ids(L, "tout", "même", "demi", "marron"),
            exams=["DALF C1: corrección ortográfica"], refs=[f"{GREV}, §§ 555-570, 640-660", "Rectifications de l'orthographe (1990)"], difficulty=True),

        topic("fr", "faux-amis", "Falsos amigos y calcos del español", "C1", """
La proximidad entre español y francés crea **falsos amigos** y **calcos** que persisten hasta niveles altos (ver tabla).

**Calcos sintácticos frecuentes**:
- Acción en curso: *Je suis en train de lire* (no *«je suis lisant»*).
- *Ça me plaît* (me gusta, algo concreto) / *J'aime* (gustos generales).
- *manquer à*: lo que falta es el sujeto y quien lo echa de menos, el complemento: *Tu me manques* = te echo de menos; *Il me manque un euro* = me falta un euro.
- *Assister à* = asistir (presenciar) / *aider* = ayudar a alguien.
- *Prendre une décision*, pero *faire attention, faire un effort, faire une promenade*.
- *Je me suis rendu compte* (me di cuenta), no *«je me suis donné compte»*.
- **Preposiciones**: *penser à* (pensar en), *rêver de* (soñar con), *dépendre de*, *se marier avec*, *tomber amoureux de* (enamorarse de).
""", ["Evitar falsos amigos frecuentes", "Evitar calcos sintácticos del español"],
            [("Je suis constipé (= resfriado).", "Je suis enrhumé.", "constipé = estreñido."),
             ("Elle est embarrassée (= embarazada).", "Elle est enceinte.", "embarrassé = incómodo."),
             ("Je pense en toi.", "Je pense à toi.", "penser à."),
             ("Tu manques à moi (calco).", "Tu me manques.", "manquer: lo que falta es el sujeto.")],
            [("Tu me manques beaucoup.", "Te echo mucho de menos."), ("Je me suis rendu compte de mon erreur.", "Me di cuenta de mi error."), ("Il est tombé amoureux d'elle.", "Se enamoró de ella.")],
            tables=["fr:table:faux-amis"], related=ids(L, "constipé", "embarrassé", "manquer", "enrhumé", "enceinte"),
            exams=["DELF B2-DALF C1: precisión léxica"], refs=["Kœssler & Derocquigny, Les faux amis (1928)", "Thomas, Dictionnaire des difficultés de la langue française (Larousse)"], difficulty=True),

        topic("fr", "infinitif-syntaxe", "Sintaxis del infinitivo y causativas", "C1", """
- **faire + infinitivo** (causativa): *Je fais réparer ma voiture.* El complemento del infinitivo pasa a ser CD y el agente, indirecto con **à / par**: *Je lui fais lire le texte. Je fais lire le texte à / par Marie.* Pronombres ante *faire*: *Je la fais réparer.*
- **laisser + infinitivo**: *Laisse-moi parler. Je les laisse partir.*
- **se faire / se laisser + infinitivo** (pasiva causativa): *Il s'est fait renvoyer. Elle s'est laissé convaincre.*
- **Infinitivo pasado**: *après avoir mangé, après être parti* (mismo sujeto): *Après avoir fini, il est sorti.*
- **Preposición ante infinitivo**: según el verbo: *commencer à, essayer de, décider de, réussir à, hésiter à, cesser de, s'habituer à*; sin preposición tras verbos de movimiento y percepción: *Je vais chercher du pain. Je l'entends chanter.*
""", ["Usar causativas con faire y laisser", "Usar el infinitivo pasado", "Elegir la preposición ante infinitivo"],
            [("Je fais réparer elle.", "Je la fais réparer.", "El pronombre va delante de faire."),
             ("Après manger, il est sorti.", "Après avoir mangé, il est sorti.", "Tras après: infinitivo pasado."),
             ("J'ai décidé à partir.", "J'ai décidé de partir.", "décider de."),
             ("J'ai réussi de finir.", "J'ai réussi à finir.", "réussir à.")],
            [("Je me suis fait couper les cheveux.", "Me he cortado el pelo (en la peluquería)."), ("Après avoir lu le livre, j'ai vu le film.", "Después de leer el libro, vi la película."), ("Laisse-moi réfléchir.", "Déjame pensar.")],
            related=ids(L, "faire", "laisser", "réussir", "décider", "essayer"),
            exams=["DALF C1"], refs=[f"{GREV}, §§ 902-918", f"{RIEGEL}, cap. XII"], difficulty=True),
    ]
    G = B1 + B2 + C1
    return G, T, []
