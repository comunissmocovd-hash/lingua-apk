package com.lingua.app.data

/** Describe cómo disponer las formas de una palabra en tablas, según idioma y categoría. */
data class ParadigmSection(val title: String, val columns: List<String>, val rows: List<Pair<String, List<Set<String>>>>)

object Paradigms {
    private fun t(vararg tags: String) = tags.toSet()
    private val persons = listOf("1.ª sg." to ("1" to "SG"), "2.ª sg." to ("2" to "SG"), "3.ª sg." to ("3" to "SG"),
        "1.ª pl." to ("1" to "PL"), "2.ª pl." to ("2" to "PL"), "3.ª pl." to ("3" to "PL"))
    private val frPron = listOf("je", "tu", "il/elle", "nous", "vous", "ils/elles")

    fun sections(lang: Lang, pos: String): List<ParadigmSection> = when (lang) {
        Lang.EL -> greek(pos)
        Lang.RU -> russian(pos)
        Lang.FR -> french(pos)
    }

    private fun greek(pos: String): List<ParadigmSection> {
        val cases = listOf("Nominativo" to "NOM", "Genitivo" to "GEN", "Acusativo" to "ACC", "Vocativo" to "VOC")
        return when (pos) {
            "noun" -> listOf(ParadigmSection("Declinación", listOf("Singular", "Plural"),
                cases.map { (l, c) -> l to listOf(t("N", c, "SG"), t("N", c, "PL")) }))
            "adj" -> listOf("SG" to "Singular", "PL" to "Plural").map { (n, nl) ->
                ParadigmSection(nl, listOf("Masculino", "Femenino", "Neutro"),
                    cases.map { (l, c) -> l to listOf("MASC", "FEM", "NEUT").map { g -> t("ADJ", c, n, g) } })
            }
            "verb" -> {
                fun tense(title: String, base: Array<String>) = ParadigmSection(title, listOf(""),
                    persons.map { (l, pn) -> l to listOf(t(*base, pn.first, pn.second)) })
                listOf(
                    tense("Presente", arrayOf("V", "IND", "PRS", "IPFV", "ACT")),
                    tense("Imperfecto (pasado continuo)", arrayOf("V", "IND", "PST", "IPFV", "ACT")),
                    tense("Aoristo (pasado puntual)", arrayOf("V", "IND", "PST", "PFV", "ACT")),
                    tense("Subjuntivo perfectivo (να / θα …)", arrayOf("V", "SBJV", "NPST", "PFV", "ACT")),
                    ParadigmSection("Imperativo", listOf("Continuo", "Puntual"), listOf(
                        "2.ª sg." to listOf(t("V", "IMP", "IPFV", "ACT", "2", "SG"), t("V", "IMP", "PFV", "ACT", "2", "SG")),
                        "2.ª pl." to listOf(t("V", "IMP", "IPFV", "ACT", "2", "PL"), t("V", "IMP", "PFV", "ACT", "2", "PL")))),
                    ParadigmSection("Formas no personales", listOf(""), listOf(
                        "Gerundio" to listOf(t("V.CVB", "PRS", "ACT")),
                        "Infinitivo (έχω …)" to listOf(t("V.INF", "PFV", "ACT")),
                        "Participio pasivo" to listOf(t("V.PTCP", "PASS", "PRF")))),
                    tense("Voz pasiva · presente", arrayOf("V", "IND", "PRS", "IPFV", "PASS")),
                    tense("Voz pasiva · imperfecto", arrayOf("V", "IND", "PST", "IPFV", "PASS")),
                    tense("Voz pasiva · aoristo", arrayOf("V", "IND", "PST", "PFV", "PASS")),
                    tense("Voz pasiva · subjuntivo perfectivo", arrayOf("V", "SBJV", "NPST", "PFV", "PASS")),
                    ParadigmSection("Voz pasiva · imperativo e infinitivo", listOf(""), listOf(
                        "Imperativo 2.ª sg." to listOf(t("V", "IMP", "PFV", "PASS", "2", "SG")),
                        "Imperativo 2.ª pl." to listOf(t("V", "IMP", "PFV", "PASS", "2", "PL")),
                        "Infinitivo (έχω …)" to listOf(t("V.INF", "PFV", "PASS")))),
                )
            }
            else -> emptyList()
        }
    }

    private fun russian(pos: String): List<ParadigmSection> {
        val cases = listOf("Nominativo" to "NOM", "Genitivo" to "GEN", "Dativo" to "DAT", "Acusativo" to "ACC",
            "Instrumental" to "INS", "Preposicional" to "ESS", "Locativo (в/на …)" to "LOC")
        return when (pos) {
            "noun" -> listOf(ParadigmSection("Declinación", listOf("Singular", "Plural"),
                cases.map { (l, c) -> l to listOf(t("N", c, "SG"), t("N", c, "PL")) }))
            "adj" -> listOf(
                ParadigmSection("Forma larga", listOf("Masc.", "Fem.", "Neutro", "Plural"),
                    cases.dropLast(1).map { (l, c) -> l to listOf(t("ADJ", c, "MASC", "SG"), t("ADJ", c, "FEM", "SG"), t("ADJ", c, "NEUT", "SG"), t("ADJ", c, "PL")) }),
                ParadigmSection("Forma corta y comparativo", listOf(""), listOf(
                    "Corta masc." to listOf(t("ADJ", "SHORT", "MASC")), "Corta fem." to listOf(t("ADJ", "SHORT", "FEM")),
                    "Corta neutro" to listOf(t("ADJ", "SHORT", "NEUT")), "Corta plural" to listOf(t("ADJ", "SHORT", "PL")),
                    "Comparativo" to listOf(t("ADJ", "CMPR")))),
            )
            "verb" -> listOf(
                ParadigmSection("Presente / futuro simple", listOf("Presente", "Futuro (perfectivo)"),
                    persons.map { (l, pn) -> l to listOf(t("V", "PRS", pn.first, pn.second), t("V", "FUT", pn.first, pn.second)) }),
                ParadigmSection("Pasado", listOf(""), listOf(
                    "Masculino" to listOf(t("V", "PST", "MASC", "SG")), "Femenino" to listOf(t("V", "PST", "FEM", "SG")),
                    "Neutro" to listOf(t("V", "PST", "NEUT", "SG")), "Plural" to listOf(t("V", "PST", "PL")))),
                ParadigmSection("Imperativo", listOf(""), listOf(
                    "ты" to listOf(t("V", "IMP", "2", "SG")), "вы" to listOf(t("V", "IMP", "2", "PL")))),
            )
            else -> emptyList()
        }
    }

    private fun french(pos: String): List<ParadigmSection> = when (pos) {
        "noun" -> listOf(ParadigmSection("Número", listOf("Forma"), listOf("Singular" to listOf(t("N", "SG")), "Plural" to listOf(t("N", "PL")))))
        "adj" -> listOf(ParadigmSection("Género y número", listOf("Singular", "Plural"), listOf(
            "Masculino" to listOf(t("ADJ", "MASC", "SG"), t("ADJ", "MASC", "PL")),
            "Femenino" to listOf(t("ADJ", "FEM", "SG"), t("ADJ", "FEM", "PL")))))
        "verb" -> {
            fun tense(title: String, vararg base: String) = ParadigmSection(title, listOf(""),
                persons.mapIndexed { i, (_, pn) -> frPron[i] to listOf(t(*base, pn.first, pn.second)) })
            listOf(
                tense("Presente", "V", "IND", "PRS"),
                tense("Imperfecto", "V", "IND", "PST", "IPFV"),
                tense("Futuro simple", "V", "IND", "FUT"),
                tense("Condicional", "V", "COND"),
                tense("Subjuntivo presente", "V", "SBJV", "PRS"),
                ParadigmSection("Imperativo", listOf(""), listOf(
                    "(tu)" to listOf(t("V", "POS", "IMP", "2", "SG")), "(nous)" to listOf(t("V", "POS", "IMP", "1", "PL")),
                    "(vous)" to listOf(t("V", "POS", "IMP", "2", "PL")))),
                ParadigmSection("Participios", listOf(""), listOf(
                    "Presente" to listOf(t("V.PTCP", "PRS")), "Pasado" to listOf(t("V.PTCP", "PST")))),
                tense("Pasado simple (literario)", "V", "IND", "PST", "PFV"),
                tense("Subjuntivo imperfecto (literario)", "V", "SBJV", "PST"),
            )
        }
        else -> emptyList()
    }
}
