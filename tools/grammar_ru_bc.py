"""Fase 4 · bloques 2-4: gramática rusa B1, B2 y C1.
Ejemplos sin acentos: finalize.py los acentúa con el índice validado."""
from gram_common import *
from grammar_ru_a import ids, WADE, RG80

ROZ = "Розенталь, Справочник по правописанию и стилистике (ред. 2018)"
TIM = "Тимофеева и др., Типовые тесты по русскому языку как иностранному (ТРКИ), Златоуст"


def build(L):
    T, G = [], []
    rows = []
    for w in ("новый", "хороший", "плохой", "большой", "маленький", "молодой", "старый", "высокий", "простой", "дорогой", "дешёвый", "интересный", "лёгкий", "тяжёлый", "близкий", "далёкий"):
        try:
            lx = find(L, w, "adj")
        except KeyError:
            continue
        c = cell(lx, ["ADJ", "CMPR"])[0]
        if c != "—":
            rows.append({"label": lx["lemma_accented"], "cells": [c]})
    T.append({"id": "ru:table:comparatives", "lang": "ru", "title": "Comparativos sintéticos del léxico", "columns": ["Comparativo"],
              "rows": rows, "note": "Formas tomadas del léxico validado (OpenRussian / OpenCorpora). Irregulares: лу́чше, ху́же, бо́льше, ме́ньше, ста́рше, мла́дше.",
              "provenance": {"status": "verified", "sources": ["openrussian", "opencorpora"], "checks": ["celdas tomadas de las formas validadas"]}})
    T.append(static_table("ru", "motion-prefixes", "Prefijos de los verbos de movimiento",
        ["Significado", "Perfectivo / imperfectivo", "Preposiciones"],
        [("при-", "llegar", "прийти́ / приходи́ть; прие́хать / приезжа́ть", "в, на, к"),
         ("у-", "irse, marcharse", "уйти́ / уходи́ть; уе́хать / уезжа́ть", "из, с, от"),
         ("в- (во-)", "entrar", "войти́ / входи́ть; въе́хать / въезжа́ть", "в"),
         ("вы-", "salir", "вы́йти / выходи́ть; вы́ехать / выезжа́ть", "из, с"),
         ("пере-", "cruzar; mudarse", "перейти́ / переходи́ть", "через (o acusativo)"),
         ("под-", "acercarse", "подойти́ / подходи́ть", "к"), ("от-", "alejarse", "отойти́ / отходи́ть", "от"),
         ("до-", "llegar hasta", "дойти́ / доходи́ть", "до"), ("за-", "pasar por; entrar un momento", "зайти́ / заходи́ть", "в, к, за"),
         ("про-", "pasar de largo; recorrer", "пройти́ / проходи́ть", "ми́мо, че́рез"), ("об- (обо-)", "rodear", "обойти́ / обходи́ть", "вокру́г"),
         ("с- (со-)", "bajar; ir y volver", "сойти́ / сходи́ть", "с")],
        note="Con prefijo, идти́ pasa a -йти́ y е́здить a -езжа́ть. El verbo unidireccional prefijado es perfectivo; el multidireccional prefijado, imperfectivo."))
    T.append(static_table("ru", "participles", "Participios y gerundios",
        ["Formación", "Ejemplo"],
        [("Participio activo de presente (imperf.)", "3.ª pl. sin -т + -щий", "чита́ть → чита́ющий; говори́ть → говоря́щий"),
         ("Participio activo de pasado", "raíz del pasado + -вший / -ший", "чита́ть → чита́вший; принести́ → принёсший"),
         ("Participio pasivo de presente (imperf.)", "1.ª pl. + -ый", "чита́ть → чита́емый; люби́ть → люби́мый"),
         ("Participio pasivo de pasado (perf.)", "-нный / -енный / -тый", "прочита́ть → прочи́танный; реши́ть → решённый; закры́ть → закры́тый"),
         ("Forma corta pasiva", "-н, -на, -но, -ны / -т", "Кни́га прочи́тана. Дверь закры́та."),
         ("Gerundio imperfectivo", "raíz del presente + -я / -а", "чита́ть → чита́я; говори́ть → говоря́"),
         ("Gerundio perfectivo", "raíz del pasado + -в (-вшись)", "прочита́ть → прочита́в; верну́ться → верну́вшись")],
        note="Los participios se declinan como adjetivos; los gerundios son invariables."))
    T.append(static_table("ru", "indefinite", "Pronombres indefinidos",
        ["Matiz", "Ejemplos"],
        [("-то", "alguien concreto pero desconocido o no mencionado", "кто́-то звони́л; где́-то здесь"),
         ("-нибудь", "cualquiera, no determinado (preguntas, futuro, imperativo)", "Кто́-нибудь звони́л? Купи́ что́-нибудь."),
         ("кое-", "algo concreto que el hablante conoce pero no dice", "Мне на́до ко́е-что сказа́ть."),
         ("ни-", "negación (con не)", "никто́ не звони́л"), ("не́- (acentuado)", "no hay quien / nada que (+ infinitivo)", "Не́кому звони́ть. Не́чего де́лать.")],
        note="-то y -нибудь se escriben con guion; кое- también (salvo con preposición: кое с кем)."))
    T.append(static_table("ru", "time-expressions", "Expresiones de tiempo",
        ["Construcción", "Ejemplo"],
        [("Día de la semana", "в + acusativo", "в понеде́льник"), ("Mes, año", "в + preposicional", "в ма́е, в 2020 году́"),
         ("Semana", "на + preposicional", "на э́той неде́ле"), ("Fecha", "genitivo", "пе́рвого ма́я"),
         ("Hora", "в + acusativo", "в три часа́"), ("Hace", "acusativo + наза́д", "два го́да наза́д"),
         ("Dentro de", "че́рез + acusativo", "че́рез неде́лю"), ("Durante (resultado)", "за + acusativo", "Он прочита́л кни́гу за день."),
         ("Para (plazo previsto)", "на + acusativo", "Я прие́хал на неде́лю."), ("Antes / después de", "до / по́сле + genitivo", "до обе́да, по́сле рабо́ты")]))
    T.append(static_table("ru", "particles", "Partículas modales frecuentes",
        ["Valor", "Ejemplo"],
        [("же", "énfasis, evidencia, insistencia", "Я же тебе́ говори́л!"), ("ведь", "pues, es que (evidencia compartida)", "Ведь ты зна́ешь."),
         ("-то", "tópico contrastivo", "Я-то зна́ю, а он нет."), ("ли", "interrogación; si (indirecta)", "Не зна́ю, придёт ли он."),
         ("ра́зве", "¿acaso? (sorpresa, duda)", "Ра́зве ты не зна́ешь?"), ("неуже́ли", "¿de verdad? (asombro)", "Неуже́ли э́то пра́вда?"),
         ("да́же", "incluso", "Он да́же не позвони́л."), ("вот / вон", "aquí está / allí está", "Вот мой дом."),
         ("ну", "bueno; pues", "Ну, пошли́!"), ("ведь / же en imperativo", "suavizan o urgen", "Иди́ же!")]))

    B1 = [
        topic("ru", "aspect-imperative-future", "El aspecto en el futuro, el imperativo y tras verbos de fase", "B1", """
**Futuro**: el imperfectivo forma un futuro **compuesto** (*бу́ду чита́ть*); el perfectivo, un futuro **simple** con las desinencias del presente (*прочита́ю*). *За́втра я бу́ду писа́ть весь день / За́втра я напишу́ письмо́.*

**Imperativo**: el **perfectivo** pide una acción concreta (*Закро́й окно́*); el **imperfectivo** invita a empezar, insiste o expresa cortesía (*Сади́тесь! Входи́те!*). En **negativo** se usa casi siempre el **imperfectivo**: *Не закрыва́й окно́!* El perfectivo negativo es una advertencia: *Не упади́!* (¡no te vayas a caer!).

**Tras verbos de fase** (*начина́ть, конча́ть, продолжа́ть, перестава́ть*) y tras *устава́ть, привыка́ть, нра́виться* (gusto habitual) el infinitivo es **imperfectivo**: *Я на́чал чита́ть.*

**Tras нельзя́**: imperfectivo = prohibido (*Здесь нельзя́ кури́ть*); perfectivo = imposible (*Э́ту дверь нельзя́ откры́ть*).
""", ["Formar los dos futuros", "Elegir aspecto en el imperativo", "Usar imperfectivo tras verbos de fase"],
            [("Я буду прочитать.", "Я прочита́ю. / Я бу́ду чита́ть.", "El perfectivo no se combina con бу́ду."),
             ("Я начал прочитать книгу.", "Я на́чал чита́ть кни́гу.", "Tras начина́ть: imperfectivo."),
             ("Не закрой окно! (prohibición)", "Не закрыва́й окно́!", "Prohibición: imperfectivo.")],
            [("Завтра я буду работать весь день.", "Mañana trabajaré todo el día."), ("Он перестал курить.", "Dejó de fumar."), ("Не опаздывай!", "¡No llegues tarde!")],
            tables=["ru:table:aspect-pairs"], related=ids(L, "начинать", "кончать", "перестать", "нельзя"),
            exams=["TORFL I (B1): uso del aspecto"], refs=[f"{WADE}, §§ 330-360", "Рассудова, Употребление видов глагола в русском языке (1982)"], difficulty=True),

        topic("ru", "prefixed-motion", "Verbos de movimiento con prefijo", "B1", """
Al añadir un **prefijo** al par идти́ / ходи́ть se obtiene un **par aspectual**:

- prefijo + verbo unidireccional → **perfectivo**: *прийти́, уйти́, вы́йти*.
- prefijo + verbo multidireccional → **imperfectivo**: *приходи́ть, уходи́ть, выходи́ть*.

Con е́хать / е́здить el imperfectivo usa **-езжа́ть**: *прие́хать / приезжа́ть*.

El prefijo aporta la dirección (ver tabla) y exige **preposiciones** concretas: *войти́ в ко́мнату, вы́йти из до́ма, подойти́ к окну́, отойти́ от окна́, перейти́ (че́рез) у́лицу, дойти́ до угла́*.

**Pasado**: *Он пришёл* (llegó y está aquí) / *Он приходи́л* (vino y se fue: «estuvo aquí»). Este «resultado anulado» del imperfectivo es típico de los verbos de movimiento y de *брать, открыва́ть, включа́ть*.
""", ["Elegir prefijo y preposición", "Formar los pares prefijados", "Distinguir пришёл / приходи́л"],
            [("Он вышел в дома.", "Он вы́шел из до́ма.", "вы- se construye con из."),
             ("Я подошёл в окну.", "Я подошёл к окну́.", "под- se construye con к."),
             ("Он приехивал.", "Он приезжа́л.", "Imperfectivo de прие́хать: приезжа́ть."),
             ("Ко мне пришёл брат (y ya se fue).", "Ко мне приходи́л брат.", "Ida y vuelta: imperfectivo.")],
            [("Когда ты придёшь домой?", "¿Cuándo llegarás a casa?"), ("Он вышел из комнаты.", "Salió de la habitación."), ("Вчера ко мне приходил друг.", "Ayer vino a verme un amigo.")],
            tables=["ru:table:motion-prefixes"], related=ids(L, "прийти", "уйти", "выйти", "войти", "перейти", "подойти", "приехать", "уехать"),
            exams=["TORFL I (B1): desplazamientos"], refs=[f"{WADE}, §§ 411-430", "Muravyova, Verbs of Motion in Russian"], difficulty=True),

        topic("ru", "reflexive-verbs", "Verbos en -ся", "B1", """
El sufijo **-ся** (**-сь** tras vocal) tiene varios valores:

- **Reflexivo**: *мы́ться, одева́ться* (lavarse, vestirse).
- **Recíproco**: *встреча́ться, целова́ться, ссо́риться* (encontrarse, besarse, pelearse).
- **Pasivo** (con imperfectivos): *Дом стро́ится* (la casa se está construyendo).
- **Medio / emocional**: *ра́доваться, боя́ться, удивля́ться, нра́виться*.
- **Impersonal**: *Мне не спи́тся* (no consigo dormir), *Мне хо́чется пить* (me apetece beber).
- **Solo con -ся** (sin forma simple): *смея́ться, боя́ться, улыба́ться, наде́яться*.

Los verbos en -ся son **intransitivos**: no tienen complemento directo en acusativo. Muchos rigen otros casos: *боя́ться* + genitivo, *ра́доваться* + dativo, *интересова́ться* + instrumental.

Pronunciación: **-ться / -тся** se leen [tsə].
""", ["Reconocer los valores de -ся", "Usar el régimen de los verbos en -ся"],
            [("Я боюсь собаку.", "Я бою́сь соба́к. / Я бою́сь э́той соба́ки.", "боя́ться rige genitivo."),
             ("Он радуется подарок.", "Он ра́дуется пода́рку.", "ра́доваться rige dativo."),
             ("Я хочется пить.", "Мне хо́чется пить.", "Construcción impersonal con dativo.")],
            [("Мы встретились в кафе.", "Nos encontramos en el café."), ("Он интересуется историей.", "Le interesa la historia."), ("Мне не спи'тся.", "No consigo dormir.")],
            related=ids(L, "бояться", "радоваться", "интересоваться", "смеяться", "встречаться"),
            exams=["TORFL I"], refs=[f"{WADE}, §§ 370-380", f"{RG80}, §§ 1450-1470"]),

        topic("ru", "comparison", "Comparativo y superlativo", "B1", """
**Comparativo sintético** (invariable, predicativo): **-ее / -ей**: *нове́е, интере́снее*. Con alternancia consonántica, **-е**: *доро́же, деше́вле, ле́гче, бли́же*. Irregulares: **лу́чше, ху́же, бо́льше, ме́ньше, ста́рше, мла́дше**.

**Comparativo analítico**: **бо́лее / ме́нее** + adjetivo (declinable): *бо́лее интере́сная кни́га*. Necesario cuando el adjetivo es atributivo y se declina.

**Segundo término**: **чем** + nominativo (*Он вы́ше, чем я*) o **genitivo** sin preposición tras el comparativo sintético (*Он вы́ше меня́*).

**Superlativo**: **са́мый** + adjetivo (*са́мый большо́й го́род*), o sintético en **-ейший / -айший** (culto: *краси́вейший, ближа́йший*). Absoluto: *лу́чше всех* (mejor que todos), *бо́льше всего́* (más que nada).

**Cuantificación**: *гора́здо / намно́го лу́чше* (mucho mejor), *чуть-чу́ть* (un poco).
""", ["Formar comparativos sintéticos y analíticos", "Construir el segundo término"],
            [("более лучше", "лу́чше", "No se combinan бо́лее y la forma sintética."),
             ("Он выше чем меня.", "Он вы́ше, чем я. / Он вы́ше меня́.", "Tras чем: nominativo; sin чем: genitivo."),
             ("самый лучший (en registro cuidado)", "са́мый хоро́ший / лу́чший", "Evitar el pleonasmo en registro formal.")],
            [("Москва больше Петербу'рга.", "Moscú es más grande que San Petersburgo."), ("Это самый интересный фильм.", "Es la película más interesante."), ("Сегодня гораздо теплее, чем вчера.", "Hoy hace mucho más calor que ayer.")],
            tables=["ru:table:comparatives"], related=ids(L, "лучше", "хуже", "больше", "меньше", "самый", "гораздо"),
            exams=["TORFL I"], refs=[f"{WADE}, §§ 201-215"]),

        topic("ru", "conditional-byl", "El condicional con бы", "B1", """
El modo condicional (сослага́тельное наклоне́ние) se forma con el **pasado + бы** y no distingue tiempo:

- **Irreal**: *Е́сли бы у меня́ бы́ло вре́мя, я бы пое́хал на мо́ре.* (si tuviera / hubiera tenido tiempo, iría / habría ido al mar). El contexto decide si es presente o pasado.
- **Cortesía y deseo**: *Я бы хоте́л спроси́ть… Ты бы отдохну́л.* (deberías descansar).
- **Condicional real** (sin бы): **е́сли** + futuro / presente: *Е́сли бу́дет дождь, мы оста́немся до́ма.* A diferencia del inglés, se usa el **futuro** tras е́сли.

**бы** puede ir tras cualquier palabra, pero no al principio: *Я бы пошёл / Я пошёл бы.*

**Чтобы** = что + бы (para que, que + subjuntivo): se ve en su propio tema.
""", ["Formar el condicional con бы", "Distinguir condicional real e irreal"],
            [("Если будет время, я бы поехал (irreal).", "Е́сли бы бы́ло вре́мя, я бы пое́хал.", "Irreal: бы en ambas partes con pasado."),
             ("Если завтра идёт дождь (futuro)", "Е́сли за́втра пойдёт дождь", "Condición futura: futuro tras е́сли."),
             ("Бы я хотел…", "Я бы хоте́л…", "бы no va al principio.")],
            [("Я бы хотел заказать столик.", "Quisiera reservar una mesa."), ("Если бы я знал, я бы тебе сказал.", "Si lo hubiera sabido, te lo habría dicho."), ("Если будет хорошая погода, мы пойдём гулять.", "Si hace buen tiempo, iremos a pasear.")],
            related=ids(L, "бы", "если"), exams=["TORFL I: hipótesis"], refs=[f"{WADE}, §§ 340-345"], difficulty=True),

        topic("ru", "chtoby", "Чтобы: finalidad y deseo", "B1", """
**чтобы** introduce:

- **Finalidad**: con el **mismo sujeto** + infinitivo: *Я пришёл, что́бы помо́чь.* Con **distinto sujeto** + **pasado**: *Я пришёл, что́бы ты не скуча́л.*
- **Deseo, orden, petición** de que otro haga algo, tras *хоте́ть, проси́ть, сказа́ть, ва́жно, ну́жно*: *Я хочу́, что́бы ты пришёл.* (quiero que vengas). El verbo va **siempre en pasado**, aunque el sentido sea futuro.

Compárese: *Он сказа́л, что ты придёшь* (informa: dijo que vendrías) / *Он сказа́л, что́бы ты пришёл* (ordena: dijo que vinieras).

Para la finalidad con verbos de movimiento puede omitirse чтобы: *Я пришёл помо́чь.*
""", ["Usar чтобы con infinitivo o pasado", "Distinguir что y чтобы"],
            [("Я хочу, чтобы ты придёшь.", "Я хочу́, что́бы ты пришёл.", "Tras что́бы con otro sujeto: pasado."),
             ("Я хочу, что ты пришёл.", "Я хочу́, что́бы ты пришёл.", "Deseo: что́бы."),
             ("Я пришёл, чтобы я помог.", "Я пришёл, что́бы помо́чь.", "Mismo sujeto: infinitivo.")],
            [("Мама попросила, чтобы я купил хлеб.", "Mamá me pidió que comprara pan."), ("Я учу русский, чтобы читать Толстого.", "Estudio ruso para leer a Tolstói.")],
            related=ids(L, "чтобы", "просить", "хотеть"), exams=["TORFL I"], refs=[f"{WADE}, §§ 540-545"], difficulty=True),

        topic("ru", "kotoryj", "Oraciones de relativo con который", "B1", """
**кото́рый** concuerda en **género y número** con su antecedente, pero toma el **caso** que exige su función en la oración de relativo:

- *Э́то студе́нт, кото́рый живёт ря́дом.* (sujeto, nom.)
- *Э́то студе́нтка, кото́рую я ви́дел.* (objeto, ac. fem.)
- *Э́то друг, кото́рому я звони́л.* (dat.)
- *Э́то дом, в кото́ром я живу́.* (prep. con в)
- *Э́то писа́тель, кни́ги кото́рого я чита́ю.* (genitivo posesivo, **detrás** del sustantivo)

Se escribe **siempre coma** delante. Tras **тот, то, всё** se usa **кто / что**: *Тот, кто зна́ет…; Всё, что ты сказа́л…*. **где / куда́** pueden sustituir a *в кото́ром*: *го́род, где я роди́лся*.
""", ["Declinar который según su función", "Usar кто / что tras тот / всё"],
            [("Девушка, который я видел.", "Де́вушка, кото́рую я ви́дел.", "Concordancia fem. y caso acusativo."),
             ("Дом, который я живу.", "Дом, в кото́ром я живу́.", "Preposición + caso exigido."),
             ("Все, который знают…", "Все, кто зна́ет…", "Tras все: кто (con verbo en singular)."),
             ("писатель, которого книги", "писа́тель, кни́ги кото́рого", "Genitivo posesivo detrás del sustantivo.")],
            [("Это книга, которую я тебе обещал.", "Este es el libro que te prometí."), ("Город, в котором я живу, очень красивый.", "La ciudad en la que vivo es muy bonita."), ("Всё, что ты сказал, правда.", "Todo lo que dijiste es verdad.")],
            related=ids(L, "который", "кто", "что"), exams=["TORFL I"], refs=[f"{WADE}, §§ 550-555", ROZ], difficulty=True),

        topic("ru", "time-expressions", "Expresiones de tiempo", "B1", """
El ruso usa **distintas preposiciones y casos** según la unidad temporal (ver tabla). Puntos difíciles para hispanohablantes:

- **в + acusativo** para días y horas (*в сре́ду, в пять часо́в*), pero **в + preposicional** para meses y años (*в ию́ле, в 1990 году́*) y **на + preposicional** para semanas (*на про́шлой неде́ле*).
- **за + acusativo** = tiempo empleado en completar algo (con perfectivo): *Я написа́л статью́ за два часа́.*
- **на + acusativo** = duración prevista tras la acción: *Я уезжа́ю на ме́сяц.* (me voy por un mes)
- **Duración simple**: acusativo **sin preposición**: *Я жил там год. Мы ждали два часа́.*
- **Fechas** en genitivo: *Я роди́лся пя́того ма́рта.*
""", ["Elegir preposición y caso para las expresiones temporales", "Distinguir за y на"],
            [("в прошлой неделе", "на про́шлой неде́ле", "Semanas: на + prep."),
             ("Я прочитал книгу в два дня.", "Я прочита́л кни́гу за два дня.", "Tiempo empleado: за + ac."),
             ("Я уехал за месяц.", "Я уе́хал на ме́сяц.", "Duración prevista: на + ac."),
             ("в понедельнике", "в понеде́льник", "Días: в + acusativo.")],
            [("Я родился в мае.", "Nací en mayo."), ("Через неделю у нас экзамен.", "Dentro de una semana tenemos examen."), ("Он приехал на три дня.", "Ha venido para tres días.")],
            tables=["ru:table:time-expressions"], related=ids(L, "через", "назад", "неделя", "месяц"),
            exams=["TORFL Базовый-I"], refs=[f"{WADE}, §§ 470-490"], difficulty=True),

        topic("ru", "indefinite-pronouns", "Pronombres indefinidos: -то, -нибудь, кое-, ни-, не-", "B1", """
Los indefinidos se forman con los interrogativos (кто, что, где, куда́, когда́, как, како́й, чей) y partículas:

- **-то**: existe, pero no se sabe o no se dice cuál: *Кто́-то звони́л.* (llamó alguien). Típico en pasado y presente.
- **-нибудь**: cualquiera, sin determinar; en preguntas, futuro, imperativo, condiciones: *Позвони́ кому́-нибудь. Ты что́-нибудь ви́дел?*
- **кое-**: el hablante sabe pero no lo dice: *Я тебе́ ко́е-что принёс.*
- **ни-** + не: negación (*никто́ не знал*). Con preposición, esta va **en medio**: *ни с кем, ни о чём*.
- **не́-** (tónico) + infinitivo en dativo: *Мне не́куда идти́* (no tengo adónde ir), *Не́чего де́лать.*
""", ["Elegir entre -то y -нибудь", "Usar ни- y не́- con preposición"],
            [("Кто-нибудь звонил вчера (sé que alguien llamó).", "Кто́-то звони́л вчера́.", "Hecho real en pasado: -то."),
             ("Купи что-то.", "Купи́ что́-нибудь.", "Imperativo: -нибудь."),
             ("Я не говорил с никем.", "Я ни с кем не говори́л.", "La preposición va entre ни y el pronombre."),
             ("Мне нечего делать (= no quiero)", "Мне не́чего де́лать (= no tengo nada que hacer)", "не́- indica ausencia de objeto.")],
            [("Кто-то оставил тебе записку.", "Alguien te dejó una nota."), ("Ты куда-нибудь поедешь летом?", "¿Irás a algún sitio en verano?"), ("Мне некуда спеши'ть.", "No tengo prisa por ir a ningún sitio.")],
            tables=["ru:table:indefinite"], related=ids(L, "никто", "ничего", "некуда", "нечего"),
            exams=["TORFL I"], refs=[f"{WADE}, §§ 155-160"], difficulty=True),

        topic("ru", "impersonal", "Oraciones impersonales", "B1", """
El ruso construye muchas oraciones **sin sujeto en nominativo**; la persona afectada va en **dativo**:

- **Predicativos en -о**: *Мне хо́лодно, ве́село, ску́чно, интере́сно, тру́дно.* Pasado y futuro con было / бу́дет: *Мне бы́ло ску́чно.*
- **Modales**: *мо́жно* (se puede), *нельзя́* (no se puede / está prohibido), *на́до / ну́жно* (hay que), *пора́* (es hora de): *Нам пора́ идти́.*
- **Verbos impersonales**: *Мне везёт* (tengo suerte), *Мне не хвата́ет вре́мени* (me falta tiempo, + genitivo), *Его́ тошни́т* (+ acusativo).
- **Fenómenos naturales**: *Темне́ет. Холода́ет.* Y la forma neutra pasada: *Доро́гу занесло́ сне́гом* (la nieve cubrió la carretera).
- **Infinitivo + dativo** (obligación, fatalidad, duda): *Что мне де́лать? Тебе́ не поня́ть.*
""", ["Construir impersonales con dativo", "Usar мо́жно, нельзя́, пора́"],
            [("Я холодно.", "Мне хо́лодно.", "Estado: dativo + predicativo."),
             ("Мне не хватает время.", "Мне не хвата́ет вре́мени.", "не хвата́ет + genitivo."),
             ("Мне было нужна помощь.", "Мне была́ нужна́ по́мощь.", "нужна́ concuerda con по́мощь (fem.).")],
            [("Нам пора' идти.", "Es hora de irnos."), ("Мне было очень интересно.", "Me pareció muy interesante."), ("Здесь нельзя курить.", "Aquí no se puede fumar.")],
            related=ids(L, "можно", "нельзя", "надо", "пора", "холодно", "хватать"),
            exams=["TORFL I"], refs=[f"{WADE}, §§ 500-515", f"{RG80}, §§ 2370-2400"], difficulty=True),
    ]

    B2 = [
        topic("ru", "participles", "Participios", "B2", """
Los **participios** (прича́стия) son adjetivos verbales; se declinan y concuerdan con el sustantivo. Hay cuatro (ver tabla):

- **Activo de presente**: *чита́ющий студе́нт* (el estudiante que lee).
- **Activo de pasado**: *чита́вший / прочита́вший* (que leía / que leyó).
- **Pasivo de presente** (solo imperfectivos transitivos, escaso en el habla): *люби́мый, уважа́емый*.
- **Pasivo de pasado** (perfectivos): *прочи́танная кни́га, закры́тая дверь, решённая зада́ча*.

Las **formas cortas pasivas** forman la **voz pasiva** perfectiva: *Магази́н закры́т. Пробле́ма решена́. Дом был постро́ен в 1900 году́.*

Son propios de la lengua escrita; en el habla se prefiere **который**: *студе́нт, кото́рый чита́ет*. El **participio con complementos** (оборо́т) va entre comas si sigue al sustantivo: *Студе́нт, сидя́щий у окна́, мой брат.*
""", ["Formar los cuatro participios", "Usar las formas cortas pasivas", "Transformar participio ↔ который"],
            [("прочитаная книга", "прочи́танная кни́га", "Participio pasivo pleno: -нн-."),
             ("Магазин закрытый (estado ahora).", "Магази́н закры́т.", "Predicado de estado: forma corta."),
             ("Задача решенна.", "Зада́ча решена́.", "Forma corta: una sola н.")],
            [("Студент, сидя'щий у окна, мой брат.", "El estudiante sentado junto a la ventana es mi hermano."), ("Дверь была закрыта.", "La puerta estaba cerrada."), ("Это решённый вопрос.", "Es una cuestión resuelta.")],
            tables=["ru:table:participles"], related=ids(L, "закрытый", "уважаемый", "любимый"),
            exams=["TORFL II (B2): textos escritos"], refs=[f"{WADE}, §§ 430-450", ROZ], difficulty=True),

        topic("ru", "gerunds", "Gerundios (деепричастия)", "B2", """
El **gerundio** (деепричастие) es invariable y expresa una acción secundaria **del mismo sujeto** que la principal:

- **Imperfectivo** (-я / -а, sobre la raíz del presente): simultaneidad: *Чита́я, он улыба́лся.* (leyendo / mientras leía, sonreía).
- **Perfectivo** (-в / -вши / -вшись): anterioridad: *Прочита́в письмо́, он улыбну́лся.* (tras leer la carta, sonrió).

**Regla del mismo sujeto**: es un error clásico usarlo con sujetos distintos: ✗ *Подъезжа́я к ста́нции, у меня́ слете́ла шля́па* (ejemplo célebre de Chéjov como error).

Algunos verbos no tienen gerundio imperfectivo (*писа́ть, есть, ждать*: se usa una subordinada). Forma de **быть**: *бу́дучи*.

Gerundios lexicalizados: *благодаря́* (gracias a), *несмотря́ на* (a pesar de), *спустя́* (al cabo de), *су́дя по* (a juzgar por).
""", ["Formar gerundios imperfectivos y perfectivos", "Respetar la regla del mismo sujeto"],
            [("Прочитая письмо, он ушёл.", "Прочита́в письмо́, он ушёл.", "Anterioridad: gerundio perfectivo en -в."),
             ("Гуляя по парку, пошёл дождь.", "Когда́ мы гуля́ли по па́рку, пошёл дождь.", "Sujetos distintos: no se usa gerundio."),
             ("Пиша письмо…", "Когда́ он писа́л письмо́…", "писа́ть no tiene gerundio imperfectivo.")],
            [("Верну'вшись домой, она позвонила матери.", "Al volver a casa, llamó a su madre."), ("Он слушал музыку, чита'я газету.", "Escuchaba música mientras leía el periódico."), ("Су'дя по всему, он прав.", "A juzgar por todo, tiene razón.")],
            tables=["ru:table:participles"], related=ids(L, "благодаря", "несмотря", "судя"),
            exams=["TORFL II"], refs=[f"{WADE}, §§ 451-460", ROZ], difficulty=True),

        topic("ru", "aspect-nuances", "Matices del aspecto: valor general-factual y resultado anulado", "B2", """
Más allá de «acción completa / en curso», el **imperfectivo** tiene usos que desconciertan al hispanohablante:

- **Valor general-factual** (общефакти́ческое): solo se afirma que la acción **ocurrió alguna vez**, sin interés por el resultado: *Ты чита́л «Войну́ и мир»? — Чита́л.* (¿Has leído…? — Sí). *Кто писа́л э́то письмо́?* (¿quién escribió esta carta?).
- **Resultado anulado**: la acción se hizo pero su resultado ya no existe: *Я открыва́л окно́* (abrí la ventana y luego se cerró) frente a *Я откры́л окно́* (y sigue abierta).
- **Negación**: *Я не чита́л э́ту кни́гу* (no la he leído nunca) / *Я не прочита́л э́ту кни́гу* (no la terminé, o no lo hice cuando se esperaba).
- **Presente histórico y narrativo**: el imperfectivo presente narra en pasado con viveza.

El **perfectivo** marca además **sucesión** de acciones (*Он встал, оде́лся и вы́шел*) y **potencialidad** en el futuro (*Он всё смо́жет*).
""", ["Usar el imperfectivo general-factual", "Reconocer el resultado anulado", "Elegir aspecto en la negación"],
            [("Ты прочитал «Анну Каренину»? (¿la has leído alguna vez?)", "Ты чита́л «А́нну Каре́нину»?", "Pregunta por la experiencia: imperfectivo."),
             ("Я не прочитал эту книгу никогда.", "Я никогда́ не чита́л э́ту кни́гу.", "Negación de la experiencia: imperfectivo."),
             ("Он вставал, оделся и вышел (sucesión).", "Он встал, оде́лся и вы́шел.", "Sucesión de acciones: perfectivo.")],
            [("Ты был в Петербурге? — Был, три года назад.", "¿Has estado en San Petersburgo? — Sí, hace tres años."), ("Кто брал мою ручку?", "¿Quién ha cogido mi bolígrafo?")],
            tables=["ru:table:aspect-pairs"], related=ids(L, "читать", "прочитать", "открывать", "открыть"),
            exams=["TORFL II"], refs=["Рассудова, Употребление видов глагола в русском языке", "Падучева, Семантические исследования (1996)"], difficulty=True),

        topic("ru", "numerals-declension", "Declinación de los numerales", "B2", """
Fuera del nominativo y el acusativo inanimado, número y sustantivo **concuerdan en caso** y el sustantivo va en **plural**:

- *с пятью́ друзья́ми, о двух бра́тьях, к трём часа́м, без десяти́ мину́т*.
- **два / три / четы́ре**: gen./prep. **двух, трёх, четырёх**; dat. **двум, трём**; instr. **двумя́, тремя́, четырьмя́**.
- **5–20, 30**: como sustantivos femeninos en -ь: *пяти́, пятью́*.
- **40, 90, 100**: solo dos formas: *сорок / сорока́, девяно́сто / девяно́ста, сто / ста*.
- **Centenas**: ambas partes se declinan: *двухсо́т, пятиста́м*.
- **Compuestos**: se declinan **todas** las palabras: *с двадцатью́ пятью́ рубля́ми*.

**Colectivos** (*дво́е, тро́е, че́тверо*) para personas masculinas, niños, pluralia tantum: *дво́е дете́й, тро́е су́ток*. **о́ба / о́бе** (ambos) concuerdan en género.
""", ["Declinar numerales cardinales", "Usar colectivos y о́ба / о́бе"],
            [("с пять друзьями", "с пятью́ друзья́ми", "En instrumental se declina también el número."),
             ("двое девушек", "две де́вушки", "Los colectivos no se usan con femeninos."),
             ("оба сестры", "о́бе сестры́", "о́бе para femenino.")],
            [("Я говорил с двумя студентами.", "Hablé con dos estudiantes."), ("У нас двое детей.", "Tenemos dos hijos."), ("Без десяти пять.", "Las cinco menos diez.")],
            tables=["ru:table:numerals-nouns"], related=ids(L, "два", "три", "пять", "оба", "двое"),
            exams=["TORFL II"], refs=[f"{WADE}, §§ 216-245", ROZ], difficulty=True),

        topic("ru", "cause-prepositions", "Preposiciones de causa y finalidad", "B2", """
El ruso distingue la causa según su **valoración** y **naturaleza**:

- **из-за** + genitivo: causa negativa: *Из-за дождя́ матч отмени́ли.*
- **благодаря́** + dativo: causa positiva: *Благодаря́ тебе́ я сдал экза́мен.*
- **от** + genitivo: causa física o emocional involuntaria: *дрожа́ть от хо́лода, пла́кать от ра́дости.*
- **из** + genitivo: motivo interno consciente: *из любопы́тства, из уваже́ния.*
- **по** + dativo: causa de un error o descuido, y formal: *по оши́бке, по боле́зни, по слу́чаю пра́здника.*
- **в связи́ с** + instrumental, **всле́дствие** + genitivo (formales).

**Finalidad**: **для** + genitivo (*для дете́й*), **ра́ди** (por el bien de), **с це́лью** + genitivo / infinitivo (formal).
""", ["Elegir preposición de causa", "Expresar finalidad formal"],
            [("Благодаря дождю матч отменили.", "Из-за дождя́ матч отмени́ли.", "Causa negativa: из-за."),
             ("плакать из радости", "пла́кать от ра́дости", "Emoción involuntaria: от."),
             ("из ошибки", "по оши́бке", "Error, descuido: по.")],
            [("Благодаря вашей помощи мы закончили вовремя.", "Gracias a su ayuda terminamos a tiempo."), ("Он сделал это из любопытства.", "Lo hizo por curiosidad."), ("Она дрожала от холода.", "Temblaba de frío.")],
            related=ids(L, "благодаря", "из-за", "связь"),
            exams=["TORFL II"], refs=[f"{WADE}, §§ 600-610", ROZ], difficulty=True),

        topic("ru", "verb-government", "Régimen verbal", "B2", """
Muchos verbos rusos rigen un caso o preposición distinto de su equivalente español. Grupos útiles:

- **Genitivo**: *боя́ться, избега́ть, достига́ть, жела́ть, тре́бовать, ждать* (genitivo con objetos abstractos: *ждать по́мощи*), *каса́ться*.
- **Dativo**: *помога́ть, звони́ть, ве́рить* (creer a alguien), *меша́ть* (molestar), *сове́товать, учи́ться* (aprender algo: *учи́ться му́зыке*), *ра́доваться*.
- **Instrumental**: *занима́ться, интересова́ться, по́льзоваться, руководи́ть, владе́ть, горди́ться, боле́ть* (padecer).
- **Preposición**: *ве́рить в* + ac. (creer en), *ду́мать о*, *серди́ться на*, *жа́ловаться на*, *наде́яться на*, *отвеча́ть на*, *влюби́ться в*, *жени́ться на* (casarse un hombre) / *вы́йти за́муж за* (casarse una mujer).
""", ["Usar el régimen de verbos frecuentes"],
            [("Я помогаю брата.", "Я помога́ю бра́ту.", "помога́ть rige dativo."),
             ("Он руководит компанию.", "Он руководи́т компа́нией.", "руководи́ть rige instrumental."),
             ("Она женилась на Иване.", "Она́ вы́шла за́муж за Ива́на.", "Mujer: вы́йти за́муж за + ac."),
             ("Я надеюсь в тебя.", "Я наде́юсь на тебя́.", "наде́яться на + ac.")],
            [("Я верю в тебя.", "Creo en ti."), ("Он пользуется компьютером каждый день.", "Usa el ordenador cada día."), ("Не мешай мне работать!", "¡No me molestes mientras trabajo!")],
            related=ids(L, "помогать", "руководить", "пользоваться", "надеяться", "мешать", "жениться"),
            exams=["TORFL II: léxico-gramática"], refs=["Розенталь, Управление в русском языке (словарь-справочник)", f"{WADE}, §§ 90-135"], difficulty=True),

        topic("ru", "word-order", "Orden de palabras y estructura informativa", "B2", """
El ruso tiene un orden **libre** gracias a los casos, pero no arbitrario: lo conocido (**тема**) va al principio y lo nuevo (**рема**) al final, donde recae el acento de la frase.

- *Кни́гу взял Ива́н.* (fue Iván quien cogió el libro) / *Ива́н взял кни́гу.* (Iván cogió el libro).
- *В ко́мнату вошла́ же́нщина.* (entró una mujer: sujeto nuevo al final) / *Же́нщина вошла́ в ко́мнату.* (la mujer, ya mencionada, entró).

El ruso **no tiene artículos**: el orden de palabras cumple a menudo su función (nuevo ≈ «un», conocido ≈ «el»).

En la lengua hablada la **entonación** puede marcar el foco en cualquier posición (ИК-2, ИК-3 de la entonación rusa: ver TORFL).
""", ["Ordenar tema y rema", "Expresar definitud con el orden"],
            [("Женщина вошла в комнату (presentando a alguien nuevo).", "В ко́мнату вошла́ же́нщина.", "Información nueva al final."),
             ("Иван взял книгу (respuesta a «¿quién cogió el libro?»).", "Кни́гу взял Ива́н.", "Lo preguntado va al final."),
             ("Это есть мой брат.", "Э́то мой брат.", "No se usa есть como cópula.")],
            [("На столе лежит письмо.", "Sobre la mesa hay una carta."), ("Письмо лежит на столе.", "La carta está sobre la mesa.")],
            related=ids(L, "лежать", "войти"),
            exams=["TORFL II"], refs=["Ковтунова, Современный русский язык: порядок слов и актуальное членение (1976)", f"{WADE}, §§ 620-630"]),

        topic("ru", "conjunctions", "Conjunciones subordinantes compuestas", "B2", """
El ruso escrito usa conjunciones compuestas con **то**: el demostrativo se declina según el verbo principal y la conjunción **что / чтобы** introduce la subordinada:

- **Causa**: *потому́ что, так как, поско́льку, и́з-за того́ что, благодаря́ тому́ что, в связи́ с тем что*.
- **Concesión**: *хотя́, несмотря́ на то что, пусть* (aunque sea).
- **Finalidad**: *для того́ что́бы, с тем что́бы*.
- **Tiempo**: *пока́* (mientras), *пока́ не* (hasta que), *как то́лько* (en cuanto), *до того́ как* (antes de que), *по́сле того́ как* (después de que), *с тех пор как* (desde que).
- **Correlativos con verbos**: *Я ду́маю о том, что…; Де́ло в том, что…* (la cuestión es que…); *Я согла́сен с тем, что…*

Atención a **пока́ не** = hasta que (con perfectivo): *Жди, пока́ я не приду́.*
""", ["Usar conjunciones compuestas con то", "Construir correlativos о том, что"],
            [("Я думаю, что о том…", "Я ду́маю о том, что…", "El correlativo va en el caso que pide el verbo."),
             ("Несмотря что он устал…", "Несмотря́ на то что он уста́л…", "Fórmula completa."),
             ("Жди, пока я приду.", "Жди, пока́ я не приду́.", "«hasta que»: пока́ не.")],
            [("Дело в том, что у меня нет времени.", "La cuestión es que no tengo tiempo."), ("После того как он ушёл, стало тихо.", "Después de que se fuera, todo quedó en silencio."), ("Несмотря на то что шёл дождь, мы гуляли.", "Aunque llovía, paseamos.")],
            related=ids(L, "поскольку", "хотя", "несмотря", "пока"),
            exams=["TORFL II"], refs=[f"{WADE}, §§ 560-590", ROZ]),

        topic("ru", "short-adjectives-adv", "Formas cortas: uso avanzado", "B2", """
Las **formas cortas** de los adjetivos tienen usos propios en B2:

- **Estado temporal o relativo** frente a cualidad permanente: *Он бо́лен* (está enfermo) / *Он больно́й челове́к* (es una persona enfermiza).
- **Exceso relativo a algo**: *Ту́фли мне велики́ / малы́* (los zapatos me quedan grandes / pequeños).
- **Con complemento**: *Он гото́в к экза́мену. Я дово́лен результа́том. Она́ похо́жа на мать.* Solo la forma corta admite complemento.
- **Obligatorias**: *рад, до́лжен, наме́рен, согла́сен, ну́жен*.
- **Registro**: la forma corta es más categórica y libresca: *Зада́ча сложна́.*

La forma corta neutra coincide con el **adverbio** y con el **predicativo**: *Ему́ ве́село* (predicativo), *Он ве́село поёт* (adverbio).
""", ["Elegir forma corta o larga", "Construir formas cortas con complemento"],
            [("Ботинки мне большие (me quedan grandes).", "Боти́нки мне велики́.", "Tamaño relativo: forma corta (велики́)."),
             ("Он похожий на отца.", "Он похо́ж на отца́.", "Con complemento: forma corta."),
             ("Я довольный результатом.", "Я дово́лен результа́том.", "Con complemento: forma corta.")],
            [("Я готов помо'чь.", "Estoy dispuesto a ayudar."), ("Она очень похожа на мать.", "Se parece mucho a su madre."), ("Это платье тебе мало.", "Este vestido te queda pequeño.")],
            related=ids(L, "готовый", "довольный", "похожий", "больной"),
            exams=["TORFL II"], refs=[f"{WADE}, §§ 186-200", "Виноградов, Русский язык: грамматическое учение о слове"]),
    ]

    C1 = [
        topic("ru", "particles", "Partículas modales", "C1", """
Las **partículas** (части́цы) son clave para sonar natural; expresan actitud y no se traducen palabra por palabra (ver tabla):

- **же**: énfasis, evidencia, reproche: *Я же говори́л!* (¡ya te lo dije!). Con interrogativos: *Где же он?* (¿pero dónde está?). Identidad: *тот же, там же*.
- **ведь**: apela a algo sabido por ambos: *Ведь ты обеща́л!* (¡pero si lo prometiste!).
- **-то**: tópico contrastivo: *Москва́-то большо́й го́род, а…*.
- **ра́зве / неуже́ли**: duda / asombro: *Ра́зве э́то возмо́жно?*.
- **ли**: interrogación culta y en indirectas: *Не зна́ю, придёт ли он.* No se usa **если** en interrogativas indirectas.
- **ну, вот, да́же, ведь, уж, -ка** (*Иди́-ка сюда́*: suaviza la orden).

Su posición es fija: **же, ли, -то, бы** son enclíticas (tras la palabra afectada).
""", ["Usar же, ведь, -то, ли", "Distinguir ли y если"],
            [("Я не знаю, если он придёт.", "Я не зна́ю, придёт ли он.", "Interrogativa indirecta: ли."),
             ("Же я говорил!", "Я же говори́л!", "же es enclítica."),
             ("Разве это правда! (asombro positivo)", "Неуже́ли э́то пра́вда!", "Asombro: неуже́ли; duda: ра́зве.")],
            [("Я же тебе говорил!", "¡Ya te lo dije!"), ("Ведь мы договорились.", "Pero si habíamos quedado en eso."), ("Неужели ты не знал?", "¿De verdad no lo sabías?")],
            tables=["ru:table:particles"], related=ids(L, "же", "ведь", "разве", "неужели", "ли"),
            exams=["TORFL III (C1): comprensión del habla espontánea"], refs=["Николаева, Функции частиц в высказывании (1985)", f"{WADE}, §§ 640-660"], difficulty=True),

        topic("ru", "officialese", "Estilo formal y lengua administrativa", "C1", """
El ruso escrito formal (официа́льно-делово́й и нау́чный стиль) se caracteriza por:

- **Nominalización**: *произвести́ ремо́нт* (en vez de *отремонти́ровать*), *осуществля́ть контро́ль, принима́ть уча́стие, оказа́ть по́мощь*.
- **Cadenas de genitivos**: *повыше́ние эффекти́вности испо́льзования ресу́рсов*.
- **Preposiciones denominales**: *в тече́ние, в связи́ с, в соотве́тствии с, в це́лях, по ме́ре, в отноше́нии, на основа́нии*.
- **Participios y gerundios** en lugar de subordinadas.
- **Pasiva** con -ся y formas cortas: *Рассма́тривается вопро́с… Реше́ние при́нято.*

Chukovski llamó **канцеляри́т** al abuso de este estilo en la lengua general; un buen texto C1 lo usa **solo donde corresponde** y evita *в ча́сти, на сего́дняшний день, име́ет ме́сто* fuera de documentos.
""", ["Reconocer y usar el estilo formal", "Evitar el канцеляри́т en registro neutro"],
            [("в течении года", "в тече́ние го́да", "Preposición: в тече́ние (con -е)."),
             ("в связи с этим вопрос (prep.)", "в связи́ с э́тим вопро́сом", "в связи́ с + instrumental."),
             ("согласно приказа", "согла́сно прика́зу", "согла́сно rige dativo.")],
            [("В соответствии с законом решение было принято.", "De acuerdo con la ley, se tomó la decisión."), ("В течение года мы приняли участие в трёх конференциях.", "A lo largo del año participamos en tres congresos.")],
            related=ids(L, "соответствие", "участие", "течение"),
            exams=["TORFL III: textos oficiales"], refs=["Чуковский, Живой как жизнь (1962)", ROZ], difficulty=True),

        topic("ru", "stress-patterns", "Patrones acentuales", "C1", """
El acento ruso es **libre y móvil**. No hay reglas sencillas, pero sí **patrones** frecuentes:

- **Sustantivos**: (a) fijo en la raíz (*кни́га*); (b) fijo en la terminación (*стол, стола́*); (c) móvil: raíz en singular, terminación en plural (*сло́во → слова́*), o al revés (*окно́ → о́кна*); (d) acento en la terminación salvo el acusativo singular (*рука́ → ру́ку, голова́ → го́лову, зима́ → зи́му*).
- **Verbos**: en el **pasado** muchos verbos monosilábicos acentúan el femenino en la terminación: *жил, жила́, жи́ло, жи́ли; дал, дала́; взял, взяла́*. En el **presente**, el tipo *писа́ть: пишу́, пи́шешь*.
- **Formas cortas**: *прав, права́, пра́во, пра́вы; мо́лод, молода́*.

**Errores normativos** muy discutidos: *звони́т* (no *зво́нит*), *кварта́л, тво́рог / творо́г, договор (догово́р)*. La norma académica prefiere **звони́т, догово́р, кварта́л**.
""", ["Reconocer patrones de acento móvil", "Aplicar la norma académica en verbos y sustantivos discutidos"],
            [("Он звонит (con acento en la raíz)", "он звони́т", "Norma: acento en la terminación."),
             ("договор (con acento en la segunda o)", "догово́р", "Norma: догово́р."),
             ("она была (acento en la raíz)", "она́ была́", "Femenino de pasado con acento final.")],
            [("Он звонит мне каждый день.", "Me llama cada día."), ("Мы подписали договор.", "Firmamos el contrato.")],
            related=ids(L, "звонить", "договор", "квартал", "рука", "зима"),
            exams=["TORFL III: corrección fonética"], refs=["Зарва, Словарь ударений (2001)", "Зализняк, Грамматический словарь русского языка"], difficulty=True),

        topic("ru", "punctuation", "Puntuación", "C1", """
La puntuación rusa es **gramatical** y más estricta que la española:

- **Coma antes de toda subordinada**: *Я зна́ю, что он придёт. Скажи́, где ты живёшь.*
- **Oraciones de participio y de gerundio**: el participio pospuesto y todo gerundio con complementos van entre comas: *Студе́нт, сда́вший экза́мен, ушёл. Прочита́в письмо́, он ушёл.*
- **Coma ante а, но, одна́ко**, y entre oraciones coordinadas con **и** si cada una tiene sujeto propio.
- **Incisos**: *коне́чно, наве́рное, ка́жется, к сожале́нию, во-пе́рвых* van entre comas.
- **Raya** (тире́) entre sujeto y predicado nominal cuando ambos son sustantivos: *Москва́ — столи́ца Росси́и.*
- **Comillas** «ёлочки» en la escritura estándar.
""", ["Colocar comas en subordinadas y construcciones participiales", "Usar la raya entre sujeto y predicado"],
            [("Я знаю что он придёт.", "Я зна́ю, что он придёт.", "Coma antes de la subordinada."),
             ("Москва столица России.", "Москва́ — столи́ца Росси́и.", "Raya entre dos sustantivos."),
             ("Он наверное прав.", "Он, наве́рное, прав.", "Inciso entre comas.")],
            [("Москва — столица России.", "Moscú es la capital de Rusia."), ("Он, к сожалению, не пришёл.", "Por desgracia, no vino.")],
            related=ids(L, "наверное", "конечно"), exams=["TORFL III: producción escrita"], refs=[ROZ, "Правила русской орфографии и пунктуации (2006)"]),

        topic("ru", "word-formation", "Formación de palabras", "C1", """
Conocer los formantes permite deducir y producir vocabulario culto:

**Sufijos nominales**: **-ость** (cualidad: *сло́жность*), **-ние / -ение** (acción: *реше́ние, чте́ние*), **-тель** (agente: *писа́тель*), **-ник / -щик / -чик** (profesión: *рабо́тник, перево́дчик*), **-ство** (estado, colectivo: *де́тство, руково́дство*), **-изм** (*капитали́зм*).

**Sufijos adjetivales**: **-н-** (*дома́шний, весе́нний*), **-ск-** (*ру́сский, городско́й*), **-ов- / -ев-** (*берёзовый*), **-лив-** (*счастли́вый*), **-оват-** (atenuación: *белова́тый*).

**Prefijos verbales** que forman perfectivos y matizan: **по-** (un rato: *погуля́ть*), **за-** (inicio: *запе́ть*), **про-** (duración: *прожи́ть год*), **пере-** (rehacer / exceso: *переписа́ть, перее́сть*), **до-** (completar: *дочита́ть*), **недо-** (insuficiente: *недооцени́ть*), **раз-/рас-** (dispersión: *разда́ть*).

**Diminutivos**: *-ик, -чик, -очк-, -еньк-* (*до́мик, ча́шечка, хоро́шенький*), con valor afectivo.
""", ["Deducir el significado por los formantes", "Usar prefijos verbales con matiz"],
            [("переводитель", "перево́дчик", "Sufijo agentivo correcto: -чик."),
             ("Я почитал книгу весь день.", "Я чита́л кни́гу весь день. / Я почита́л немно́го.", "по- = un rato, no una duración larga."),
             ("недоценить", "недооцени́ть", "Prefijo недо- + оцени́ть.")],
            [("Он дочитал книгу до конца.", "Terminó de leer el libro hasta el final."), ("Давай немного погуляем.", "Vamos a pasear un rato.")],
            related=ids(L, "переводчик", "писатель", "решение", "сложность"),
            exams=["TORFL III: léxico"], refs=["Тихонов, Словообразовательный словарь русского языка", f"{RG80}, §§ 200-600"]),

        topic("ru", "colloquial-register", "Registro coloquial", "C1", """
El ruso hablado espontáneo difiere notablemente del escrito:

- **Reducción fonética**: *сейча́с* [ɕːas], *здра́вствуйте* [ˈzdrastʲɪ], *ты́сяча* [ˈtɨɕːə], *что* [ʂto] / [ʂə].
- **Vocativo truncado**: *Ма́м! Са́ш! Тань!* (de ма́ма, Са́ша, Та́ня).
- **Elipsis**: *Я в магази́н.* (me voy a la tienda), *Ты куда́?*
- **Partículas y muletillas**: *ну, вот, как бы, ти́па, коро́че, зна́чит, слу́шай*.
- **Sufijos expresivos**: *-ух-, -ищ-, -к-* (*мужи́к, руча́ища, ко́мпик*).
- **Préstamos y argot juvenil**: *клёво, кру́то, прико́льно, ле́нь*.

Un hablante C1 **entiende** este registro y sabe **cuándo no usarlo** (entrevistas, escritos, desconocidos de más edad).
""", ["Reconocer rasgos del ruso hablado", "Adecuar el registro"],
            [("Здрасте, господин директор!", "Здра́вствуйте, господи́н дире́ктор!", "En situación formal, la forma plena."),
             ("Типа, я пришёл… (en un examen oral)", "Я пришёл…", "Evitar muletillas en registro formal."),
             ("Мама! (llamada afectuosa en casa)", "Мам!", "El vocativo truncado es natural en familia.")],
            [("Ты куда? — Я в магазин.", "¿Adónde vas? — A la tienda."), ("Мам, ты где?", "Mamá, ¿dónde estás?")],
            related=ids(L, "круто", "прикольно"), exams=["TORFL III: comprensión oral"], refs=["Земская, Русская разговорная речь (1987)"]),

        topic("ru", "aspect-imperative-polite", "Aspecto, cortesía y pragmática", "C1", """
La elección del aspecto tiene **consecuencias pragmáticas** que un hablante C1 debe dominar:

- **Imperativo imperfectivo** en invitaciones esperadas: *Проходи́те, раздева́йтесь, сади́тесь!* (pasen, quítense el abrigo, siéntense) es cortés; el perfectivo *Сади́тесь* vs *Ся́дьте* suena a orden.
- **Imperativo perfectivo** atenuado con *пожа́луйста, -ка, будьте добры́*: *Переда́йте, пожа́луйста, соль.*
- **Preguntas con не + perfectivo** como petición cortés: *Вы не ска́жете, кото́рый час?* (¿me podría decir…?), *Вы не подска́жете, где метро́?*
- **Infinitivo + не** como advertencia: *Не опозда́ть бы!* (¡ojalá no lleguemos tarde!).
- **Infinitivo imperfectivo tras не на́до** = no hace falta / no lo hagas: *Не на́до звони́ть.*
""", ["Usar el aspecto para la cortesía", "Formular peticiones indirectas"],
            [("Скажите, который час? (a un desconocido, algo seco)", "Вы не ска́жете, кото́рый час?", "Petición indirecta: не + perfectivo."),
             ("Сядьте! (a un invitado)", "Сади́тесь, пожа́луйста!", "Invitación: imperfectivo."),
             ("Не надо позвонить.", "Не на́до звони́ть.", "Tras не на́до: imperfectivo.")],
            [("Вы не подскажете, где метро?", "¿Podría indicarme dónde está el metro?"), ("Проходите, садитесь!", "¡Pasen, siéntense!")],
            related=ids(L, "подсказать", "садиться", "проходить"),
            exams=["TORFL III: interacción"], refs=["Формановская, Речевой этикет и культура общения (1989)", "Рассудова, Употребление видов глагола"], difficulty=True),

        topic("ru", "complex-syntax", "Sintaxis compleja: oraciones con correlativos y construcciones libres", "C1", """
En C1 se espera dominio de estructuras sintácticas complejas:

- **Oraciones concesivas generalizadoras** con **ни**: *Что бы он ни говори́л, я ему́ не ве́рю.* (diga lo que diga). *Как бы ты ни стара́лся…* (por mucho que te esfuerces). Ojo: **ни**, no не.
- **Condicionales con imperativo**: *Приди́ он во́время, ничего́ бы не случи́лось.* (si hubiera llegado a tiempo…), propio del registro literario.
- **Construcciones de infinitivo**: *Быть беде́!* (¡habrá problemas!), *Не вида́ть тебе́ э́того!*
- **Comparativas**: *чем…, тем…* (cuanto más…, más): *Чем бо́льше чита́ешь, тем бо́льше зна́ешь.*
- **Inversión en narración**: *Прихо́дит он домо́й и ви́дит…* (presente narrativo con verbo inicial).
""", ["Usar concesivas con ни", "Construir чем… тем…", "Reconocer condicionales con imperativo"],
            [("Что бы он не говорил…", "Что бы он ни говори́л…", "Concesiva generalizadora: ни."),
             ("Чем больше читаешь, больше знаешь.", "Чем бо́льше чита́ешь, тем бо́льше зна́ешь.", "Correlativo obligatorio тем."),
             ("Куда он не пойдёт…", "Куда́ он ни пойдёт…", "Concesiva: ни.")],
            [("Что бы ни случилось, я буду рядом.", "Pase lo que pase, estaré a tu lado."), ("Чем раньше, тем лучше.", "Cuanto antes, mejor.")],
            related=ids(L, "чем", "тем"), exams=["TORFL III"], refs=[ROZ, f"{RG80}, §§ 2900-3000"], difficulty=True),
    ]
    G = B1 + B2 + C1
    return G, T, []
