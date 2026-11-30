"""Correcciones manuales a OpenRussian, cada una justificada.
SET: (tags) -> forma (con acento). DROP: prefijos de etiquetas que se eliminan. ADD: formas nuevas."""
OVERRIDES = {
    "год": {
        "why": "OpenRussian da el plural arcaico лета́ (solo vivo en gen. pl. лет tras numerales). Plural estándar: го́ды (coloquial года́). Prep. о го́де; locativo в году́.",
        "SET": {("N", "NOM", "PL"): "го́ды, года́", ("N", "DAT", "PL"): "года́м", ("N", "ACC", "PL"): "го́ды, года́",
                ("N", "INS", "PL"): "года́ми", ("N", "ESS", "PL"): "года́х", ("N", "GEN", "PL"): "лет, годо́в",
                ("N", "ESS", "SG"): "го́де"},
        "ADD": [(("N", "LOC", "SG"), "году́")],
    },
    "мясо": {"why": "Sustantivo no contable: el plural (мяса́ 'tipos de carne') es técnico; se omite en la ficha.", "DROP": [("N", "NOM", "PL"), ("N", "GEN", "PL"), ("N", "DAT", "PL"), ("N", "ACC", "PL"), ("N", "INS", "PL"), ("N", "ESS", "PL")]},
    "церковь": {"why": "Limpieza de un artefacto («о церквя́х») en OpenRussian.", "SET": {("N", "ESS", "PL"): "церква́х, церквя́х"}},
    "больной": {"why": "OpenRussian da un comparativo truncado («больн»); больной carece de comparativo sintético de uso.", "DROP": [("ADJ", "CMPR")]},
}
LEMMA_ALIASES = {"деньги": "деньга"}

# Palabras que OpenRussian no recoge o recoge sin acento: acento introducido a mano (fuente única: redacción propia)
MANUAL_ACCENT = {"наш": "наш", "ваш": "ваш", "чем": "чем", "пусть": "пусть", "зачем": "заче́м", "полчаса": "полчаса́",
                 "день рождения": "день рожде́ния", "согласен": "согла́сен", "должен": "до́лжен", "занят": "за́нят", "пять": "пять"}

OVERRIDES.update({
    "ряд": {"why": "OpenRussian da el locativo en la columna del preposicional: prep. о ря́де, loc. в ряду́.",
            "SET": {("N", "ESS", "SG"): "ря́де"}, "ADD": [(("N", "LOC", "SG"), "ряду́")]},
    "аэропорт": {"why": "Preposicional о аэропо́рте y locativo в аэропорту́.",
                 "SET": {("N", "ESS", "SG"): "аэропо́рте"}, "ADD": [(("N", "LOC", "SG"), "аэропорту́")]},
    "пиво": {"why": "No contable: se omite el plural técnico.", "DROP": [("N", c, "PL") for c in ("NOM", "GEN", "DAT", "ACC", "INS", "ESS")]},
    "свет": {"why": "«Luz»: el plural (светы́/све́ты) es raro y técnico; se omite.", "DROP": [("N", c, "PL") for c in ("NOM", "GEN", "DAT", "ACC", "INS", "ESS")]},
    "лето": {"why": "El plural лета́ es arcaico; gen. pl. лет se usa con numerales de años.", "DROP": [("N", c, "PL") for c in ("NOM", "GEN", "DAT", "ACC", "INS", "ESS")]},
    "май": {"why": "Nombre de mes: plural sin uso real.", "DROP": [("N", c, "PL") for c in ("NOM", "GEN", "DAT", "ACC", "INS", "ESS")]},
    "животное": {"why": "Sustantivo animado: el acusativo plural coincide con el genitivo (живо́тных); OpenRussian daba la forma inanimada.",
                 "SET": {("N", "ACC", "PL"): "живо́тных"}},
    "каникулы": {"why": "Errata de OpenRussian en el instrumental: кани́кулами.", "SET": {("N", "INS", "PL"): "кани́кулами"}},
    "класть": {"why": "Acento del pasado e imperativo introducidos a mano (faltaban en OpenRussian).",
               "SET": {("V", "PST", "FEM", "SG"): "кла́ла", ("V", "PST", "NEUT", "SG"): "кла́ло", ("V", "PST", "PL"): "кла́ли", ("V", "IMP", "2", "PL"): "клади́те"}},
    "некоторый": {"why": "Acento añadido (faltaba en OpenRussian).", "SET": {("ADJ", "ESS", "NEUT", "SG"): "не́котором"}},
    "мороженое": {"why": "OpenRussian sin acento y con errata (мороженомм); corregido: моро́женое.",
                  "SET": {("N", "NOM", "SG"): "моро́женое", ("N", "GEN", "SG"): "моро́женого", ("N", "DAT", "SG"): "моро́женому",
                          ("N", "ACC", "SG"): "моро́женое", ("N", "INS", "SG"): "моро́женым", ("N", "ESS", "SG"): "моро́женом"},
                  "DROP": [("N", c, "PL") for c in ("NOM", "GEN", "DAT", "ACC", "INS", "ESS")]},
    "выходные": {"why": "Acento añadido (OpenRussian no lo marca): выходны́е.",
                 "SET": {("N", "NOM", "PL"): "выходны́е", ("N", "GEN", "PL"): "выходны́х", ("N", "DAT", "PL"): "выходны́м",
                         ("N", "ACC", "PL"): "выходны́е", ("N", "INS", "PL"): "выходны́ми", ("N", "ESS", "PL"): "выходны́х"}},
})  # OpenCorpora lematiza el pluralia tantum como «деньга»

MANUAL_ACCENT.update({"установить": "установи́ть", "значит": "зна́чит", "несмотря на": "несмотря́ на", "одиннадцать": "оди́ннадцать",
    "пятнадцать": "пятна́дцать", "тридцать": "три́дцать", "двести": "две́сти", "куда-нибудь": "куда́-нибудь", "тот же": "тот же",
    "сейчас же": "сейча́с же", "кроме того": "кро́ме того́", "так как": "так как", "пока не": "пока́ не", "как будто": "как бу́дто",
    "то есть": "то есть"})
OVERRIDES.update({
    "участок": {"why": "Inanimado: el acusativo coincide con el nominativo (уча́сток, уча́стки).",
                "SET": {("N", "ACC", "SG"): "уча́сток", ("N", "ACC", "PL"): "уча́стки"}},
    "жарить": {"why": "Imperativo plural жа́рьте (OpenRussian da жа́рите).", "SET": {("V", "IMP", "2", "PL"): "жа́рьте"}},
    "двигаться": {"why": "Imperativo estándar дви́гайся, дви́гайтесь.", "SET": {("V", "IMP", "2", "SG"): "дви́гайся", ("V", "IMP", "2", "PL"): "дви́гайтесь"}},
    "груша": {"why": "Ortografía: tras ш se escribe и (гру́ши).", "SET": {("N", "GEN", "SG"): "гру́ши"}},
    "таможня": {"why": "Genitivo plural тамо́жен (OpenCorpora).", "SET": {("N", "GEN", "PL"): "тамо́жен"}},
    "тень": {"why": "Inanimado: acusativo plural те́ни.", "SET": {("N", "ACC", "PL"): "те́ни"}},
    "глухой": {"why": "Acento del comparativo (глу́ше) añadido.", "SET": {("ADJ", "CMPR"): "глу́ше"}},
})
OVERRIDES.update({"серьга": {"why": "Artefacto en OpenRussian («серёг=>»); genitivo plural серёг.", "SET": {("N", "GEN", "PL"): "серёг"}}})
OVERRIDES.update({
    "пруд": {"why": "Preposicional о пру́де y locativo в пруду́ (OpenRussian los mezcla).",
             "SET": {("N", "ESS", "SG"): "пру́де"}, "ADD": [(("N", "LOC", "SG"), "пруду́")]},
    "мечта": {"why": "Genitivo plural sin uso normativo (OpenRussian da мечта́ний, que es de мечта́ние); se omite.", "DROP": [("N", "GEN", "PL")]},
})
_PL = [("N", c, "PL") for c in ("NOM", "GEN", "DAT", "ACC", "INS", "ESS")]
OVERRIDES.update({
    "выдержать": {"why": "Imperativo estándar вы́держи, вы́держите.", "SET": {("V", "IMP", "2", "SG"): "вы́держи", ("V", "IMP", "2", "PL"): "вы́держите"}},
    "мелкий": {"why": "Acento del comparativo añadido (ме́льче).", "SET": {("ADJ", "CMPR"): "ме́льче"}},
    "пол": {"why": "Preposicional о по́ле y locativo на полу́.", "SET": {("N", "ESS", "SG"): "по́ле"}, "ADD": [(("N", "LOC", "SG"), "полу́")]},
    "тайга": {"why": "Sin plural de uso.", "DROP": _PL},
    "насекомое": {"why": "Neutro animado: el acusativo singular coincide con el nominativo (насеко́мое).", "SET": {("N", "ACC", "SG"): "насеко́мое"}},
    "сирень": {"why": "Inanimado: acusativo plural сире́ни.", "SET": {("N", "ACC", "PL"): "сире́ни"}},
    "ничья": {"why": "Plural sin uso habitual; se omite.", "DROP": _PL},
    "лыжник": {"why": "Animado: acusativo = genitivo (лы́жника, лы́жников).", "SET": {("N", "ACC", "SG"): "лы́жника", ("N", "ACC", "PL"): "лы́жников"}},
})
MANUAL_ACCENT.update({"голубь": "го́лубь"})
OVERRIDES.update({"промокнуть": {"why": "Errata en OpenRussian: futuro 2.ª sg. промо́кнешь.", "SET": {("V", "FUT", "2", "SG"): "промо́кнешь"}}})
MANUAL_ACCENT.update({"издалека": "издалека́"})
OVERRIDES.update({
    "подружка": {"why": "Animado: acusativo plural = genitivo (подру́жек).", "SET": {("N", "ACC", "PL"): "подру́жек"}},
    "невестка": {"why": "Animado: acusativo plural = genitivo (неве́сток).", "SET": {("N", "ACC", "PL"): "неве́сток"}},
    "компьютерный": {"why": "Errata en OpenRussian: instrumental компью́терным.", "SET": {("ADJ", "INS", "MASC", "SG"): "компью́терным", ("ADJ", "INS", "NEUT", "SG"): "компью́терным"}},
})
OVERRIDES.update({
    "отражать": {"why": "Errata en OpenRussian (отража́тл): pasado отража́л, -а, -о, -и.",
                 "SET": {("V", "PST", "MASC", "SG"): "отража́л", ("V", "PST", "FEM", "SG"): "отража́ла", ("V", "PST", "NEUT", "SG"): "отража́ло", ("V", "PST", "PL"): "отража́ли"}},
    "взвешенный": {"why": "Errata en OpenRussian (взве́шеннюу): acusativo femenino взве́шенную.", "SET": {("ADJ", "ACC", "FEM", "SG"): "взве́шенную"}},
})
OVERRIDES.update({"подрядчик": {"why": "Animado: acusativo = genitivo (подря́дчика, подря́дчиков).", "SET": {("N", "ACC", "SG"): "подря́дчика", ("N", "ACC", "PL"): "подря́дчиков"}}})
OVERRIDES.update({"мастерство": {"why": "Sin plural de uso.", "DROP": _PL}})
MANUAL_ACCENT.update({"досконально": "доскона́льно", "закономерно": "закономе́рно"})
# Bloque 5
OVERRIDES.update({
    **{w: {"why": "Sin plural de uso en el sentido recogido (punto cardinal, concepto abstracto).", "DROP": _PL} for w in ("север", "юг", "добро", "рай")},
    "порт": {"why": "Preposicional о по́рте y locativo в порту́.", "SET": {("N", "ESS", "SG"): "по́рте"}, "ADD": [(("N", "LOC", "SG"), "порту́")]},
    "любитель": {"why": "Plural con acento en la raíz (люби́тели); animado: acusativo = genitivo.", "SET": {("N", "NOM", "PL"): "люби́тели", ("N", "ACC", "PL"): "люби́телей"}},
    "запуск": {"why": "Plural regular con acento en la raíz (запу́ски).", "SET": {("N", "NOM", "PL"): "запу́ски", ("N", "ACC", "PL"): "запу́ски"}},
    "разработчик": {"why": "Animado: acusativo = genitivo.", "SET": {("N", "ACC", "SG"): "разрабо́тчика", ("N", "ACC", "PL"): "разрабо́тчиков"}},
})
MANUAL_ACCENT.update({"производиться": "производи́ться", "планироваться": "плани́роваться"})
OVERRIDES.update({"задний": {"why": "Adjetivo relacional sin comparativo de uso.", "DROP": [("ADJ", "CMPR")]}})
