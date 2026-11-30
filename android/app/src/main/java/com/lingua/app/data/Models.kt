package com.lingua.app.data

enum class Lang(val code: String, val label: String, val native: String, val ttsTag: String) {
    EL("el", "Griego", "Ελληνικά", "el-GR"),
    RU("ru", "Ruso", "Русский", "ru-RU"),
    FR("fr", "Francés", "Français", "fr-FR");

    companion object {
        fun of(code: String): Lang = entries.firstOrNull { it.code == code } ?: EL
    }
}

/** Estado de verificación de un dato (ver esquema de contenido). */
enum class Status(val code: String, val label: String, val help: String) {
    VERIFIED("verified", "Verificado", "Coincide en al menos dos fuentes independientes."),
    SINGLE("single_source", "Fuente única", "Procede de una sola fuente externa."),
    AI("ai_draft", "Borrador IA", "Redactado por IA; solo validado automáticamente."),
    PENDING("pending", "Pendiente", "[PENDIENTE DE VERIFICACIÓN]");

    companion object {
        fun of(code: String?): Status = entries.firstOrNull { it.code == code } ?: AI
    }
}

data class LexemeRow(
    val id: String,
    val lang: Lang,
    val lemma: String,
    val display: String,
    val pos: String,
    val gloss: String,
    val cefr: String?,
    val rank: Int,
    val irregular: Boolean,
    val status: Status,
)

data class Form(val form: String, val tags: Set<String>, val irregular: Boolean, val translit: String?, val ipa: String?, val confirmed: Boolean)

data class Example(val text: String, val es: String, val translit: String?, val highlight: String?, val status: Status)

data class Lexeme(
    val id: String,
    val lang: Lang,
    val lemma: String,
    val lemmaAccented: String?,
    val translit: String?,
    val ipa: String?,
    val pos: String,
    val gender: String?,
    val animate: Boolean?,
    val aspect: String?,
    val aspectPartner: String?,
    val inflectionClass: String?,
    val irregular: Boolean,
    val irregularityNote: String?,
    val glosses: List<String>,
    val categories: List<String>,
    val cefr: String?,
    val rank: Int,
    val zipf: Double?,
    val principalParts: Map<String, String>,
    val usageNotes: String?,
    val status: Status,
    val sources: List<String>,
    val checks: List<String>,
    val issues: List<String>,
    val forms: List<Form>,
    val examples: List<Example>,
) {
    val display: String get() = lemmaAccented ?: lemma
}

data class CommonError(val wrong: String, val right: String, val why: String)

data class GrammarTopicRow(val id: String, val lang: Lang, val title: String, val cefr: String, val isDifficulty: Boolean, val status: Status)

data class GrammarTable(val id: String, val title: String, val columns: List<String>, val rows: List<TableRow>, val note: String?, val status: Status)

data class TableRow(val label: String, val cells: List<String>, val irregular: Set<Int>)

data class GrammarTopic(
    val id: String,
    val lang: Lang,
    val title: String,
    val cefr: String,
    val isDifficulty: Boolean,
    val skills: List<String>,
    val body: String,
    val errors: List<CommonError>,
    val examples: List<Example>,
    val tables: List<GrammarTable>,
    val related: List<String>,
    val exams: List<String>,
    val refs: List<String>,
    val status: Status,
)

data class PrepGov(val id: String, val preposition: String, val case: String, val meaning: String, val note: String?, val examples: List<Pair<String, String>>)

data class Expression(
    val id: String, val kind: String, val text: String, val translit: String?, val literal: String, val meaning: String,
    val register: String?, val exampleText: String?, val exampleEs: String?, val status: Status,
) {
    val kindLabel: String get() = when (kind) {
        "idiom" -> "Frase hecha"; "proverb" -> "Refrán"; "collocation" -> "Colocación"; "slang" -> "Coloquial / argot"; else -> kind
    }
}

data class SourceInfo(val id: String, val name: String, val url: String?, val license: String, val note: String?)

data class LexiconFilter(
    val pos: String? = null,
    val category: String? = null,
    val cefr: String? = null,
    val onlyIrregular: Boolean = false,
    val sort: Sort = Sort.FREQUENCY,
) {
    enum class Sort(val label: String) { FREQUENCY("Frecuencia"), ALPHA("Alfabético") }
}

object Labels {
    val pos = mapOf(
        "noun" to "Sustantivo", "verb" to "Verbo", "adj" to "Adjetivo", "adv" to "Adverbio", "pron" to "Pronombre",
        "prep" to "Preposición", "conj" to "Conjunción", "num" to "Numeral", "part" to "Partícula", "interj" to "Interjección", "det" to "Determinante",
    )
    val posShort = mapOf("noun" to "sust.", "verb" to "verbo", "adj" to "adj.", "adv" to "adv.", "pron" to "pron.", "prep" to "prep.",
        "conj" to "conj.", "num" to "num.", "part" to "part.", "interj" to "interj.", "det" to "det.")
    val gender = mapOf("m" to "masculino", "f" to "femenino", "n" to "neutro", "mf" to "común", "m/f" to "común")
    val aspect = mapOf("ipfv" to "imperfectivo", "pfv" to "perfectivo", "biasp" to "biaspectual")
    val category = mapOf(
        "personas" to "Personas", "familia" to "Familia", "tiempo" to "Tiempo", "lugares" to "Lugares", "ciudad" to "Ciudad",
        "casa" to "Casa", "comida" to "Comida", "trabajo" to "Trabajo", "viajes" to "Viajes", "salud" to "Salud", "cuerpo" to "Cuerpo",
        "educacion" to "Educación", "comunicacion" to "Comunicación", "naturaleza" to "Naturaleza", "emociones" to "Emociones",
        "cantidad" to "Cantidad", "abstracto" to "Conceptos abstractos", "transporte" to "Transporte", "compras" to "Compras",
        "sociedad" to "Sociedad", "verbos_comunes" to "Verbos comunes", "adjetivos_comunes" to "Adjetivos comunes",
        "adverbios" to "Adverbios", "ideograficas" to "Descripciones ideográficas",
        "gramatical" to "Palabras gramaticales", "numeros" to "Números", "colores" to "Colores", "deporte" to "Deporte",
        "tiempo_libre" to "Tiempo libre", "medios" to "Medios de comunicación", "tecnologia" to "Tecnología",
        "economia" to "Economía", "cultura" to "Cultura", "ropa" to "Ropa", "ciencia" to "Ciencia", "historia" to "Historia",
    )

    fun category(c: String) = category[c] ?: c.replaceFirstChar { it.uppercase() }
}

/** Fase 7: un examen oficial por idioma y nivel (tools/exams.py). */
data class ExamSection(val name: String, val skill: String, val duration: String, val points: String, val notes: String)

data class Exam(
    val id: String,
    val lang: Lang,
    val cefr: String,
    val name: String,
    val org: String,
    val summary: String,
    val sections: List<ExamSection>,
    val writtenTotal: String,
    val passRule: String,
    val lexicalMinimum: String?,
    val sources: List<String>,
    val skillHelp: Map<String, String>,
    val status: Status,
)
