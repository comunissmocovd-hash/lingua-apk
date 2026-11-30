"""Fase 4 · bloque 1: gramática rusa A1–A2.
Los ejemplos se escriben sin acentos: finalize.py los acentúa con el índice validado y avisa de las ambigüedades."""
from gram_common import *

C = ["Singular", "Plural"]
CASES = [("Nominativo", "NOM"), ("Genitivo", "GEN"), ("Dativo", "DAT"), ("Acusativo", "ACC"), ("Instrumental", "INS"), ("Preposicional", "ESS")]
NROWS = [(l, [["N", t, "SG"], ["N", t, "PL"]]) for l, t in CASES]
P = [("я", "1", "SG"), ("ты", "2", "SG"), ("он / она́", "3", "SG"), ("мы", "1", "PL"), ("вы", "2", "PL"), ("они́", "3", "PL")]
WADE = "Wade, A Comprehensive Russian Grammar (3.ª ed., 2011)"
RG80 = "Шведова (ред.), Русская грамматика (АН СССР, 1980)"


def ids(L, *ws):
    out = []
    for w in ws:
        try:
            out.append(find(L, w)["id"])
        except KeyError:
            pass
    return out


def acc(L, w):
    return find(L, w)["lemma_accented"]


def build(L):
    T, G = [], []
    for lem in ("книга", "стол", "окно", "музей", "здание", "тетрадь", "словарь", "студент"):
        lx = find(L, lem, "noun")
        T.append(table("ru", f"decl-{lem}", f"Declinación de {lx['lemma_accented']}", lx, C, NROWS))
    for lem in ("новый", "хороший", "большой", "мой", "свой", "этот"):
        lx = find(L, lem)
        T.append(table("ru", f"adj-{lem}", f"{lx['lemma_accented']} — declinación", lx, ["Masc.", "Fem.", "Neutro", "Plural"],
                       [(cl, [["ADJ", c, "MASC", "SG"], ["ADJ", c, "FEM", "SG"], ["ADJ", c, "NEUT", "SG"], ["ADJ", c, "PL"]]) for cl, c in CASES]))
    for lem in ("читать", "говорить", "писать", "жить", "мочь", "хотеть", "идти", "ходить", "ехать", "ездить"):
        lx = find(L, lem, "verb")
        T.append(table("ru", f"conj-{lem}", f"{lx['lemma_accented']} — presente, pasado e imperativo", lx, ["Forma"],
                       [(l, [["V", "PRS", p, n]]) for l, p, n in P] +
                       [("pasado m.", [["V", "PST", "MASC", "SG"]]), ("pasado f.", [["V", "PST", "FEM", "SG"]]),
                        ("pasado n.", [["V", "PST", "NEUT", "SG"]]), ("pasado pl.", [["V", "PST", "PL"]]),
                        ("imperativo", [["V", "IMP", "2", "SG"]]), ("imperativo (vos.)", [["V", "IMP", "2", "PL"]])]))
    T.append(static_table("ru", "spelling-rules", "Reglas ortográficas tras г, к, х, ж, ш, щ, ч, ц",
        ["Se escribe", "En lugar de", "Ejemplos"],
        [("г, к, х, ж, ш, щ, ч", "и", "ы", "кни́ги, ноги́, карандаши́"),
         ("ж, ш, щ, ч, ц", "а, у", "я, ю", "слы́шат, лежа́т, хочу́"),
         ("ж, ш, щ, ч, ц (átona)", "е", "о", "хоро́шего, с му́жем, о́тцем (pero: большо́го, с отцо́м)")],
        note="Son reglas puramente gráficas heredadas: la pronunciación de ж, ш, ц es siempre dura."))
    T.append(static_table("ru", "pronouns", "Pronombres personales",
        ["Nom.", "Gen./Ac.", "Dat.", "Instr.", "Prep."],
        [("1.ª sg.", "я", "меня́", "мне", "мной", "обо мне"), ("2.ª sg.", "ты", "тебя́", "тебе́", "тобо́й", "о тебе́"),
         ("3.ª sg. m./n.", "он / оно́", "его́", "ему́", "им", "о нём"), ("3.ª sg. f.", "она́", "её", "ей", "ей (е́ю)", "о ней"),
         ("1.ª pl.", "мы", "нас", "нам", "на́ми", "о нас"), ("2.ª pl.", "вы", "вас", "вам", "ва́ми", "о вас"),
         ("3.ª pl.", "они́", "их", "им", "и́ми", "о них")],
        note="Tras preposición, los pronombres de 3.ª persona añaden н-: у него́, к ней, с ни́ми. Excepción: los posesivos его́, её, их nunca la llevan."))
    T.append(static_table("ru", "numerals-nouns", "Número + sustantivo",
        ["Caso del sustantivo", "Ejemplos"],
        [("1, 21, 31…", "nominativo singular", "оди́н год, два́дцать оди́н рубль"),
         ("2, 3, 4 (22, 23, 24…)", "genitivo singular", "два го́да, три рубля́, четы́ре часа́"),
         ("5–20, 25–30…; ско́лько, мно́го", "genitivo plural", "пять лет, десять рубле́й, мно́го часо́в")],
        note="Rige con el número en nominativo o acusativo inanimado. En los demás casos, número y sustantivo concuerdan: с пятью́ рубля́ми."))
    T.append(static_table("ru", "na-v", "в o на + preposicional (lugar)",
        ["Preposición", "Ejemplos"],
        [("Espacios cerrados, ciudades, países", "в", "в шко́ле, в Москве́, в Испа́нии"),
         ("Superficies, espacios abiertos", "на", "на столе́, на у́лице, на пло́щади"),
         ("Actos y eventos", "на", "на конце́рте, на уро́ке, на рабо́те"),
         ("Puntos cardinales, islas, montes", "на", "на се́вере, на Ку́бе, на Кавка́зе"),
         ("Excepciones lexicalizadas", "на", "на по́чте, на вокза́ле, на заво́де, на ка́федре")],
        note="Para la dirección (¿adónde?) se usan las mismas preposiciones con acusativo: в шко́лу, на рабо́ту. Desde dónde: из / с + genitivo."))

    G += [
        topic("ru", "alphabet-reading", "Alfabeto cirílico y reglas de lectura", "A1", """
El alfabeto ruso tiene 33 letras. Las vocales van en parejas **dura / blanda**: а/я, э/е, ы/и, о/ё, у/ю. La vocal blanda **palataliza** la consonante anterior; el **signo blando ь** también, y el **signo duro ъ** separa una consonante de la vocal siguiente (подъе́зд).

**El acento** es libre y móvil y no se escribe en los textos normales; en esta app se marca siempre (кни́га). Determina la pronunciación de las vocales:

- **Аканье**: la **о** átona suena [a] o [ə]: *молоко́* [məlʌˈko].
- **Иканье**: **е** y **я** átonas suenan [ɪ]: *река́* [rʲɪˈka], *язы́к* [jɪˈzɨk].
- **ё** siempre es tónica: *ещё, мёд*.

**Ensordecimiento final**: las sonoras al final de palabra se pronuncian sordas: *хлеб* [xlʲep], *друг* [druk], *глаз* [glas]. Y por asimilación ante sorda: *ло́дка* [ˈlotkə].

**г** se lee [v] en la terminación -ого / -его: *его́* [jɪˈvo], *ничего́*.
""", ["Leer cirílico", "Aplicar la reducción vocálica", "Aplicar el ensordecimiento final"],
            [("молоко [moloko]", "молоко́ [məlʌˈko]", "La о átona se reduce."),
             ("его [jego]", "его́ [jɪˈvo]", "г se lee [v] en -ого/-его."),
             ("хлеб [xleb]", "хлеб [xlʲep]", "Ensordecimiento final de la б.")],
            [("Я пью молоко.", "Bebo leche."), ("Это мой друг.", "Este es mi amigo.")],
            related=ids(L, "молоко", "хлеб", "друг", "его"),
            exams=["TORFL Элементарный (A1): lectura y comprensión oral"], refs=[f"{WADE}, §§ 1-10", "Аванесов, Русское литературное произношение (1984)"], difficulty=True),

        topic("ru", "gender-plural", "Género y plural de los sustantivos", "A1", """
El ruso tiene **tres géneros**, que se reconocen casi siempre por la terminación del nominativo singular:

- **Masculino**: consonante (стол), **-й** (музе́й), algunos en **-ь** (слова́рь).
- **Femenino**: **-а / -я** (кни́га, неде́ля), muchos en **-ь** (тетра́дь, ночь).
- **Neutro**: **-о / -е / -ё** (окно́, зда́ние), y los diez en **-мя** (и́мя, вре́мя).

Los terminados en **-ь** deben aprenderse con su género. Los masculinos «naturales» en -а (па́па, дя́дя, мужчи́на) son masculinos y concuerdan como tales.

**Plural** (nominativo): masc. y fem. → **-ы / -и** (столы́, кни́ги); neutros → **-а / -я** (о́кна, зда́ния). Tras **г, к, х, ж, ш, щ, ч** se escribe **и**, nunca ы (regla ortográfica). Muchos masculinos hacen el plural tónico en **-а́** (дома́, города́, глаза́).
""", ["Reconocer el género", "Formar el plural nominativo", "Aplicar la regla ortográfica"],
            [("книгы", "кни́ги", "Tras к se escribe и."),
             ("мой папа хорошая", "мой па́па хоро́ший", "па́па es masculino."),
             ("домы", "дома́", "Plural irregular en -а́."),
             ("моя словарь", "мой слова́рь", "слова́рь es masculino.")],
            [("Это новый словарь.", "Este es un diccionario nuevo."), ("На столе лежат книги.", "Sobre la mesa hay libros.")],
            tables=["ru:table:spelling-rules", "ru:table:decl-книга", "ru:table:decl-стол", "ru:table:decl-окно", "ru:table:decl-музей",
                    "ru:table:decl-здание", "ru:table:decl-тетрадь", "ru:table:decl-словарь"],
            related=ids(L, "книга", "стол", "окно", "музей", "здание", "тетрадь", "словарь", "папа"),
            exams=["TORFL Элементарный: gramática nominal básica"], refs=[f"{WADE}, §§ 21-60", f"{RG80}, §§ 1130-1160"]),

        topic("ru", "prepositional", "El caso preposicional: lugar y tema", "A1", """
El **preposicional** solo aparece tras preposición:

- **в / на + prep.**: lugar (¿dónde?). *в Москве́, на рабо́те*.
- **о (об, обо) + prep.**: tema (sobre). *Мы говори́м о кни́ге. Об э́том. Обо мне.*
- **при + prep.**: en presencia de, bajo (culto).

**Terminaciones:** casi siempre **-е** (в столе́, о кни́ге, в окне́). Pero **-и** en femeninos en -ь (в тетра́ди) y en los sustantivos en -ия / -ие / -ий (в Испа́нии, в зда́нии, о ге́нии); los demás en -й hacen -е (о музе́е). Plural: **-ах / -ях** (в города́х).

Un grupo de masculinos tiene un **locativo en -у́ tónica** tras в / на: *в саду́, на полу́, в лесу́, на берегу́, в аэропорту́* (frente a *о са́де*).

**¿в o на?** Es la duda más frecuente: ver la tabla.
""", ["Formar el preposicional", "Elegir entre в y на", "Usar el locativo en -у́"],
            [("в Испание", "в Испа́нии", "Los sustantivos en -ия hacen -ии."),
             ("в работе (lugar de trabajo)", "на рабо́те", "рабо́та va con на."),
             ("в лесе", "в лесу́", "Locativo en -у́ tónica."),
             ("о мной", "обо мне", "Ante мне la preposición es обо.")],
            [("Я живу в Москве.", "Vivo en Moscú."), ("Мы говорили о работе.", "Hablamos del trabajo."), ("Дети гуляют в лесу'.", "Los niños pasean por el bosque.")],
            tables=["ru:table:na-v"], related=ids(L, "работа", "лес", "сад", "пол", "почта", "вокзал"),
            exams=["TORFL Элементарный: localización"], refs=[f"{WADE}, §§ 86-90", f"{RG80}, §§ 1180-1190"], difficulty=True),

        topic("ru", "accusative", "El acusativo y la animación", "A1", """
El **acusativo** marca el complemento directo y la dirección tras **в / на** (*иду́ в шко́лу*).

- **Femeninos en -а / -я** → **-у / -ю**: *кни́гу, неде́лю*. Femeninos en -ь no cambian: *тетра́дь*.
- **Neutros** no cambian: *окно́, зда́ние*.
- **Masculinos inanimados** = nominativo: *Я ви́жу стол.*
- **Masculinos animados** = **genitivo**: *Я ви́жу бра́та, студе́нта.*

En **plural**, el acusativo de **todos** los animados (masc., fem. y neutros) es igual al genitivo: *Я ви́жу студе́нток, бра́тьев.* Los inanimados = nominativo.

El adjetivo sigue al sustantivo: *Я ви́жу но́вый стол / но́вого студе́нта.*
""", ["Formar el acusativo", "Aplicar la regla de animación"],
            [("Я вижу брат.", "Я ви́жу бра́та.", "Masculino animado: acusativo = genitivo."),
             ("Я читаю книга.", "Я чита́ю кни́гу.", "Femenino en -а → -у."),
             ("Я люблю собаки (pl.)", "Я люблю́ соба́к", "Animado plural: acusativo = genitivo.")],
            [("Я знаю этого студента.", "Conozco a este estudiante."), ("Мы идём в школу.", "Vamos al colegio.")],
            tables=["ru:table:decl-студент", "ru:table:decl-книга"], related=ids(L, "брат", "студент", "книга", "собака"),
            exams=["TORFL Элементарный"], refs=[f"{WADE}, §§ 66-70"]),

        topic("ru", "genitive", "El genitivo: posesión, ausencia y cantidad", "A2", """
El **genitivo** es el caso más frecuente del ruso después del nominativo. Usos básicos:

- **Posesión y pertenencia**: *кни́га бра́та* (el libro del hermano), *центр го́рода*.
- **Tener**: **у + genitivo + (есть)**: *У меня́ есть маши́на.* En pasado y futuro se conjuga быть: *У меня́ была́ / бу́дет маши́на.*
- **Ausencia**: **нет / не́ было / не бу́дет + genitivo**: *У меня́ нет маши́ны. Его́ нет до́ма.*
- **Cantidad**: *мно́го, ма́ло, ско́лько, не́сколько* + genitivo plural (o singular para incontables): *мно́го книг, мно́го воды́*.
- **Preposiciones**: из, от, до, без, для, у, по́сле, о́коло, кро́ме…

**Terminaciones del singular:** masc./neutros **-а / -я**; femeninos **-ы / -и**. El **genitivo plural** es el más irregular: masc. **-ов / -ев / -ей** (столо́в, музе́ев, слова́рей); fem. y neutros en -а/-о **sin terminación** (книг, окон, с vocal móvil); en -ь **-ей** (тетра́дей).
""", ["Usar у + gen. para la posesión", "Usar нет + gen.", "Formar el genitivo plural"],
            [("У меня нет машина.", "У меня́ нет маши́ны.", "Tras нет, genitivo."),
             ("Я имею брата (habla corriente).", "У меня́ есть брат.", "La posesión se expresa con у + genitivo."),
             ("много книгов", "мно́го книг", "Femenino en -а: genitivo plural sin terminación."),
             ("Вчера не было его.", "Вчера́ его́ не́ было.", "No había: не́ было + gen., en neutro.")],
            [("У меня есть брат.", "Tengo un hermano."), ("Сегодня его нет на работе.", "Hoy no está en el trabajo."), ("В городе много музеев.", "En la ciudad hay muchos museos.")],
            tables=["ru:table:decl-музей", "ru:table:decl-тетрадь"], related=ids(L, "нет", "много", "мало", "сколько"),
            exams=["TORFL Базовый (A2): posesión, ausencia, cantidad"], refs=[f"{WADE}, §§ 91-110", f"{RG80}, §§ 2290-2320"], difficulty=True),

        topic("ru", "dative", "El dativo", "A2", """
El **dativo** marca al destinatario (*Я дал кни́гу бра́ту*) y aparece en muchas construcciones **impersonales**, donde el español usa sujeto:

- **gustar**: *Мне нра́вится э́тот фильм* (me gusta esta película). El objeto gustado es el sujeto gramatical: *Мне нра́вятся э́ти фи́льмы*.
- **necesidad**: *Мне ну́жно / на́до рабо́тать.* *Мне нужна́ по́мощь.*
- **edad**: *Мне два́дцать лет.*
- **estados**: *Мне хо́лодно, ему́ ску́чно, нам ве́село.*
- **preposiciones**: **к** (hacia, a casa de: *к врачу́*), **по** (por, según: *по у́лице, по телефо́ну*).

**Terminaciones:** masc./neutros **-у / -ю**; femeninos **-е** (-и en -ь y en -ия): *бра́ту, кни́ге, тетра́ди, Мари́и*; plural **-ам / -ям**.
""", ["Formar el dativo", "Construir frases impersonales con dativo"],
            [("Я нравлюсь этот фильм.", "Мне нра́вится э́тот фильм.", "La persona que siente va en dativo."),
             ("Мне нравится эти книги.", "Мне нра́вятся э́ти кни́ги.", "El verbo concuerda con lo que gusta."),
             ("Я двадцать лет.", "Мне два́дцать лет.", "La edad se expresa con dativo."),
             ("Я иду к врач.", "Я иду́ к врачу́.", "к rige dativo.")],
            [("Мне нравится этот город.", "Me gusta esta ciudad."), ("Мне нужно позвонить маме.", "Tengo que llamar a mamá."), ("Сколько тебе лет?", "¿Cuántos años tienes?")],
            related=ids(L, "нравиться", "нужно", "надо", "холодно"),
            exams=["TORFL Базовый: expresar gustos y necesidades"], refs=[f"{WADE}, §§ 111-120"]),

        topic("ru", "instrumental", "El instrumental", "A2", """
Usos principales del **instrumental**:

- **Instrumento o medio**: *писа́ть ру́чкой, е́хать по́ездом*.
- **Compañía con с**: *ко́фе с молоко́м, я гуля́ю с дру́гом*.
- **Predicativo** con **быть** (pasado/futuro), **стать, рабо́тать, явля́ться**: *Он был студе́нтом. Она́ рабо́тает врачо́м. Я хочу́ стать инжене́ром.* En presente no hay verbo y va en nominativo: *Он врач.*
- **Interés** con **занима́ться, интересова́ться, увлека́ться**: *Я занима́юсь спо́ртом.*
- **Lugar** con **над, под, пе́ред, за, ме́жду**: *над столо́м, за до́мом*.

**Terminaciones:** masc./neutros **-ом / -ем (-ём)**; femeninos **-ой / -ей** (-ью en -ь: тетра́дью); plural **-ами / -ями**.
""", ["Formar el instrumental", "Usar el instrumental predicativo", "Usar с + instrumental"],
            [("Он работает врач.", "Он рабо́тает врачо́м.", "Profesión con рабо́тать: instrumental."),
             ("Я занимаюсь спорт.", "Я занима́юсь спо́ртом.", "занима́ться rige instrumental."),
             ("кофе с молоко", "ко́фе с молоко́м", "с de compañía: instrumental."),
             ("Он есть студентом.", "Он студе́нт.", "En presente no hay verbo y va en nominativo.")],
            [("Я пишу ручкой.", "Escribo con bolígrafo."), ("Мой брат работает учителем.", "Mi hermano trabaja de profesor."), ("Мы гуляли с собакой.", "Paseamos con el perro.")],
            related=ids(L, "работать", "заниматься", "стать", "ручка"),
            exams=["TORFL Базовый: profesión, aficiones"], refs=[f"{WADE}, §§ 121-135"]),

        topic("ru", "personal-pronouns", "Pronombres personales", "A1", """
Los pronombres personales se declinan en los seis casos (ver tabla). Puntos clave:

- Tras preposición, **он, она́, оно́, они́** añaden **н-**: *у него́, к ней, с ни́ми, о них*. Los **posesivos** его́, её, их **no** cambian: *у его́ бра́та*.
- **Я** + preposición: algunas preposiciones añaden -о: *ко мне, со мной, обо мне*.
- **вы** de cortesía se escribe a veces **Вы** en cartas y concuerda en plural incluso con una sola persona: *Вы бы́ли пра́вы*.

El pronombre sujeto **no se omite** normalmente en ruso (a diferencia del español): *Я зна́ю, ты зна́ешь*.
""", ["Declinar pronombres personales", "Aplicar la н- tras preposición"],
            [("у его", "у него́", "Pronombre tras preposición: н-."),
             ("с я", "со мной", "Instrumental de я: мной; preposición со.")],
            [("Я дал ему книгу.", "Le di el libro."), ("Пойдёшь со мной?", "¿Vienes conmigo?"), ("У неё есть кошка.", "Ella tiene una gata.")],
            tables=["ru:table:pronouns"], related=ids(L, "я", "ты", "он", "она", "мы", "вы", "они"),
            exams=["TORFL Элементарный"], refs=[f"{WADE}, §§ 140-150"]),

        topic("ru", "present-conjugation", "El presente: primera y segunda conjugación", "A1", """
**Primera conjugación** (-е-/-ё-): *чита́ть* → чита́ю, чита́ешь, чита́ет, чита́ем, чита́ете, чита́ют. Si la terminación es tónica aparece **ё**: *идти́* → иду́, идёшь, идёт…

**Segunda conjugación** (-и-): la mayoría de verbos en **-ить** y algunos en -еть / -ать: *говори́ть* → говорю́, говори́шь, говори́т, говори́м, говори́те, говоря́т.

**Alternancias**: muchos verbos cambian la consonante final de la raíz:
- 1.ª conj., en todas las personas: *писа́ть* → пишу́, пи́шешь… пи́шут.
- 2.ª conj., solo en la 1.ª sg.: *ви́деть* → ви́жу, ви́дишь; *люби́ть* → люблю́, лю́бишь.

**Acento móvil**: en *писа́ть* y *мочь* el acento pasa de la terminación (1.ª sg.) a la raíz (demás personas): пишу́ / пи́шешь; могу́ / мо́жешь.

**хоте́ть** es mixto: хочу́, хо́чешь, хо́чет (1.ª), хоти́м, хоти́те, хотя́т (2.ª).
""", ["Identificar la conjugación", "Aplicar alternancias consonánticas", "Situar el acento móvil"],
            [("я писаю", "я пишу́", "Alternancia с → ш en todas las personas."),
             ("они хочут", "они́ хотя́т", "хоте́ть: plural de 2.ª conjugación."),
             ("я видю", "я ви́жу", "Alternancia д → ж en la 1.ª sg."),
             ("ты говорешь", "ты говори́шь", "2.ª conjugación: -ишь.")],
            [("Что ты читаешь?", "¿Qué lees?"), ("Я пишу письмо.", "Escribo una carta."), ("Мы хотим есть.", "Tenemos hambre.")],
            tables=[f"ru:table:conj-{w}" for w in ("читать", "говорить", "писать", "жить", "мочь", "хотеть")],
            related=ids(L, "читать", "говорить", "писать", "жить", "мочь", "хотеть", "видеть", "любить"),
            exams=["TORFL Элементарный"], refs=[f"{WADE}, §§ 260-290"], difficulty=True),

        topic("ru", "past-tense", "El pasado", "A1", """
El pasado se forma con la raíz del infinitivo + **-л** y **concuerda en género y número** con el sujeto (no en persona):

- *он чита́л, она́ чита́ла, оно́ чита́ло, они́ чита́ли*.
- *я чита́л* (hablante hombre) / *я чита́ла* (hablante mujer).

Con **вы** de cortesía el verbo va en plural: *Вы бы́ли пра́вы*.

**Irregulares frecuentes**: *идти́* → шёл, шла, шло, шли; *мочь* → мог, могла́; *есть* → ел, е́ла; *нести́* → нёс, несла́.

**Acento**: en verbos monosilábicos el femenino suele llevar el acento al final: *был, была́, бы́ло, бы́ли; жил, жила́; взял, взяла́*.
""", ["Formar el pasado", "Concordar en género", "Situar el acento del femenino"],
            [("Она читал.", "Она́ чита́ла.", "Concordancia con el sujeto femenino."),
             ("Я идтил.", "Я шёл.", "Pasado irregular de идти́."),
             ("она была (con acento en la raíz)", "она́ была́", "Femenino de быть: acento final.")],
            [("Вчера я был дома.", "Ayer estuve en casa."), ("Она жила в Москве.", "Ella vivía en Moscú."), ("Мы шли по улице.", "Íbamos por la calle.")],
            tables=[f"ru:table:conj-{w}" for w in ("читать", "жить", "идти", "мочь")], related=ids(L, "быть", "жить", "идти"),
            exams=["TORFL Элементарный"], refs=[f"{WADE}, §§ 300-305"]),

        topic("ru", "motion-verbs", "Verbos de movimiento: идти́ / ходи́ть, е́хать / е́здить", "A2", """
Los verbos de movimiento forman **parejas imperfectivas**: uno **unidireccional** (movimiento en una dirección, en curso) y otro **multidireccional** (ida y vuelta, habitual, sin dirección).

| A pie | En vehículo |
|---|---|
| идти́ — ходи́ть | е́хать — е́здить |

- **Unidireccional**: *Я иду́ в магази́н* (ahora voy a la tienda). *Когда́ я шёл домо́й, начался́ дождь.*
- **Multidireccional**: hábito (*Я ча́сто хожу́ в кино́*), ida y vuelta en pasado (*Вчера́ я ходи́л в кино́* = fui y volví), movimiento sin rumbo (*Он хо́дит по ко́мнате*), capacidad (*Ребёнок уже́ хо́дит*).

**¿A pie o en vehículo?** El ruso lo distingue siempre: para ir a otra ciudad se usa е́хать / е́здить: *За́втра я е́ду в Петербу́рг.*

Con prefijos (при-, у-, в-, вы-…) se forman pares aspectuales: прийти́ / приходи́ть. Se verá en B1.
""", ["Elegir verbo unidireccional o multidireccional", "Distinguir a pie / en vehículo"],
            [("Вчера я шёл в кино (y volví).", "Вчера́ я ходи́л в кино́.", "Ida y vuelta en pasado: multidireccional."),
             ("Завтра я иду в Москву (en tren).", "За́втра я е́ду в Москву́.", "Viaje a otra ciudad: е́хать."),
             ("Я часто иду в бассейн.", "Я ча́сто хожу́ в бассе́йн.", "Hábito: multidireccional.")],
            [("Куда ты идёшь?", "¿Adónde vas?"), ("Каждый день я хожу на работу пешком.", "Cada día voy al trabajo a pie."), ("Летом мы ездили на море.", "En verano fuimos al mar.")],
            tables=[f"ru:table:conj-{w}" for w in ("идти", "ходить", "ехать", "ездить")], related=ids(L, "идти", "ходить", "ехать", "ездить"),
            exams=["TORFL Базовый: desplazamientos"], refs=[f"{WADE}, §§ 390-410", "Muravyova, Verbs of Motion in Russian (Russky Yazyk)"], difficulty=True),

        topic("ru", "svoj", "Posesivos y el reflexivo свой", "A2", """
Los posesivos **мой, твой, наш, ваш** se declinan como adjetivos y concuerdan con lo poseído. **его́, её, их** son invariables.

**свой** («su propio») se refiere siempre al **sujeto de la oración**. Es obligatorio en 3.ª persona cuando el poseedor es el sujeto, porque **его́ / её / их** indicarían a otra persona:

- *Ива́н лю́бит свою́ жену́.* (Iván quiere a su propia mujer)
- *Ива́н лю́бит его́ жену́.* (Iván quiere a la mujer de otro)

En 1.ª y 2.ª persona **свой** es opcional: *Я взял мою́ / свою́ кни́гу.*

**свой no se usa en el sujeto**: *Его́ жена́ рабо́тает* (no «своя́ жена́»).
""", ["Declinar los posesivos", "Usar свой para el sujeto"],
            [("Он читает его книгу (la suya propia).", "Он чита́ет свою́ кни́гу.", "Poseedor = sujeto: свой."),
             ("Своя мама работает.", "Его́ ма́ма рабо́тает.", "свой no va en el sujeto."),
             ("в ихней машине", "в их маши́не", "их es invariable; «и́хний» es vulgar.")],
            [("Она рассказала о своей семье.", "Ella habló de su familia."), ("Это наш дом.", "Esta es nuestra casa.")],
            tables=["ru:table:adj-мой", "ru:table:adj-свой"], related=ids(L, "свой", "мой", "твой", "наш", "ваш"),
            exams=["TORFL Базовый"], refs=[f"{WADE}, §§ 160-165", f"{RG80}, § 1323"], difficulty=True),

        topic("ru", "adjectives", "Adjetivos: declinación y formas cortas", "A2", """
Los adjetivos concuerdan con el sustantivo en **género, número y caso**. Hay terminaciones **duras** (но́вый), **blandas** (си́ний) y **mixtas** por las reglas ortográficas (хоро́ший, большо́й, ру́сский).

- Acento en la raíz: **-ый** (но́вый); acento en la terminación: **-о́й** (большо́й, молодо́й).
- Tras г, к, х se escribe -ий: *ру́сский*; tras ж, ш, ч, щ la -о átona pasa a -е: *хоро́шего*.

**Formas cortas** (predicativas): *нов, нова́, но́во, но́вы*. Se usan solo como predicado y expresan a menudo un estado temporal o relativo: *Он бо́лен* (está enfermo), *Э́то пла́тье мне мало́* (este vestido me queda pequeño). Algunas son obligatorias: *рад, до́лжен, гото́в, согла́сен*.
""", ["Declinar adjetivos duros y mixtos", "Usar formas cortas predicativas"],
            [("хорошый", "хоро́ший", "Tras ш se escribe и."),
             ("Я рада видеть тебя (dicho por un hombre).", "Я рад тебя́ ви́деть.", "рад concuerda con el hablante."),
             ("Он должный работать.", "Он до́лжен рабо́тать.", "до́лжен solo tiene forma corta.")],
            [("Это большой город.", "Es una ciudad grande."), ("Я рад тебя видеть.", "Me alegro de verte.")],
            tables=["ru:table:adj-новый", "ru:table:adj-хороший", "ru:table:adj-большой"], related=ids(L, "новый", "хороший", "большой", "рад", "должен"),
            exams=["TORFL Базовый"], refs=[f"{WADE}, §§ 170-200"]),

        topic("ru", "numerals-cases", "Números y caso del sustantivo", "A2", """
El número **rige** el caso del sustantivo cuando está en nominativo o acusativo:

- **1** (y 21, 31…): nominativo singular, y **оди́н** concuerda: *оди́н год, одна́ неде́ля, одно́ окно́*.
- **2, 3, 4** (22, 23, 24…): **genitivo singular**: *два го́да, три неде́ли*. **два** tiene femenino **две**: *две кни́ги*.
- **5–20** y decenas: **genitivo plural**: *пять лет, два́дцать книг*.

**год** hace **лет** en genitivo plural: *пять лет*. **челове́к** se mantiene tras número: *пять челове́к*.

Los adjetivos entre **2–4** y el sustantivo van en **genitivo plural** (masc./neutro) o nominativo plural (fem.): *два больши́х до́ма, две но́вые кни́ги*.
""", ["Concordar número y sustantivo", "Usar лет y челове́к tras número"],
            [("пять годов", "пять лет", "Genitivo plural de год: лет."),
             ("два книги", "две кни́ги", "Femenino: две."),
             ("три рубли", "три рубля́", "2–4: genitivo singular."),
             ("пять людей", "пять челове́к", "Tras número: челове́к.")],
            [("Мне двадцать один год.", "Tengo veintiún años."), ("У меня две сестры.", "Tengo dos hermanas."), ("Это сто'ит пять рублей.", "Cuesta cinco rublos.")],
            tables=["ru:table:numerals-nouns"], related=ids(L, "один", "два", "год", "рубль", "человек"),
            exams=["TORFL Элементарный-Базовый: números, precios, edad"], refs=[f"{WADE}, §§ 210-240"], difficulty=True),

        topic("ru", "negation-questions", "Negación y preguntas", "A1", """
**не** se coloca **justo delante** de lo que niega: *Я не зна́ю. Не я э́то сде́лал.* **нет** es «no» como respuesta y el verbo de ausencia (+ genitivo).

La **doble negación** es obligatoria con *никто́, ничего́, никогда́, нигде́, никуда́*: *Я никого́ не ви́жу. Он никогда́ не опа́здывает.*

**Preguntas totales**: no cambian el orden; la entonación sube sobre la palabra preguntada: *Ты был в Москве́?* Con **ли** (más formal): *Был ли ты в Москве́?*

**Interrogativos**: кто, что, где, куда́, отку́да, когда́, почему́, заче́м, как, ско́лько, чей. Distinguir **где** (dónde, sin movimiento) y **куда́** (adónde): *Где ты живёшь? Куда́ ты идёшь?*
""", ["Negar con не y нет", "Usar la doble negación", "Distinguir где / куда́"],
            [("Я вижу никого.", "Я никого́ не ви́жу.", "Doble negación obligatoria."),
             ("Где ты идёшь?", "Куда́ ты идёшь?", "Dirección: куда́."),
             ("Я не нет денег.", "У меня́ нет де́нег.", "нет + genitivo expresa la ausencia.")],
            [("Я ничего не понимаю.", "No entiendo nada."), ("Куда ты идёшь?", "¿Adónde vas?"), ("Почему ты не пришёл?", "¿Por qué no viniste?")],
            related=ids(L, "не", "нет", "никто", "никогда", "где", "куда"),
            exams=["TORFL Элементарный"], refs=[f"{WADE}, §§ 520-530"]),
    ]
    return G, T, []
