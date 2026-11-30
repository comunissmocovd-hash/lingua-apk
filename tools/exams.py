"""Fase 7: datos de los exámenes oficiales (DELF/DALF, TORFL/ТРКИ, Certificado de Griego) y su relación con la app.

Cada cifra procede de las fuentes citadas en `sources` (consultadas el 1-12-2026). Lo que no se ha podido confirmar
se marca expresamente como [PENDIENTE DE VERIFICACIÓN] en lugar de inventarlo.
"""

P = "[PENDIENTE DE VERIFICACIÓN]"

BO = "https://www.education.gouv.fr/bo/BoAnnexes/2005/29/DELF_DALF.pdf"
REG = "https://cache.media.education.gouv.fr/file/31/55/2/DELF-DALF_reglement-epreuve_101552.pdf"
WIKI_DELF = "https://en.wikipedia.org/wiki/Dipl%C3%B4me_d%27%C3%A9tudes_en_langue_fran%C3%A7aise"
CAREL = "https://www.carel.org/en/?p=5712"
FEI_EVOL = "https://france-education-international.fr/document/kit-evolutions-dd"
SORB_C1 = "https://q-lettres.dsi.sorbonne-universite.fr/sites/default/files/media/2021-02/descriptif_DALF_C1.pdf"
FEI_C1 = "https://france-education-international.fr/en/article/dalf-c1?langue=en"

KEG = "https://www.greek-language.gr/certification/node/16.html"
KEG_PASS = "https://www.greek-language.gr/certification/node/110.html"
KEG_TERMS = "https://www.greek-language.gr/certification/application/terms.html"
KEG_PDF = "https://www.greek-language.gr/certification/sites/greeklanguage.gr.certification/files/"

MSU_LM = "https://istina.msu.ru/download/88369290/1fVL5l:ri6RnmQDvKaGuhLgabqLhmOj03Q/"
TEU_REQ = "https://is.muni.cz/el/ped/jaro2017/RJ2MK_DIS4/___________.docx"
TRKI1 = "https://dicam.unime.it/sites/dip12/files/2022-11/TRKI-1_0.pdf"
HSE = "https://preparatory.hse.ru/torfl/"
TBU_STRUCT = "https://balletacademy.ru/upload/main/docs/%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D1%8B%D0%B9%20%D1%83%D1%80%D0%BE%D0%B2%D0%B5%D0%BD%D1%8C.pdf"
TRKI_LEVELS = "https://old.bgpu.ru/testing/levels.pdf"
TRKI_66 = "https://ivgpu.com/images/photos/ob-universitete/instituty-fakultety-kafedry/iuiop/tsmlo/lingvisticheskie-kursy-uslugi/urov.pdf"
HERZEN_B2 = "https://www.herzen.spb.ru/upload/medialibrary/329/blyd1fxnx36jrw0jm20a2bymyd5bc7rs/TRKI2.pdf"
CHEL = "https://cro.chel-edu.ru/innovatika/sovremennyy-rebenok-kakoy-on/baza.pdf"


def S(name, skill, duration, points, notes=""):
    return {"name": name, "skill": skill, "duration": duration, "points": points, "notes": notes}


DELF_PASS = "Nota total sobre 100; aprobado con 50/100 y un mínimo de 5/25 en cada una de las cuatro pruebas (una nota inferior a 5 es eliminatoria)."

EXAMS = [
    # ------------------------------------------------------------------ francés
    {"id": "fr:delf-a1", "lang": "fr", "cefr": "A1", "name": "DELF A1", "org": "France Éducation international (Ministerio de Educación francés)",
     "summary": "Diploma oficial francés de validez indefinida. Comprueba que puedes desenvolverte en situaciones muy sencillas y previsibles.",
     "sections": [S("Compréhension de l'oral", "listening", "20 min", "/25", "Grabaciones breves de la vida diaria; preguntas de opción múltiple en el formato actual."),
                  S("Compréhension des écrits", "reading", "30 min", "/25"),
                  S("Production écrite", "writing", "30 min", "/25", "Rellenar una ficha y escribir un mensaje breve (unas 40 palabras)."),
                  S("Production orale", "speaking", "5–7 min (10 min de preparación)", "/25", "Entrevista dirigida, intercambio de información y diálogo simulado.")],
     "written_total": "1 h 20 (pruebas colectivas)", "pass_rule": DELF_PASS, "lexical_minimum": None,
     "sources": [BO, REG, WIKI_DELF, CAREL]},
    {"id": "fr:delf-a2", "lang": "fr", "cefr": "A2", "name": "DELF A2", "org": "France Éducation international",
     "summary": "Uso básico en situaciones cotidianas: presentarse, hablar de la rutina, pedir y dar información sencilla.",
     "sections": [S("Compréhension de l'oral", "listening", "25 min", "/25"), S("Compréhension des écrits", "reading", "30 min", "/25"),
                  S("Production écrite", "writing", "45 min", "/25", "Textos breves (60–80 palabras)."),
                  S("Production orale", "speaking", "6–8 min (10 min de preparación)", "/25", "Entrevista dirigida, monólogo y ejercicio en interacción.")],
     "written_total": "1 h 40", "pass_rule": DELF_PASS, "lexical_minimum": None, "sources": [REG, WIKI_DELF, CAREL]},
    {"id": "fr:delf-b1", "lang": "fr", "cefr": "B1", "name": "DELF B1", "org": "France Éducation international",
     "summary": "Usuario independiente: puedes contar experiencias, dar tu opinión y desenvolverte en la mayoría de situaciones de viaje.",
     "sections": [S("Compréhension de l'oral", "listening", "25 min", "/25"),
                  S("Compréhension des écrits", "reading", "45 min", "/25", "Ampliada de 35 a 45 min en la reforma de 2020."),
                  S("Production écrite", "writing", "45 min", "/25", "Texto de 160–180 palabras."),
                  S("Production orale", "speaking", "15 min (10 min de preparación)", "/25", "Entrevista dirigida, ejercicio en interacción y expresión de un punto de vista.")],
     "written_total": "1 h 55", "pass_rule": DELF_PASS, "lexical_minimum": None, "sources": [FEI_EVOL, WIKI_DELF, CAREL]},
    {"id": "fr:delf-b2", "lang": "fr", "cefr": "B2", "name": "DELF B2", "org": "France Éducation international",
     "summary": "Argumentar, defender una opinión y entender textos de actualidad con matices.",
     "sections": [S("Compréhension de l'oral", "listening", "30 min", "/25"), S("Compréhension des écrits", "reading", "1 h", "/25"),
                  S("Production écrite", "writing", "1 h", "/25", "Un texto argumentativo de al menos 250 palabras."),
                  S("Production orale", "speaking", "20 min (30 min de preparación)", "/25", "")],
     "written_total": "2 h 30", "pass_rule": DELF_PASS, "lexical_minimum": None, "sources": [BO, WIKI_DELF, CAREL]},
    {"id": "fr:dalf-c1", "lang": "fr", "cefr": "C1", "name": "DALF C1", "org": "France Éducation international",
     "summary": "Usuario experimentado: textos largos y complejos, síntesis de documentos y argumentación estructurada en dos ámbitos a elegir (letras y ciencias humanas o ciencias).",
     "sections": [S("Compréhension de l'oral", "listening", "unos 40 min", "/25", "Un documento largo y varios breves (una sola escucha para los breves)."),
                  S("Compréhension des écrits", "reading", "50 min", "/25", ""),
                  S("Production écrite", "writing", "2 h 30", "/25", "Síntesis de varios documentos (220–240 palabras) y ensayo argumentado (≥ 250 palabras)."),
                  S("Production orale", "speaking", "30 min (1 h de preparación)", "/25", "Monólogo seguido de un ejercicio en interacción.")],
     "written_total": "4 h", "pass_rule": DELF_PASS, "lexical_minimum": None, "sources": [SORB_C1, FEI_C1, CAREL]},

    # ------------------------------------------------------------------ ruso
    *[{"id": f"ru:{lid}", "lang": "ru", "cefr": cefr, "name": name, "org": "Sistema estatal ruso de certificación (ТРКИ / TORFL), centros autorizados",
       "summary": summ,
       "sections": [S("Лексика. Грамматика", "grammar", d[0], pts[0], "Vocabulario y gramática en ítems de elección; es la prueba en la que más ayuda esta app."),
                    S("Чтение", "reading", d[1], pts[1]), S("Аудирование", "listening", d[2], pts[2]),
                    S("Письмо", "writing", d[3], pts[3]), S("Говорение", "speaking", d[4], pts[4])],
       "written_total": tot,
       "pass_rule": "Cinco subtests. Se aprueba con al menos el 66 % en cada uno; según el reglamento publicado de ТРКИ-1 y ТРКИ-2, también es satisfactorio obtener al menos el 60 % en uno solo de ellos. "
                    "Si se suspende un subtest, puede repetirse por separado (se entrega una «справка» mientras tanto).",
       "lexical_minimum": lm, "sources": srcs}
      for lid, cefr, name, summ, d, pts, tot, lm, srcs in [
          ("teu", "A1", "ТЭУ · Элементарный уровень (TORFL A1)", "Necesidades comunicativas elementales en situaciones cotidianas muy limitadas.",
           [P] * 5, [P] * 5, P, "780 unidades léxicas", [TEU_REQ, MSU_LM, TRKI_66]),
          ("tbu", "A2", "ТБУ · Базовый уровень (TORFL A2)", "Comunicación básica en situaciones cotidianas y socioculturales.",
           [P] * 5, [P] * 5, P, "1300 unidades léxicas", [MSU_LM, CHEL, TBU_STRUCT, TRKI_66]),
          ("trki-1", "B1", "ТРКИ-1 · Первый сертификационный уровень (TORFL B1)", "Nivel umbral: comunicación en las situaciones habituales de la vida diaria, el estudio y el trabajo.",
           ["60 min", "50 min", "35 min", "60 min", "60 min"], ["165", "140", "120", "80", "170"],
           "≈ 3 h 25 (subtests escritos) + expresión oral; total 675 puntos", "2300 unidades léxicas", [TRKI1, MSU_LM, CHEL, TRKI_66]),
          ("trki-2", "B2", "ТРКИ-2 · Второй сертификационный уровень (TORFL B2)", "Comunicación en todos los ámbitos y en temas profesionales generales.",
           ["90 min", "60 min", "35 min", "55 min", "45 min"], ["150", "150", "150", "65", "145"],
           "≈ 4 h (subtests escritos) + expresión oral; total 660 puntos",
           "algo más de 5000 unidades léxicas (según la edición, ≈ 5100)", [HERZEN_B2, MSU_LM, CHEL, HSE]),
          ("trki-3", "C1", "ТРКИ-3 · Третий сертификационный уровень (TORFL C1)", "Dominio amplio, incluidos textos profesionales y de prensa complejos.",
           [P] * 5, [P] * 5, P, "≈ 11000 unidades léxicas (léxico mínimo en preparación según MGU)", [MSU_LM, TRKI_LEVELS, TRKI_66]),
      ]],

    # ------------------------------------------------------------------ griego
    *[{"id": f"el:{lid}", "lang": "el", "cefr": cefr, "name": name, "org": "Κέντρο Ελληνικής Γλώσσας (Centro de Lengua Griega, Ministerio de Educación griego)",
       "summary": summ, "sections": secs, "written_total": tot,
       "pass_rule": "Hay que aprobar todas las destrezas obteniendo al menos el 60 % de los puntos de cada una; si se suspende una sola, se suspende el examen. "
                    "El certificado no muestra la nota, sino una calificación: «Καλώς», «Λίαν καλώς» o «Άριστα».",
       "lexical_minimum": None, "sources": [KEG, KEG_PASS, KEG_TERMS, KEG_PDF + pdf]}
      for lid, cefr, name, summ, secs, tot, pdf in [
          ("cert-a1", "A1", "Πιστοποίηση Ελληνομάθειας · Α1 (Στοιχειώδης γνώση)", "Expresiones cotidianas y frases muy básicas (versión para adolescentes y adultos).",
           [S("Κατανόηση γραπτού λόγου", "reading", "30 min", "25", "4 tareas"), S("Κατανόηση προφορικού λόγου", "listening", "25 min", "25", "4 tareas"),
            S("Παραγωγή γραπτού λόγου", "writing", "40 min", "25", "2 partes (12 + 13 puntos)"),
            S("Παραγωγή προφορικού λόγου", "speaking", "10–12 min por pareja", "25", "3 partes")], "1 h 35", "a1.pdf"),
          ("cert-a2", "A2", "Πιστοποίηση Ελληνομάθειας · Α2 (Βασική γνώση)", "Comunicación en situaciones cotidianas y de rutina, oral y escrita, formal o informal.",
           [S("Κατανόηση γραπτού λόγου", "reading", "30 min", "25", "4 tareas"), S("Κατανόηση προφορικού λόγου", "listening", "25 min", "25", "4 tareas"),
            S("Παραγωγή γραπτού λόγου", "writing", "45 min", "25", "2 partes"),
            S("Παραγωγή προφορικού λόγου", "speaking", "12 min por pareja", "25", "3 partes")], "1 h 40", "a2_0.pdf"),
          ("cert-b1", "B1", "Πιστοποίηση Ελληνομάθειας · Β1 (Μέτρια γνώση)", "Usuario independiente: textos claros sobre temas conocidos, relatos y opiniones sencillas.",
           [S("Κατανόηση γραπτού λόγου", "reading", "40 min", "25", "4 tareas"), S("Κατανόηση προφορικού λόγου", "listening", "25 min", "25", "2 tareas (12 + 13)"),
            S("Παραγωγή γραπτού λόγου", "writing", "55 min", "25", "2 partes (12 + 13)"),
            S("Παραγωγή προφορικού λόγου", "speaking", "12 min por pareja", "25", "3 partes, sin tiempo de preparación")], "2 h", "b1_0.pdf"),
          ("cert-b2", "B2", "Πιστοποίηση Ελληνομάθειας · Β2 (Καλή γνώση)", "Textos complejos sobre temas concretos y abstractos; argumentación. Añade la prueba de uso de la lengua.",
           [S("Κατανόηση γραπτού λόγου", "reading", "45 min", "20", "3 tareas"),
            S("Χρήση γλώσσας", "grammar", "30 min", "20", "3 tareas: gramática y vocabulario en contexto"),
            S("Κατανόηση προφορικού λόγου", "listening", "30 min", "20", "2 tareas"),
            S("Παραγωγή γραπτού λόγου", "writing", "85 min", "20", "2 partes"),
            S("Παραγωγή προφορικού λόγου", "speaking", "15 min por pareja", "20", "3 partes")], "3 h 10", "b2.pdf"),
          ("cert-c1", "C1", "Πιστοποίηση Ελληνομάθειας · Γ1 (Πολύ καλή γνώση)", "Textos largos y exigentes, registro formal y académico, uso flexible y eficaz de la lengua.",
           [S("Κατανόηση γραπτού λόγου", "reading", "55 min", "20", "4 tareas"),
            S("Χρήση γλώσσας", "grammar", "30 min", "20", "4 tareas"),
            S("Κατανόηση προφορικού λόγου", "listening", "40 min", "20", "2 tareas"),
            S("Παραγωγή γραπτού λόγου", "writing", "100 min", "20", "2 partes"),
            S("Παραγωγή προφορικού λόγου", "speaking", "20 min por pareja", "20", "3 partes")], "3 h 45", "g1.pdf"),
      ]],
]

# Qué parte de cada prueba entrena la app (texto común por destreza)
SKILL_HELP = {
    "grammar": "Gramática de este nivel (temas y «¿Correcto o incorrecto?»), formas y conjugación, y vocabulario en contexto.",
    "reading": "Vocabulario por frecuencia hasta este nivel, expresiones y colocaciones, conectores del discurso.",
    "listening": "«Escucha y elige» con la voz del sistema y lectura en voz alta de ejemplos; complétalo con audio auténtico.",
    "writing": "Conectores, registro, ortografía y concordancias (temas de dificultades prevalentes). La app no corrige textos libres.",
    "speaking": "Expresiones, colocaciones y fórmulas de cortesía. La app no evalúa la expresión oral.",
}


def status(e):
    txt = repr(e)
    return "pending" if P in txt else ("verified" if len(e["sources"]) >= 2 else "single_source")
