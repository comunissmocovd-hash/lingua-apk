from gram_common import *

EXTRA = ["grammar_ru_a", "grammar_ru_bc", "grammar_ru_f7"]  # módulos de la fase 4, por nivel

C = ["Singular", "Plural"]
CASES = [("Nominativo", "NOM"), ("Genitivo", "GEN"), ("Dativo", "DAT"), ("Acusativo", "ACC"), ("Instrumental", "INS"), ("Preposicional", "ESS")]
NROWS = [(l, [["N", t, "SG"], ["N", t, "PL"]]) for l, t in CASES]


def build(L):
    T = []
    for lem in ("мать", "дочь", "отец", "брат", "сын", "сестра", "человек", "ребёнок", "друг", "путь", "церковь", "год", "время", "имя"):
        lx = find(L, lem, "noun")
        T.append(table("ru", f"decl-{lem}", f"Declinación de {lx['lemma_accented']}", lx, C, NROWS))
    pairs = []
    for lx in L:
        if lx["pos"] == "verb" and lx.get("aspect") == "ipfv" and lx.get("aspect_partner"):
            pairs.append((lx["lemma_accented"], lx["aspect_partner"], lx["glosses_es"][0]))
    T.append({"id": "ru:table:aspect-pairs", "lang": "ru", "title": "Parejas aspectuales del léxico",
              "columns": ["Perfectivo", "Significado"], "rows": [{"label": a, "cells": [b, c]} for a, b, c in pairs],
              "note": "Parejas según OpenRussian. Algunas parejas no son biunívocas (p. ej. говорить → сказать / поговорить).",
              "provenance": {"status": "single_source", "sources": ["openrussian"], "checks": ["tomado del campo «partner» de OpenRussian"]}})
    G = [
        topic("ru", "kinship-irregular", "Sustantivos irregulares de parentesco: мать, дочь, отец, брат, сын", "A2",
              """
Varios sustantivos de parentesco de altísima frecuencia tienen **declinación irregular**, heredada de antiguos temas en consonante:

- **мать** y **дочь** (femeninos en -ь) añaden **-ер-** en todos los casos excepto el nominativo y el acusativo singular: *ма́тери, ма́терью; до́чери, до́черью*. En plural el acento pasa a la terminación desde el genitivo: *матере́й, дочере́й*. El instrumental plural de дочь es **дочерьми́** (матеря́ми / матерьми́ conviven).
- **отец** pierde la vocal **-е-** (vocal móvil) y lleva el acento en la terminación: *отца́, отцу́, отцо́м*.
- **брат** y **сын** forman el plural con **-ья** (colectivo antiguo): *бра́тья, бра́тьев*; *сыновья́, сынове́й*.
- **сестра** hace el genitivo plural **сестёр** (vocal móvil con ё).

Recuerda que los sustantivos **animados** tienen el acusativo plural (y el singular masculino) igual al genitivo: *Я ви́жу бра́тьев.*
""",
              ["Declinar los sustantivos de parentesco irregulares", "Aplicar el acusativo animado", "Situar el acento"],
              [("с ма́тью", "с ма́терью", "мать añade -ер- en los casos oblicuos."),
               ("у до́чи", "у до́чери", "дочь añade -ер- en los casos oblicuos."),
               ("бра́ты", "бра́тья", "Plural irregular en -ья."),
               ("без оте́ца", "без отца́", "Vocal móvil: la е desaparece en los casos oblicuos."),
               ("Я люблю́ мать и сестры́ (acusativo plural)", "Я люблю́ мать и сестёр", "Acusativo animado = genitivo plural.")],
              [("Я ча́сто звоню́ ма́тери.", "Llamo a menudo a mi madre."), ("У меня́ два бра́та.", "Tengo dos hermanos.")],
              tables=[f"ru:table:decl-{w}" for w in ("мать", "дочь", "отец", "брат", "сын", "сестра")],
              related=[find(L, w)["id"] for w in ("мать", "дочь", "отец", "брат", "сын", "сестра")],
              exams=["ТРКИ/TORFL ТБУ (A2): uso de los casos en el ámbito de la familia"],
              refs=["Wade, A Comprehensive Russian Grammar (3.ª ed.), §§ 60-80", "Зализняк, Грамматический словарь русского языка"],
              difficulty=True),
        topic("ru", "aspect", "El aspecto verbal: imperfectivo y perfectivo", "A2",
              """
Casi todos los verbos rusos existen en **pareja aspectual**: un imperfectivo (НСВ) y un perfectivo (СВ). No es un tiempo verbal, sino la manera de presentar la acción.

**Imperfectivo** — la acción como proceso, repetición o hecho general:
- proceso: *Я **чита́л** кни́гу весь ве́чер.*
- repetición: *Я ка́ждый день **покупа́ю** хлеб.*
- hecho sin importar el resultado: *Ты **чита́л** э́ту кни́гу?*

**Perfectivo** — la acción completa, con resultado o como un único suceso:
- resultado: *Я **прочита́л** кни́гу* (la terminé).
- sucesión de acciones: *Он **пришёл**, **сел** и **на́чал** рабо́тать.*

**Consecuencia formal clave:** el perfectivo **no tiene presente**. Sus formas conjugadas expresan **futuro**: *я сде́лаю* = lo haré. El imperfectivo forma el futuro con **бу́ду + infinitivo**: *я бу́ду де́лать*.

Formas de las parejas: prefijo (де́лать → **с**де́лать, чита́ть → **про**чита́ть), sufijo (покупа́ть ↔ купи́ть, отвеча́ть ↔ отве́тить) o raíces distintas (говори́ть ↔ сказа́ть, брать ↔ взять).
""",
              ["Elegir el aspecto en pasado y futuro", "Formar el futuro compuesto e imperfectivo", "Reconocer parejas aspectuales"],
              [("Я бу́ду сде́лать", "Я сде́лаю / Я бу́ду де́лать", "бу́ду solo se combina con infinitivo imperfectivo."),
               ("Я сейча́с сде́лаю уро́ки (= ahora mismo, en curso)", "Я сейча́с де́лаю уро́ки", "El presente en curso exige imperfectivo; сде́лаю es futuro."),
               ("Ка́ждый день я купи́л хлеб", "Ка́ждый день я покупа́л хлеб", "La repetición se expresa con imperfectivo.")],
              [("Вчера́ я весь ве́чер писа́л письмо́ и наконе́ц написа́л его́.", "Ayer estuve toda la tarde escribiendo la carta y por fin la terminé.")],
              tables=["ru:table:aspect-pairs"],
              related=[lx["id"] for lx in L if lx["pos"] == "verb" and lx.get("aspect_partner")][:20],
              exams=["ТРКИ/TORFL ТБУ-ТРКИ-1: uso del aspecto en pasado y futuro"],
              refs=["Wade, A Comprehensive Russian Grammar, cap. 7 (aspecto)", "Русская грамматика (АН СССР, 1980), §§ 1388-1420"],
              difficulty=True),
        topic("ru", "prepositions", "Preposiciones y el caso que rigen", "A2",
              """
En ruso cada preposición exige un caso concreto, y algunas cambian de significado según el caso:

- **в / на**: + *preposicional* = ubicación (где? — в шко́ле, на рабо́те); + *acusativo* = dirección (куда́? — в шко́лу, на рабо́ту).
- **за / под**: + *instrumental* = ubicación (за до́мом); + *acusativo* = dirección (за дом).
- **с**: + *instrumental* = «con» (с дру́гом); + *genitivo* = «desde, de encima» (с рабо́ты).

**в** se usa con espacios cerrados y la mayoría de ciudades y países; **на** con superficies, actos, puntos cardinales y ciertas palabras que hay que memorizar (на рабо́те, на по́чте, на у́лице, на вокза́ле, с Украи́ной ambas preposiciones están en uso y la elección tiene connotaciones políticas).
""",
              ["Elegir el caso tras preposición", "Distinguir ubicación y dirección", "Elegir в o на"],
              [("Я иду́ в шко́ле", "Я иду́ в шко́лу", "Dirección: в + acusativo."),
               ("Я живу́ в Москву́", "Я живу́ в Москве́", "Ubicación: в + preposicional."),
               ("Я на шко́ле", "Я в шко́ле", "шко́ла va con в."),
               ("ко́фе с молоко́", "ко́фе с молоко́м", "с «con» rige instrumental.")],
              [("По́сле рабо́ты я иду́ домо́й.", "Después del trabajo voy a casa.")],
              exams=["ТРКИ/TORFL ТЭУ-ТБУ: expresión de lugar, dirección y tiempo"],
              refs=["Wade, A Comprehensive Russian Grammar, cap. 9 (preposiciones)"]),
    ]
    PR = [prep("ru", p, c, m, ex, n) for p, c, m, ex, n in [
        ("в", "preposicional", "en (ubicación)", [("Я живу́ в Москве́.", "Vivo en Moscú.")], None),
        ("в", "acusativo", "a (dirección); en (días de la semana)", [("Я иду́ в шко́лу.", "Voy a la escuela."), ("в понеде́льник", "el lunes")], None),
        ("на", "preposicional", "en, sobre (ubicación)", [("Кни́га на столе́.", "El libro está sobre la mesa.")], None),
        ("на", "acusativo", "a, hacia (dirección); para (tiempo)", [("Я иду́ на рабо́ту.", "Voy al trabajo.")], None),
        ("о / об / обо", "preposicional", "sobre, acerca de", [("Мы говори́м о фи́льме.", "Hablamos de la película.")], "об ante vocal; обо мне."),
        ("у", "genitivo", "junto a; en casa de; posesión", [("У меня́ есть брат.", "Tengo un hermano.")], None),
        ("из", "genitivo", "de (procedencia de dentro)", [("Я из Испа́нии.", "Soy de España.")], "Pareja de в."),
        ("с", "genitivo", "de, desde (procedencia de superficie)", [("Он пришёл с рабо́ты.", "Llegó del trabajo.")], "Pareja de на."),
        ("с", "instrumental", "con", [("Ко́фе с молоко́м.", "Café con leche.")], None),
        ("без", "genitivo", "sin", [("Чай без cа́хара.".replace("c", "с"), "Té sin azúcar.")], None),
        ("для", "genitivo", "para", [("Э́то для тебя́.", "Esto es para ti.")], None),
        ("до", "genitivo", "hasta; antes de", [("До за́втра!", "¡Hasta mañana!")], None),
        ("по́сле", "genitivo", "después de", [("По́сле рабо́ты.", "Después del trabajo.")], None),
        ("к", "dativo", "hacia; a casa de", [("Я иду́ к врачу́.", "Voy al médico.")], None),
        ("по", "dativo", "por, a lo largo de; según", [("Гуля́ть по го́роду.", "Pasear por la ciudad.")], None),
        ("че́рез", "acusativo", "a través de; dentro de (tiempo)", [("Че́рез час.", "Dentro de una hora.")], None),
        ("за", "instrumental", "detrás de; a por", [("За до́мом.", "Detrás de la casa.")], None),
        ("ме́жду", "instrumental", "entre", [("Ме́жду на́ми.", "Entre nosotros.")], None),
    ]]
    for mod in EXTRA:
        g, t, pr = __import__(mod).build(L)
        G += g; T += t; PR += pr
    return G, T, PR
