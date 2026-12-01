"""Fase 7: temas añadidos tras revisar la alineación con ТРКИ/TORFL (no sustituyen a ninguno de la fase 4).
Ejemplos sin acentos: finalize.py los acentúa con el índice validado."""
from gram_common import *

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


def build(L):
    T = []
    for lem in ("рисовать", "давать", "любить", "платить"):
        lx = find(L, lem, "verb")
        T.append(table("ru", f"prs-alt-{lem}", f"{lx['lemma_accented']} — presente", lx, ["Presente"],
                       [(l, [["V", "PRS", p, n]]) for l, p, n in P]))
    T.append(static_table("ru", "position-verbs", "Verbos de posición y de colocación",
        ["Estar (где? + prep.)", "Poner (куда́? + acus.) impf. / pf.", "Ponerse / sentarse (куда́?) impf. / pf."],
        [("De pie, vertical", "стоя́ть", "ста́вить / поста́вить", "встава́ть / встать"),
         ("Tumbado, horizontal", "лежа́ть", "класть / положи́ть", "ложи́ться / лечь"),
         ("Sentado", "сиде́ть", "сажа́ть / посади́ть", "сади́ться / сесть"),
         ("Colgado", "висе́ть", "ве́шать / пове́сить", "—")],
        note="Los verbos de estado responden a где? (preposicional); los de movimiento a куда́? (acusativo): Кни́га лежи́т на столе́ — Я кладу́ кни́гу на стол."))
    G = [
        topic("ru", "present-alternations", "El presente: verbos en -овать, -авать y alternancias consonánticas", "A2", """
Muchos verbos frecuentes **cambian la raíz** en presente; no basta con quitar -ть y añadir las terminaciones.

**-овать / -евать → -у-** en todas las personas: рисова́ть → рису́ю, рису́ешь…; танцева́ть → танцу́ю; организова́ть → организу́ю. Es un grupo productivo (muchos préstamos: фотографи́ровать, интересова́ться).

**-авать → -а-** (se pierde -ва-) en los verbos con raíz да-, зна-, ста-: дава́ть → даю́, даёшь; узнава́ть → узнаю́; встава́ть → встаю́. El imperativo, en cambio, conserva -ва-: дава́й, встава́й.

**Alternancia en toda la conjugación (1.ª conjugación)**: писа́ть → пишу́, пи́шешь; сказа́ть → скажу́, ска́жешь; ре́зать → ре́жу.

**Alternancia solo en la 1.ª persona del singular (2.ª conjugación)**: la consonante final de la raíz cambia en я y vuelve en las demás personas:
- б, п, в, ф, м → +л: люби́ть → люблю́, лю́бишь; купи́ть → куплю́.
- д, з → ж: ви́деть → ви́жу; ходи́ть → хожу́, хо́дишь.
- с → ш: проси́ть → прошу́, про́сишь.
- т → ч (o щ): плати́ть → плачу́, пла́тишь; отве́тить → отве́чу.
- ст → щ: пусти́ть → пущу́.

**Acento móvil**: en muchos de estos verbos el acento cae en la terminación en я y retrocede en las demás personas (люблю́ / лю́бишь, прошу́ / про́сишь). Las tablas generadas a partir del léxico lo muestran.
""",
              ["Conjugar los verbos en -овать y -авать", "Aplicar la alternancia consonántica en la 1.ª persona", "Reconocer el acento móvil"],
              [("я рисоваю", "я рисую", "-овать → -у- en presente."),
               ("я даваю", "я даю", "-авать pierde -ва- en presente."),
               ("я любю", "я люблю", "б → бл en la 1.ª persona del singular."),
               ("ты хожишь", "ты ходишь", "La alternancia д → ж solo afecta a la 1.ª persona del singular."),
               ("я писаю", "я пишу", "писать alterna с → ш en todas las personas.")],
              [("Что ты рисуешь?", "¿Qué dibujas?"), ("Я встаю в семь часов.", "Me levanto a las siete."),
               ("Я часто хожу в бассейн.", "Voy a menudo a la piscina."), ("Я плачу' за всех.", "Pago yo por todos.")],
              tables=[f"ru:table:prs-alt-{v}" for v in ("рисовать", "давать", "любить", "платить")],
              related=ids(L, "рисовать", "танцевать", "давать", "вставать", "узнавать", "писать", "любить", "видеть", "ходить", "просить", "платить"),
              exams=["TORFL A2: Лексика. Грамматика — formas verbales del presente", "TORFL A1-A2"],
              refs=[WADE, RG80], difficulty=True),

        topic("ru", "study-verbs", "Aprender, estudiar, saber y poder: учи́ть, изуча́ть, учи́ться, занима́ться, знать, уме́ть, мочь", "A2", """
El español usa «estudiar» y «aprender» para casi todo; el ruso distingue varios verbos y cada uno pide un caso distinto:

- **учи́ть** + acusativo: aprender de memoria, estudiar algo concreto: *учи́ть слова́, учи́ть стихи́*. También «enseñar» (+ acusativo de la persona + dativo de la materia): *учи́ть дете́й матема́тике*.
- **изуча́ть** + acusativo: estudiar a fondo una materia o un objeto: *изуча́ть исто́рию, изуча́ть ру́сский язы́к*.
- **учи́ться**: ser estudiante, estudiar en un centro: *Он у́чится в университе́те*; aprender una habilidad, con dativo o infinitivo: *учи́ться пла́ванию / учи́ться пла́вать*.
- **занима́ться** + instrumental: dedicarse a algo, practicar; sin complemento, «estudiar, hacer los deberes»: *занима́ться спо́ртом, занима́ться ру́сским; Я занима́юсь в библиоте́ке*.

**Saber y poder**:
- **знать** + acusativo / о + preposicional: conocer un dato o a alguien: *Я зна́ю его́ а́дрес. Я зна́ю об э́том.*
- **уме́ть** + infinitivo: saber hacer algo aprendido: *Я уме́ю пла́вать.*
- **мочь** + infinitivo: poder (capacidad física, posibilidad o permiso en una situación concreta): *Я не могу́ сего́дня пла́вать — я бо́лен.*
""",
              ["Elegir el verbo adecuado para estudiar y aprender", "Usar el caso que rige cada verbo", "Distinguir знать, уметь y мочь"],
              [("Я учусь русский язык.", "Я изучаю русский язык. / Я учу русский язык.", "учиться no lleva complemento en acusativo."),
               ("Я занимаюсь спорт.", "Я занимаюсь спортом.", "заниматься rige instrumental."),
               ("Я знаю плавать.", "Я умею плавать.", "Saber hacer algo: уметь + infinitivo."),
               ("Он учит в университете (= es estudiante).", "Он учится в университете.", "Ser estudiante en un centro: учиться.")],
              [("Моя сестра учится в школе.", "Mi hermana va al colegio."),
               ("Вечером я учу новые слова'.", "Por la tarde aprendo palabras nuevas."),
               ("Ты умеешь играть на гитаре?", "¿Sabes tocar la guitarra?")],
              related=ids(L, "учить", "изучать", "учиться", "заниматься", "знать", "уметь", "мочь"),
              exams=["TORFL A2: Лексика. Грамматика — régimen verbal", "TORFL A1-A2: hablar de los estudios y el trabajo"],
              refs=[WADE, RG80], difficulty=True),

        topic("ru", "sebya-sam", "Себя́, сам y друг дру́га", "B1", """
**Себя́** es el pronombre reflexivo («a sí mismo, consigo») y sirve para **todas las personas**. No tiene nominativo:

| Gen./Acus. | Dat./Prep. | Instr. |
|---|---|---|
| себя́ | себе́ | собо́й |

Se usa cuando el complemento se refiere al **sujeto** de la oración: *Он ду́мает то́лько о себе́. Я купи́л себе́ кни́гу. Возьми́ зонт с собо́й.* Usar его́ / её aquí cambiaría el sentido (otra persona).

Muchas expresiones fijas: *у себя́ (до́ма)* — en su casa; *чу́вствовать себя́* — sentirse; *вести́ себя́* — comportarse; *дово́лен собо́й* — satisfecho de sí mismo.

**Сам, сама́, само́, са́ми** es enfático («él mismo, en persona, por sí solo»): *Я сам э́то сде́лал. Она́ сама́ позвони́ла.* No confundir con **са́мый** (superlativo: *са́мый большо́й*).

**Друг дру́га** es recíproco («el uno al otro»). El primer elemento no cambia; el segundo toma el caso que pide el verbo, y **la preposición va en medio**: *Они́ лю́бят друг дру́га. Мы ду́маем друг о дру́ге. Они́ ча́сто говоря́т друг с дру́гом.*
""",
              ["Usar себя en todos sus casos", "Distinguir себя / его, сам / самый", "Construir el recíproco друг друга con preposición"],
              [("Он говорит только о нём (de sí mismo).", "Он говорит только о себе.", "Referencia al sujeto: себя."),
               ("Возьми зонт с себя.", "Возьми зонт с собой.", "Instrumental de себя: собой."),
               ("Мы думаем о друг друге.", "Мы думаем друг о друге.", "La preposición va entre los dos elementos."),
               ("Я чувствую хорошо.", "Я чувствую себя хорошо.", "чувствовать себя = sentirse.")],
              [("Как вы себя чувствуете?", "¿Cómo se encuentra?"), ("Она сама приготовила у'жин.", "Ella misma preparó la cena."),
               ("Они помогают друг другу.", "Se ayudan el uno al otro.")],
              related=ids(L, "себя", "сам", "самый", "друг", "чувствовать"),
              exams=["TORFL B1: Лексика. Грамматика — pronombres", "ТРКИ-1"],
              refs=[WADE, RG80], difficulty=True),

        topic("ru", "position-verbs", "Verbos de posición: стоя́ть / ста́вить, лежа́ть / класть, сиде́ть / сажа́ть, висе́ть / ве́шать", "B1", """
El español dice «estar» y «poner» para todo; el ruso **especifica la posición** del objeto (ver tabla):

- **стоя́ть / ста́вить** — en vertical o apoyado sobre su base: botellas, platos, muebles, coches. *Ва́за стои́т на столе́. Поста́вь буты́лку в холоди́льник.*
- **лежа́ть / класть (положи́ть)** — en horizontal o sin posición definida: libros apilados, llaves, documentos, dinero. *Ключи́ лежа́т на столе́. Положи́ де́ньги в карма́н.*
- **сиде́ть / сажа́ть (посади́ть)** — personas sentadas; *сажа́ть* también es «plantar»: *посади́ть де́рево*.
- **висе́ть / ве́шать (пове́сить)** — colgado: *Карти́на виси́т на стене́.*

**Dónde frente a adónde.** Los verbos de **estado** (стоя́ть, лежа́ть, сиде́ть, висе́ть) responden a **где?** y van con **в / на + preposicional**. Los de **colocación** (ста́вить, класть…) y los de **cambio de postura** (встать, лечь, сесть) responden a **куда́?** y van con **в / на + acusativo**: *сесть на стул*, *лечь на дива́н*.

El imperfectivo de *положи́ть* es **класть** (кладу́, кладёшь). La forma *ложи́ть* no es normativa.
""",
              ["Elegir el verbo según la posición", "Distinguir где? (prep.) y куда? (acus.)", "Usar los pares aspectuales irregulares"],
              [("Я положил книгу на столе.", "Я положил книгу на стол.", "Colocar: куда? + acusativo."),
               ("Я ложу ключи в сумку.", "Я кладу ключи в сумку.", "El imperfectivo normativo es класть."),
               ("Сядь на стуле.", "Сядь на стул.", "Cambio de postura: куда? + acusativo."),
               ("Бутылка лежит на столе (de pie).", "Бутылка стои'т на столе.", "Objeto en vertical: стоять.")],
              [("Где мои очки? — Они лежат на полке.", "¿Dónde están mis gafas? — Están en la estantería."),
               ("Повесь пальто в шкаф.", "Cuelga el abrigo en el armario."),
               ("Он сел у окна.", "Se sentó junto a la ventana.")],
              tables=["ru:table:position-verbs"],
              related=ids(L, "стоять", "лежать", "сидеть", "висеть", "поставить", "класть", "положить", "посадить", "вешать", "повесить", "встать", "лечь", "сесть", "ложиться", "садиться"),
              exams=["TORFL B1: Лексика. Грамматика — verbos de posición y movimiento", "ТРКИ-1"],
              refs=[WADE, RG80], difficulty=True),
    ]
    return G, T, []
