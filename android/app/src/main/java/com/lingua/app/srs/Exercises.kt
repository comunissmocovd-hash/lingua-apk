package com.lingua.app.srs

import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Example
import com.lingua.app.data.Labels
import com.lingua.app.data.Lang
import com.lingua.app.data.Lexeme
import com.lingua.app.data.LexemeRow
import com.lingua.app.data.Paradigms
import kotlin.random.Random

/** Un ejercicio presentado en un repaso o en un cuestionario. */
sealed class Exercise {
    abstract val lang: Lang
    abstract val kind: CardKind
    abstract val ref: String
    /** Lexema al que remite el ejercicio (para abrir su ficha), si lo hay. */
    abstract val lexemeId: String?

    /** Tarjeta de memoria: se muestra el anverso, se revela el reverso y la persona se autoevalúa. */
    data class Flash(
        override val lang: Lang, override val kind: CardKind, override val ref: String, override val lexemeId: String?,
        val front: String, val frontSub: String?, val back: String, val backSub: String?,
        val example: Example?, val speak: String?, val tag: String?,
    ) : Exercise()

    /** Respuesta escrita que se corrige automáticamente. */
    data class Typing(
        override val lang: Lang, override val kind: CardKind, override val ref: String, override val lexemeId: String?,
        val prompt: String, val promptSub: String?, val answers: List<String>, val shownAnswer: String,
        val extra: String?, val speak: String?, val stripArticles: Boolean, val tag: String?,
    ) : Exercise()

    /** Elección entre varias opciones. */
    data class Choice(
        override val lang: Lang, override val kind: CardKind, override val ref: String, override val lexemeId: String?,
        val prompt: String, val promptSub: String?, val options: List<String>, val correct: Int,
        val explanation: String?, val speakPrompt: String?, val autoSpeak: Boolean, val tag: String?,
    ) : Exercise()
}

enum class Verdict { CORRECT, ACCENT, WRONG }

/** Tipos de cuestionario («examencillos»). */
enum class QuizType(val code: String, val title: String, val help: String) {
    MEANING("meaning", "¿Qué significa?", "Ves una palabra y eliges su traducción."),
    WORD("word", "¿Cómo se dice?", "Ves la traducción y eliges la palabra."),
    TYPE_WORD("type", "Escribe la palabra", "Ves la traducción y escribes la palabra."),
    FORMS("forms", "Formas y conjugación", "Escribes la forma que se pide (caso, persona, tiempo…)."),
    GENDER("gender", "Género de los sustantivos", "Eliges el género de cada sustantivo."),
    ASPECT("aspect", "Parejas aspectuales", "Eliges el verbo perfectivo que forma pareja (solo ruso)."),
    GRAMMAR("grammar", "¿Correcto o incorrecto?", "Eliges la frase correcta entre dos, con explicación."),
    EXPRESSIONS("expr", "Expresiones y refranes", "Eliges el significado de frases hechas, refranes y colocaciones."),
    LISTENING("listen", "Escucha y elige", "Oyes una palabra (voz del sistema) y eliges cuál es."),
    MIXED("mixed", "Simulacro mixto", "Mezcla de vocabulario, formas, gramática y expresiones de un nivel.");

    companion object { fun of(c: String) = entries.firstOrNull { it.code == c } ?: MEANING }
}

class ExerciseFactory(private val content: ContentRepository) {

    // ------------------------------------------------------------------ comprobación de respuestas
    companion object {
        private val frLead = Regex("^(le|la|les|l'|l’|un|une|des|du|de la|de l'|je|j'|tu|il|elle|on|nous|vous|ils|elles|que|qu')\\s*", RegexOption.IGNORE_CASE)
        private val elLead = Regex("^(ο|η|το|οι|τα|ένας|μία|μια|ένα|να|θα)\\s+", RegexOption.IGNORE_CASE)

        fun clean(s: String, lang: Lang, stripArticles: Boolean): String {
            var t = s.trim().lowercase().replace('’', '\'').replace(Regex("[.!?¡¿;,:«»\"]+$"), "").replace(Regex("\\s+"), " ")
            t = t.replace("́", "") // acento ruso escrito en las fuentes
            if (lang == Lang.RU) t = t.replace('ё', 'е')
            if (stripArticles) {
                if (lang == Lang.FR) { var prev: String; do { prev = t; t = t.replace(frLead, "") } while (t != prev) }
                if (lang == Lang.EL) t = t.replace(elLead, "")
            }
            return t.trim()
        }

        /** Compara una respuesta escrita con las aceptadas; distingue «solo faltan tildes». */
        fun check(input: String, answers: List<String>, lang: Lang, stripArticles: Boolean): Verdict {
            val i = clean(input, lang, stripArticles)
            if (i.isEmpty()) return Verdict.WRONG
            val ans = answers.flatMap { a -> a.split(",").map { clean(it, lang, stripArticles) } }.filter { it.isNotEmpty() }
            if (ans.any { it == i }) return Verdict.CORRECT
            val n = ContentRepository.normalize(i)
            if (ans.any { ContentRepository.normalize(it) == n }) return Verdict.ACCENT
            return Verdict.WRONG
        }
    }

    // ------------------------------------------------------------------ utilidades
    private fun stableShuffle(list: List<String>, seed: String): List<String> = list.shuffled(Random(seed.hashCode()))

    private fun display(lx: Lexeme, showStress: Boolean): String = if (showStress) lx.display else lx.lemma

    private fun pron(lx: Lexeme): String? = listOfNotNull(lx.translit, lx.ipa?.let { "/${it.trim('/')}/" }).joinToString("  ").ifBlank { null }

    private fun posLine(lx: Lexeme): String = buildList {
        add(Labels.pos[lx.pos] ?: lx.pos)
        lx.gender?.let { Labels.gender[it]?.let(::add) }
        lx.aspect?.let { Labels.aspect[it]?.let(::add) }
    }.joinToString(" · ")

    /** Secciones y casillas que se pueden preguntar (se excluyen formas raras o literarias). */
    fun askableForms(lx: Lexeme): List<Pair<String, Set<String>>> {
        val byTags = lx.forms.associateBy { it.tags }
        val out = mutableListOf<Pair<String, Set<String>>>()
        for (sec in Paradigms.sections(lx.lang, lx.pos)) {
            if (sec.title.contains("literario")) continue
            for ((label, tagList) in sec.rows) tagList.forEachIndexed { ci, tags ->
                if (tags.contains("VOC") || tags.contains("LOC")) return@forEachIndexed
                val f = byTags[tags] ?: return@forEachIndexed
                if (f.form.isBlank() || f.form == "—") return@forEachIndexed
                val col = sec.columns.getOrNull(ci)?.takeIf { it.isNotBlank() }
                val desc = listOfNotNull(sec.title.takeIf { it.isNotBlank() }, label, col).joinToString(" · ")
                out.add(desc to tags)
            }
        }
        return out
    }

    // ------------------------------------------------------------------ ejercicios a partir de una tarjeta
    fun forCard(card: StoredCard, showStress: Boolean, rnd: Random = Random.Default): Exercise? = when (card.kind) {
        CardKind.REC -> content.lexeme(card.ref)?.let { rec(it, showStress) }
        CardKind.PROD -> content.lexeme(card.ref)?.let { prod(it, showStress) }
        CardKind.FORM -> content.lexeme(card.ref)?.let { form(it, showStress, rnd) }
        CardKind.GENDER -> content.lexeme(card.ref)?.let { gender(it, showStress) }
        CardKind.ASPECT -> content.lexeme(card.ref)?.let { aspect(it, showStress) }
        CardKind.GRAM -> grammar(card.lang, card.ref)
        CardKind.EXPR -> content.expression(card.ref)?.let { expr(it) }
    }

    fun rec(lx: Lexeme, showStress: Boolean) = Exercise.Flash(
        lx.lang, CardKind.REC, lx.id, lx.id,
        front = display(lx, showStress), frontSub = listOfNotNull(pron(lx), posLine(lx)).joinToString("\n"),
        back = lx.glosses.joinToString("; "), backSub = lx.usageNotes?.takeIf { it.isNotBlank() },
        example = lx.examples.firstOrNull(), speak = lx.lemma, tag = lx.cefr,
    )

    fun prod(lx: Lexeme, showStress: Boolean): Exercise.Typing {
        val gloss = lx.glosses.firstOrNull() ?: ""
        val synonyms = content.lemmasWithGloss(lx.lang, gloss)
        return Exercise.Typing(
            lx.lang, CardKind.PROD, lx.id, lx.id,
            prompt = lx.glosses.joinToString("; "), promptSub = posLine(lx),
            answers = (listOf(lx.lemma, lx.display) + synonyms).distinct(),
            shownAnswer = display(lx, showStress) + (pron(lx)?.let { "  $it" } ?: ""),
            extra = lx.examples.firstOrNull()?.let { "${it.text}\n${it.es}" }, speak = lx.lemma, stripArticles = true, tag = lx.cefr,
        )
    }

    fun form(lx: Lexeme, showStress: Boolean, rnd: Random): Exercise? {
        val opts = askableForms(lx)
        if (opts.isEmpty()) return null
        val (desc, tags) = opts[rnd.nextInt(opts.size)]
        val f = lx.forms.first { it.tags == tags }
        val shown = if (showStress) f.form else f.form.replace("́", "")
        return Exercise.Typing(
            lx.lang, CardKind.FORM, lx.id, lx.id,
            prompt = display(lx, showStress) + "  (${lx.glosses.firstOrNull() ?: ""})", promptSub = desc,
            answers = listOf(f.form), shownAnswer = shown + if (f.irregular) "  · irregular" else "",
            extra = lx.irregularityNote, speak = f.form.substringBefore(","), stripArticles = lx.lang == Lang.FR, tag = lx.cefr,
        )
    }

    private val genderOptions = mapOf(
        Lang.EL to listOf("m" to "ο · masculino", "f" to "η · femenino", "n" to "το · neutro"),
        Lang.RU to listOf("m" to "masculino", "f" to "femenino", "n" to "neutro"),
        Lang.FR to listOf("m" to "masculino (le / un)", "f" to "femenino (la / une)"),
    )

    fun gender(lx: Lexeme, showStress: Boolean): Exercise.Choice? {
        val g = lx.gender ?: return null
        val opts = genderOptions.getValue(lx.lang)
        val idx = opts.indexOfFirst { it.first == g }
        if (idx < 0) return null
        return Exercise.Choice(
            lx.lang, CardKind.GENDER, lx.id, lx.id,
            prompt = display(lx, showStress), promptSub = "${lx.glosses.firstOrNull() ?: ""} · ¿qué género tiene?",
            options = opts.map { it.second }, correct = idx, explanation = lx.usageNotes, speakPrompt = lx.lemma, autoSpeak = false, tag = lx.cefr,
        )
    }

    fun aspect(lx: Lexeme, showStress: Boolean): Exercise.Choice? {
        val partner = lx.aspectPartner?.takeIf { it.isNotBlank() } ?: return null
        val want = if (lx.aspect == "ipfv") "perfectivo" else "imperfectivo"
        val others = content.randomRows(lx.lang, 12, pos = "verb", needAspectPair = true, exclude = listOf(lx.id))
            .mapNotNull { r -> content.lexeme(r.id)?.aspectPartner }.filter { it.isNotBlank() && it != partner && it != lx.lemma }.distinct().take(3)
        if (others.size < 3) return null
        val opts = stableShuffle(others + partner, lx.id)
        return Exercise.Choice(
            lx.lang, CardKind.ASPECT, lx.id, lx.id,
            prompt = display(lx, showStress), promptSub = "${lx.glosses.firstOrNull() ?: ""} · ${Labels.aspect[lx.aspect] ?: ""} → ¿pareja $want?",
            options = opts, correct = opts.indexOf(partner), explanation = null, speakPrompt = lx.lemma, autoSpeak = false, tag = lx.cefr,
        )
    }

    fun grammar(lang: Lang, ref: String): Exercise.Choice? {
        val topicId = ref.substringBeforeLast("#")
        val idx = ref.substringAfterLast("#").toIntOrNull() ?: return null
        val e = content.grammarErrors(lang, topicId = topicId).firstOrNull { it.index == idx } ?: return null
        return grammarChoice(e)
    }

    fun grammarChoice(e: ContentRepository.TopicError): Exercise.Choice {
        val ref = "${e.topicId}#${e.index}"
        val opts = stableShuffle(listOf(e.error.wrong, e.error.right), ref)
        return Exercise.Choice(
            Lang.of(e.topicId.substringBefore(":")), CardKind.GRAM, ref, null,
            prompt = "¿Cuál es la forma correcta?", promptSub = e.topicTitle,
            options = opts, correct = opts.indexOf(e.error.right), explanation = e.error.why, speakPrompt = null, autoSpeak = false, tag = e.cefr,
        )
    }

    fun expr(x: com.lingua.app.data.Expression) = Exercise.Flash(
        Lang.of(x.id.substringBefore(":")), CardKind.EXPR, x.id, null,
        front = x.text, frontSub = listOfNotNull(x.kindLabel, x.register, x.translit).joinToString(" · "),
        back = x.meaning, backSub = "Literalmente: ${x.literal}",
        example = x.exampleText?.let { Example(it, x.exampleEs ?: "", null, null, x.status) }, speak = x.text, tag = null,
    )

    // ------------------------------------------------------------------ cuestionarios
    data class QuizSpec(val type: QuizType, val lang: Lang, val levels: List<String>?, val category: String?, val count: Int, val topicId: String? = null)

    fun quiz(spec: QuizSpec, showStress: Boolean): List<Exercise> {
        val rnd = Random(System.nanoTime())
        val n = spec.count
        return when (spec.type) {
            QuizType.MEANING -> content.randomRows(spec.lang, n * 2, levels = spec.levels, category = spec.category).mapNotNull { meaningChoice(it, showStress) }.take(n)
            QuizType.WORD -> content.randomRows(spec.lang, n * 2, levels = spec.levels, category = spec.category).mapNotNull { wordChoice(it, showStress) }.take(n)
            QuizType.LISTENING -> content.randomRows(spec.lang, n * 2, levels = spec.levels, category = spec.category).mapNotNull { listenChoice(it, showStress) }.take(n)
            QuizType.TYPE_WORD -> content.randomRows(spec.lang, n, levels = spec.levels, category = spec.category).mapNotNull { r -> content.lexeme(r.id)?.let { prod(it, showStress) } }
            QuizType.FORMS -> content.randomRows(spec.lang, n * 2, levels = spec.levels, category = spec.category, needForms = true)
                .mapNotNull { r -> content.lexeme(r.id)?.let { form(it, showStress, rnd) } }.take(n)
            QuizType.GENDER -> content.randomRows(spec.lang, n * 2, pos = "noun", levels = spec.levels, category = spec.category, needGender = true)
                .mapNotNull { r -> content.lexeme(r.id)?.let { gender(it, showStress) } }.take(n)
            QuizType.ASPECT -> if (spec.lang != Lang.RU) emptyList() else content.randomRows(spec.lang, n * 2, pos = "verb", levels = spec.levels, needAspectPair = true)
                .mapNotNull { r -> content.lexeme(r.id)?.let { aspect(it, showStress) } }.take(n)
            QuizType.GRAMMAR -> if (spec.topicId != null) topicQuiz(spec.topicId, n, showStress, rnd)
                else content.grammarErrors(spec.lang, spec.levels).shuffled(rnd).take(n).map { grammarChoice(it) }
            QuizType.EXPRESSIONS -> exprChoices(spec.lang, n, rnd)
            QuizType.MIXED -> mixed(spec, showStress, rnd)
        }
    }

    /** Práctica de un tema: sus errores frecuentes y formas de las palabras relacionadas con él. */
    private fun topicQuiz(topicId: String, n: Int, showStress: Boolean, rnd: Random): List<Exercise> {
        val lang = Lang.of(topicId.substringBefore(":"))
        val errs = content.grammarErrors(lang, topicId = topicId).map { grammarChoice(it) }
        val related = content.topic(topicId)?.related.orEmpty().mapNotNull { content.lexeme(it) }
        val extra = mutableListOf<Exercise>()
        var guard = 0
        while (extra.size < (n - errs.size).coerceAtLeast(0) && related.isNotEmpty() && guard < n * 4) {
            guard++
            val lx = related[rnd.nextInt(related.size)]
            val ex = if (lx.forms.isNotEmpty() && rnd.nextInt(3) > 0) form(lx, showStress, rnd) else content.row(lx.id)?.let { meaningChoice(it, showStress) }
            if (ex != null && extra.none { it.prompt() == ex.prompt() && it.sub() == ex.sub() }) extra.add(ex)
        }
        return (errs + extra).shuffled(rnd).take(n.coerceAtLeast(errs.size))
    }

    private fun Exercise.prompt() = when (this) { is Exercise.Flash -> front; is Exercise.Typing -> prompt; is Exercise.Choice -> prompt }
    private fun Exercise.sub() = when (this) { is Exercise.Flash -> frontSub; is Exercise.Typing -> promptSub; is Exercise.Choice -> promptSub }

    private fun meaningChoice(r: LexemeRow, showStress: Boolean): Exercise.Choice? {
        val d = content.distractors(r, 3)
        if (d.size < 3 || r.gloss.isBlank()) return null
        val opts = stableShuffle(d.map { it.gloss } + r.gloss, r.id)
        return Exercise.Choice(r.lang, CardKind.REC, r.id, r.id, prompt = if (showStress) r.display else r.lemma, promptSub = Labels.pos[r.pos],
            options = opts, correct = opts.indexOf(r.gloss), explanation = null, speakPrompt = r.lemma, autoSpeak = false, tag = r.cefr)
    }

    private fun wordChoice(r: LexemeRow, showStress: Boolean): Exercise.Choice? {
        val d = content.distractors(r, 3)
        if (d.size < 3 || r.gloss.isBlank()) return null
        val label = { x: LexemeRow -> if (showStress) x.display else x.lemma }
        val opts = stableShuffle(d.map(label) + label(r), r.id)
        return Exercise.Choice(r.lang, CardKind.PROD, r.id, r.id, prompt = r.gloss, promptSub = Labels.pos[r.pos],
            options = opts, correct = opts.indexOf(label(r)), explanation = null, speakPrompt = null, autoSpeak = false, tag = r.cefr)
    }

    private fun listenChoice(r: LexemeRow, showStress: Boolean): Exercise.Choice? {
        val d = content.distractors(r, 3)
        if (d.size < 3) return null
        val label = { x: LexemeRow -> if (showStress) x.display else x.lemma }
        val opts = stableShuffle(d.map(label) + label(r), r.id + "L")
        return Exercise.Choice(r.lang, CardKind.REC, r.id, r.id, prompt = "Escucha y elige la palabra", promptSub = "Pulsa ▶ para volver a oírla",
            options = opts, correct = opts.indexOf(label(r)), explanation = r.gloss, speakPrompt = r.lemma, autoSpeak = true, tag = r.cefr)
    }

    private fun exprChoices(lang: Lang, n: Int, rnd: Random): List<Exercise> {
        val all = content.expressions(lang)
        if (all.size < 4) return emptyList()
        return all.shuffled(rnd).take(n).map { x ->
            val others = all.filter { it.id != x.id && it.meaning != x.meaning }.shuffled(rnd).take(3).map { it.meaning }
            val opts = stableShuffle(others + x.meaning, x.id)
            Exercise.Choice(lang, CardKind.EXPR, x.id, null, prompt = x.text, promptSub = x.kindLabel, options = opts, correct = opts.indexOf(x.meaning),
                explanation = "Literalmente: ${x.literal}" + (x.exampleText?.let { "\n$it — ${x.exampleEs ?: ""}" } ?: ""), speakPrompt = x.text, autoSpeak = false, tag = null)
        }
    }

    /** Simulacro: 40 % vocabulario, 25 % gramática, 20 % formas, 15 % expresiones / género. */
    private fun mixed(spec: QuizSpec, showStress: Boolean, rnd: Random): List<Exercise> {
        val n = spec.count
        val vocab = (n * 0.4).toInt().coerceAtLeast(1)
        val gram = (n * 0.25).toInt().coerceAtLeast(1)
        val forms = (n * 0.2).toInt().coerceAtLeast(1)
        val rest = (n - vocab - gram - forms).coerceAtLeast(0)
        val list = mutableListOf<Exercise>()
        list += quiz(spec.copy(type = QuizType.MEANING, count = vocab / 2 + vocab % 2), showStress)
        list += quiz(spec.copy(type = QuizType.WORD, count = vocab / 2), showStress)
        list += quiz(spec.copy(type = QuizType.GRAMMAR, count = gram), showStress)
        list += quiz(spec.copy(type = QuizType.FORMS, count = forms), showStress)
        list += quiz(spec.copy(type = QuizType.EXPRESSIONS, count = rest / 2 + rest % 2), showStress)
        list += quiz(spec.copy(type = QuizType.GENDER, count = rest / 2), showStress)
        return list.shuffled(rnd)
    }

    // ------------------------------------------------------------------ alta de tarjetas
    /** Tarjetas que se crean al empezar a estudiar una palabra. */
    fun cardsForNewLexeme(lx: Lexeme, kinds: Set<String>): List<Pair<CardKind, String>> = buildList {
        if ("rec" in kinds) add(CardKind.REC to lx.id)
        if ("gender" in kinds && lx.pos == "noun" && lx.gender in setOf("m", "f", "n")) add(CardKind.GENDER to lx.id)
        if ("aspect" in kinds && lx.lang == Lang.RU && !lx.aspectPartner.isNullOrBlank()) add(CardKind.ASPECT to lx.id)
    }

    /** Tarjetas que se añaden cuando la de reconocimiento ya se domina (producción y formas). */
    fun followUpCards(lx: Lexeme, kinds: Set<String>): List<Pair<CardKind, String>> = buildList {
        if ("prod" in kinds) add(CardKind.PROD to lx.id)
        if ("form" in kinds && lx.pos in setOf("noun", "verb", "adj") && askableForms(lx).size >= 2) add(CardKind.FORM to lx.id)
    }
}
