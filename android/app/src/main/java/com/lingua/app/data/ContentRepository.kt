package com.lingua.app.data

import android.content.Context
import android.database.Cursor
import android.database.sqlite.SQLiteDatabase
import org.json.JSONArray
import org.json.JSONObject
import java.io.File
import java.text.Normalizer
import java.util.zip.GZIPInputStream

/**
 * Acceso de solo lectura al contenido empaquetado (assets/content.pack, descomprimido en el primer arranque
 * y cada vez que cambia content.version).
 * Se usa SQLite directamente (sin Room) para no depender de la validación de esquema de Room
 * con una base de datos generada fuera de Android.
 */
class ContentRepository(private val context: Context) {

    private val db: SQLiteDatabase by lazy { open() }

    private fun open(): SQLiteDatabase {
        val dir = File(context.filesDir, "content").apply { mkdirs() }
        val dbFile = File(dir, "content.db")
        val verFile = File(dir, "content.version")
        val assetVersion = context.assets.open("content.version").bufferedReader().use { it.readText().trim() }
        val installed = if (verFile.exists()) verFile.readText().trim() else ""
        if (!dbFile.exists() || installed != assetVersion) {
            val tmp = File(dir, "content.db.tmp")
            GZIPInputStream(context.assets.open("content.pack").buffered(1 shl 16)).use { input -> tmp.outputStream().use { input.copyTo(it, 1 shl 16) } }
            if (dbFile.exists()) dbFile.delete()
            tmp.renameTo(dbFile)
            verFile.writeText(assetVersion)
        }
        return SQLiteDatabase.openDatabase(dbFile.path, null, SQLiteDatabase.OPEN_READONLY or SQLiteDatabase.NO_LOCALIZED_COLLATORS)
    }

    // ------------------------------------------------------------------ utilidades
    private inline fun <T> query(sql: String, args: Array<String> = emptyArray(), map: (Cursor) -> T): List<T> =
        db.rawQuery(sql, args).use { c ->
            val out = ArrayList<T>(c.count.coerceAtLeast(0))
            while (c.moveToNext()) out.add(map(c))
            out
        }

    private fun Cursor.str(name: String): String? = getColumnIndex(name).let { if (it < 0 || isNull(it)) null else getString(it) }
    private fun Cursor.int(name: String): Int? = getColumnIndex(name).let { if (it < 0 || isNull(it)) null else getInt(it) }
    private fun Cursor.dbl(name: String): Double? = getColumnIndex(name).let { if (it < 0 || isNull(it)) null else getDouble(it) }

    private fun jsonList(s: String?): List<String> {
        if (s.isNullOrBlank()) return emptyList()
        val a = JSONArray(s)
        return List(a.length()) { a.getString(it) }
    }

    private fun firstGloss(s: String?): String = jsonList(s).firstOrNull() ?: ""

    // ------------------------------------------------------------------ meta
    fun contentVersion(): String = query("SELECT value FROM meta WHERE key='content_version'") { it.getString(0) }.firstOrNull() ?: "?"

    fun counts(lang: Lang): Map<String, Int> {
        val m = mutableMapOf<String, Int>()
        m["lexemes"] = query("SELECT COUNT(*) FROM lexeme WHERE lang=?", arrayOf(lang.code)) { it.getInt(0) }.first()
        m["topics"] = query("SELECT COUNT(*) FROM grammar_topic WHERE lang=?", arrayOf(lang.code)) { it.getInt(0) }.first()
        m["preps"] = query("SELECT COUNT(*) FROM prep_gov WHERE lang=?", arrayOf(lang.code)) { it.getInt(0) }.first()
        m["expressions"] = query("SELECT COUNT(*) FROM expression WHERE lang=?", arrayOf(lang.code)) { it.getInt(0) }.first()
        m["forms"] = query("SELECT COUNT(*) FROM form f JOIN lexeme l ON l.id=f.lexeme_id WHERE l.lang=?", arrayOf(lang.code)) { it.getInt(0) }.first()
        return m
    }

    fun sources(): List<SourceInfo> = query("SELECT * FROM source ORDER BY name") {
        SourceInfo(it.str("id")!!, it.str("name")!!, it.str("url"), it.str("license")!!, it.str("note"))
    }

    // ------------------------------------------------------------------ léxico
    fun categories(lang: Lang): List<Pair<String, Int>> = query(
        "SELECT c.category, COUNT(*) n FROM lexeme_category c JOIN lexeme l ON l.id=c.lexeme_id WHERE l.lang=? GROUP BY c.category ORDER BY n DESC",
        arrayOf(lang.code)
    ) { it.getString(0) to it.getInt(1) }

    private fun rowOf(c: Cursor) = LexemeRow(
        id = c.str("id")!!, lang = Lang.of(c.str("lang")!!), lemma = c.str("lemma")!!,
        display = c.str("lemma_accented") ?: c.str("lemma")!!, pos = c.str("pos")!!, gloss = firstGloss(c.str("glosses_es")),
        cefr = c.str("cefr"), rank = c.int("freq_rank") ?: 0, irregular = (c.int("irregular") ?: 0) == 1, status = Status.of(c.str("status")),
    )

    fun lexemes(lang: Lang, f: LexiconFilter): List<LexemeRow> {
        val where = StringBuilder("l.lang=?")
        val args = mutableListOf(lang.code)
        f.pos?.let { where.append(" AND l.pos=?"); args.add(it) }
        f.cefr?.let { where.append(" AND l.cefr=?"); args.add(it) }
        if (f.onlyIrregular) where.append(" AND l.irregular=1")
        f.category?.let { where.append(" AND l.id IN (SELECT lexeme_id FROM lexeme_category WHERE category=?)"); args.add(it) }
        val order = when (f.sort) {
            LexiconFilter.Sort.FREQUENCY -> "l.freq_rank, l.lemma"
            LexiconFilter.Sort.ALPHA -> "l.lemma COLLATE NOCASE"
        }
        return query(
            "SELECT l.id, l.lang, l.lemma, l.lemma_accented, l.pos, l.glosses_es, l.cefr, l.freq_rank, l.irregular, l.status FROM lexeme l WHERE $where ORDER BY $order",
            args.toTypedArray(), ::rowOf
        )
    }

    fun lexeme(id: String): Lexeme? {
        val forms = query("SELECT form, tags, irregular, translit, ipa, confirmed FROM form WHERE lexeme_id=? ORDER BY id", arrayOf(id)) {
            Form(it.str("form")!!, it.str("tags")!!.split(';').toSet(), it.int("irregular") == 1, it.str("translit"), it.str("ipa"), it.int("confirmed") == 1)
        }
        val examples = examples(id)
        return query("SELECT * FROM lexeme WHERE id=?", arrayOf(id)) { c ->
            val prov = JSONObject(c.str("provenance") ?: "{}")
            val pp = c.str("principal_parts")?.let { JSONObject(it) }
            Lexeme(
                id = id, lang = Lang.of(c.str("lang")!!), lemma = c.str("lemma")!!, lemmaAccented = c.str("lemma_accented"),
                translit = c.str("translit"), ipa = c.str("ipa"), pos = c.str("pos")!!, gender = c.str("gender"),
                animate = c.int("animate")?.let { it == 1 }, aspect = c.str("aspect"), aspectPartner = c.str("aspect_partner"),
                inflectionClass = c.str("inflection_class"), irregular = c.int("irregular") == 1, irregularityNote = c.str("irregularity_note"),
                glosses = jsonList(c.str("glosses_es")), categories = jsonList(c.str("categories")), cefr = c.str("cefr"),
                rank = c.int("freq_rank") ?: 0, zipf = c.dbl("zipf"),
                principalParts = pp?.keys()?.asSequence()?.associateWith { k -> pp.optString(k) }?.filterValues { it.isNotBlank() } ?: emptyMap(),
                usageNotes = c.str("usage_notes"), status = Status.of(c.str("status")),
                sources = jsonList(prov.optJSONArray("sources")?.toString()), checks = jsonList(prov.optJSONArray("checks")?.toString()),
                issues = jsonList(prov.optJSONArray("issues")?.toString()), forms = forms, examples = examples,
            )
        }.firstOrNull()
    }

    fun findByLemma(lang: Lang, lemma: String): String? =
        query("SELECT id FROM lexeme WHERE lang=? AND lemma=? LIMIT 1", arrayOf(lang.code, lemma)) { it.getString(0) }.firstOrNull()

    private fun examples(owner: String): List<Example> =
        query("SELECT text, es, translit, highlight, status FROM example WHERE owner_id=? ORDER BY id", arrayOf(owner)) {
            Example(it.str("text")!!, it.str("es")!!, it.str("translit"), it.str("highlight"), Status.of(it.str("status")))
        }

    // ------------------------------------------------------------------ búsqueda
    /** Busca por cualquier forma flexionada, transliteración o glosa española, sin necesidad de tildes. */
    fun search(text: String, lang: Lang? = null, limit: Int = 80): List<LexemeRow> {
        val terms = normalize(text).split(Regex("[^\\p{L}\\p{N}]+")).filter { it.isNotBlank() }
        if (terms.isEmpty()) return emptyList()
        val match = terms.joinToString(" ") { "${it.replace("\"", "")}*" }
        val langClause = if (lang != null) " AND l.lang=?" else ""
        val args = if (lang != null) arrayOf(match, lang.code) else arrayOf(match)
        val rows = query(
            "SELECT l.id, l.lang, l.lemma, l.lemma_accented, l.pos, l.glosses_es, l.cefr, l.freq_rank, l.irregular, l.status " +
                "FROM search_fts s JOIN lexeme l ON l.id = s.lexeme_id WHERE search_fts MATCH ?$langClause ORDER BY l.freq_rank LIMIT $limit",
            args, ::rowOf
        )
        // Coincidencias exactas de lema o forma primero
        val q = normalize(text).trim()
        return rows.sortedBy { r -> if (normalize(r.lemma) == q) 0 else 1 }
    }

    // ------------------------------------------------------------------ gramática
    fun topics(lang: Lang): List<GrammarTopicRow> = query(
        "SELECT id, lang, title, cefr, is_difficulty, status FROM grammar_topic WHERE lang=? ORDER BY cefr, ord", arrayOf(lang.code)
    ) { GrammarTopicRow(it.str("id")!!, Lang.of(it.str("lang")!!), it.str("title")!!, it.str("cefr")!!, it.int("is_difficulty") == 1, Status.of(it.str("status"))) }

    fun topic(id: String): GrammarTopic? = query("SELECT * FROM grammar_topic WHERE id=?", arrayOf(id)) { c ->
        val errs = JSONArray(c.str("common_errors") ?: "[]")
        GrammarTopic(
            id = id, lang = Lang.of(c.str("lang")!!), title = c.str("title")!!, cefr = c.str("cefr")!!, isDifficulty = c.int("is_difficulty") == 1,
            skills = jsonList(c.str("skills")), body = c.str("body_md") ?: "",
            errors = List(errs.length()) { i -> errs.getJSONObject(i).let { CommonError(it.getString("wrong"), it.getString("right"), it.getString("why")) } },
            examples = emptyList(), tables = emptyList(), related = jsonList(c.str("related_lexemes")),
            exams = jsonList(c.str("exam_competences")), refs = jsonList(c.str("refs")), status = Status.of(c.str("status")),
        )
    }.firstOrNull()?.let { t ->
        val tables = query(
            "SELECT g.* FROM topic_table tt JOIN grammar_table g ON g.id = tt.table_id WHERE tt.topic_id=? ORDER BY tt.ord", arrayOf(id), ::tableOf
        )
        t.copy(examples = examples(id), tables = tables)
    }

    fun tablesForLexeme(lexemeId: String): List<GrammarTable> =
        query("SELECT * FROM grammar_table WHERE model_lexeme=?", arrayOf(lexemeId), ::tableOf)

    private fun tableOf(c: Cursor): GrammarTable {
        val rows = JSONArray(c.str("rows") ?: "[]")
        return GrammarTable(
            id = c.str("id")!!, title = c.str("title")!!, columns = jsonList(c.str("columns")),
            rows = List(rows.length()) { i ->
                val r = rows.getJSONObject(i)
                val irr = r.optJSONArray("irregular_cells")
                TableRow(r.getString("label"), jsonList(r.getJSONArray("cells").toString()), if (irr == null) emptySet() else List(irr.length()) { irr.getInt(it) }.toSet())
            },
            note = c.str("note"), status = Status.of(c.str("status")),
        )
    }

    fun preps(lang: Lang): List<PrepGov> = query("SELECT * FROM prep_gov WHERE lang=? ORDER BY preposition", arrayOf(lang.code)) { c ->
        val ex = JSONArray(c.str("examples") ?: "[]")
        PrepGov(
            c.str("id")!!, c.str("preposition")!!, c.str("gov_case")!!, c.str("meaning_es")!!, c.str("note"),
            List(ex.length()) { i -> ex.getJSONObject(i).let { it.getString("text") to it.getString("es") } },
        )
    }

    fun expressions(lang: Lang): List<Expression> = query(
        "SELECT * FROM expression WHERE lang=? ORDER BY kind, text", arrayOf(lang.code)
    ) { c ->
        val prov = JSONObject(c.str("provenance") ?: "{}")
        val ex = prov.optJSONObject("example")
        Expression(
            c.str("id")!!, c.str("kind")!!, c.str("text")!!, c.str("translit"), c.str("literal_es")!!, c.str("meaning_es")!!,
            c.str("register"), ex?.optString("text"), ex?.optString("es"), Status.of(c.str("status")),
        )
    }

    // ------------------------------------------------------------------ estudio y cuestionarios (fase 5)
    private val rowCols = "l.id, l.lang, l.lemma, l.lemma_accented, l.pos, l.glosses_es, l.cefr, l.freq_rank, l.irregular, l.status"

    /** Lexemas por orden de frecuencia (opcionalmente hasta un nivel) para introducir palabras nuevas. */
    fun studyCandidates(lang: Lang, maxLevel: String?, limit: Int = 6000): List<LexemeRow> {
        val levels = levelsUpTo(maxLevel)
        val lv = if (levels == null) "" else " AND l.cefr IN (${levels.joinToString(",") { "'$it'" }})"
        return query("SELECT $rowCols FROM lexeme l WHERE l.lang=?$lv ORDER BY l.freq_rank LIMIT $limit", arrayOf(lang.code), ::rowOf)
    }

    /** Selección aleatoria con filtros, para cuestionarios y distractores. */
    fun randomRows(
        lang: Lang, n: Int, pos: String? = null, levels: List<String>? = null, category: String? = null,
        needForms: Boolean = false, needGender: Boolean = false, needAspectPair: Boolean = false, exclude: Collection<String> = emptyList(),
    ): List<LexemeRow> {
        val w = StringBuilder("l.lang=?")
        val args = mutableListOf(lang.code)
        pos?.let { w.append(" AND l.pos=?"); args.add(it) }
        if (!levels.isNullOrEmpty()) w.append(" AND l.cefr IN (${levels.joinToString(",") { "'$it'" }})")
        category?.let { w.append(" AND l.id IN (SELECT lexeme_id FROM lexeme_category WHERE category=?)"); args.add(it) }
        if (needForms) w.append(" AND EXISTS (SELECT 1 FROM form f WHERE f.lexeme_id=l.id)")
        if (needGender) w.append(" AND l.gender IN ('m','f','n')")
        if (needAspectPair) w.append(" AND l.aspect IN ('ipfv','pfv') AND l.aspect_partner IS NOT NULL AND l.aspect_partner<>''")
        if (exclude.isNotEmpty()) w.append(" AND l.id NOT IN (${exclude.joinToString(",") { "'" + it.replace("'", "''") + "'" }})")
        return query("SELECT $rowCols FROM lexeme l WHERE $w ORDER BY RANDOM() LIMIT $n", args.toTypedArray(), ::rowOf)
    }

    /** Distractores: palabras de la misma categoría gramatical y frecuencia parecida, con glosa distinta. */
    fun distractors(target: LexemeRow, n: Int): List<LexemeRow> {
        val lo = (target.rank - 600).coerceAtLeast(0)
        val hi = target.rank + 600
        val rows = query(
            "SELECT $rowCols FROM lexeme l WHERE l.lang=? AND l.pos=? AND l.id<>? AND l.freq_rank BETWEEN ? AND ? ORDER BY RANDOM() LIMIT ${n * 4}",
            arrayOf(target.lang.code, target.pos, target.id, lo.toString(), hi.toString()), ::rowOf
        )
        val g = normalize(target.gloss)
        return rows.filter { normalize(it.gloss) != g && normalize(it.lemma) != normalize(target.lemma) }
            .distinctBy { normalize(it.gloss) }.take(n)
    }

    /** Lemas que comparten una glosa exacta (sinónimos aceptables en los ejercicios de producción). */
    fun lemmasWithGloss(lang: Lang, gloss: String): List<String> {
        if (gloss.isBlank()) return emptyList()
        val needle = "%\"" + gloss.replace("%", "").replace("_", "") + "\"%"
        return query("SELECT lemma FROM lexeme WHERE lang=? AND glosses_es LIKE ? LIMIT 8", arrayOf(lang.code, needle)) { it.getString(0) }
    }

    fun row(id: String): LexemeRow? = query("SELECT $rowCols FROM lexeme l WHERE l.id=?", arrayOf(id), ::rowOf).firstOrNull()

    fun lexemeGender(id: String): String? = query("SELECT gender FROM lexeme WHERE id=?", arrayOf(id)) { it.str("gender") }.firstOrNull()

    data class TopicError(val topicId: String, val topicTitle: String, val cefr: String, val index: Int, val error: CommonError)

    /** Errores frecuentes de los temas de gramática, que sirven de ejercicios de elección. */
    fun grammarErrors(lang: Lang, levels: List<String>? = null, topicId: String? = null): List<TopicError> {
        val w = StringBuilder("lang=?")
        val args = mutableListOf(lang.code)
        if (!levels.isNullOrEmpty()) w.append(" AND cefr IN (${levels.joinToString(",") { "'$it'" }})")
        topicId?.let { w.append(" AND id=?"); args.add(it) }
        return query("SELECT id, title, cefr, common_errors FROM grammar_topic WHERE $w ORDER BY cefr, ord", args.toTypedArray()) { c ->
            val arr = JSONArray(c.str("common_errors") ?: "[]")
            List(arr.length()) { i ->
                val o = arr.getJSONObject(i)
                TopicError(c.str("id")!!, c.str("title")!!, c.str("cefr")!!, i, CommonError(o.getString("wrong"), o.getString("right"), o.getString("why")))
            }
        }.flatten()
    }

    fun topicRow(id: String): GrammarTopicRow? = query("SELECT id, lang, title, cefr, is_difficulty, status FROM grammar_topic WHERE id=?", arrayOf(id)) {
        GrammarTopicRow(it.str("id")!!, Lang.of(it.str("lang")!!), it.str("title")!!, it.str("cefr")!!, it.int("is_difficulty") == 1, Status.of(it.str("status")))
    }.firstOrNull()

    fun expression(id: String): Expression? = expressions(Lang.of(id.substringBefore(":"))).firstOrNull { it.id == id }

    // ------------------------------------------------------------------ exámenes (fase 7)
    fun exams(lang: Lang): List<Exam> = query("SELECT data, status FROM exam WHERE lang=? ORDER BY ord", arrayOf(lang.code)) {
        examOf(JSONObject(it.getString(0)), Status.of(it.getString(1)))
    }

    fun exam(id: String): Exam? = query("SELECT data, status FROM exam WHERE id=?", arrayOf(id)) {
        examOf(JSONObject(it.getString(0)), Status.of(it.getString(1)))
    }.firstOrNull()

    private fun examOf(o: JSONObject, status: Status): Exam {
        val secs = o.getJSONArray("sections")
        val help = o.optJSONObject("skill_help")
        val src = o.optJSONArray("sources") ?: JSONArray()
        return Exam(
            id = o.getString("id"), lang = Lang.of(o.getString("lang")), cefr = o.getString("cefr"), name = o.getString("name"),
            org = o.optString("org"), summary = o.optString("summary"),
            sections = List(secs.length()) { i ->
                secs.getJSONObject(i).let { ExamSection(it.getString("name"), it.getString("skill"), it.optString("duration"), it.optString("points"), it.optString("notes")) }
            },
            writtenTotal = o.optString("written_total"), passRule = o.optString("pass_rule"),
            lexicalMinimum = if (o.isNull("lexical_minimum")) null else o.optString("lexical_minimum").ifBlank { null },
            sources = List(src.length()) { src.getString(it) },
            skillHelp = help?.keys()?.asSequence()?.associateWith { help.getString(it) } ?: emptyMap(),
            status = status,
        )
    }

    /** Temas cuyo campo de competencias de examen menciona el nombre corto del examen y el nivel (p. ej. «DELF B1»). */
    fun topicsForExam(lang: Lang, cefr: String): List<GrammarTopicRow> {
        val all = topics(lang)
        val comps = query("SELECT id, exam_competences FROM grammar_topic WHERE lang=?", arrayOf(lang.code)) { it.getString(0) to (it.getString(1) ?: "[]") }.toMap()
        val gr = cefr
        return all.filter { t -> t.cefr == cefr || Regex("(^|[^A-Z])${gr}([^0-9]|$)").containsMatchIn(comps[t.id].orEmpty()) }
            .sortedWith(compareBy({ LEVELS.indexOf(it.cefr) }, { !it.isDifficulty }))
    }

    /** Número de lexemas por nivel MCER orientativo. */
    fun levelCounts(lang: Lang): Map<String, Int> =
        query("SELECT cefr, COUNT(*) FROM lexeme WHERE lang=? GROUP BY cefr", arrayOf(lang.code)) { (it.getString(0) ?: "—") to it.getInt(1) }.toMap()

    fun topicLevelCounts(lang: Lang): Map<String, Int> =
        query("SELECT cefr, COUNT(*) FROM grammar_topic WHERE lang=? GROUP BY cefr", arrayOf(lang.code)) { it.getString(0) to it.getInt(1) }.toMap()

    /** Ids de lexemas por nivel, para calcular la cobertura del progreso. */
    fun lexemeIdsByLevel(lang: Lang): Map<String, List<String>> =
        query("SELECT cefr, id FROM lexeme WHERE lang=?", arrayOf(lang.code)) { (it.getString(0) ?: "—") to it.getString(1) }
            .groupBy({ it.first }, { it.second })

    fun topicIdsByLevel(lang: Lang): Map<String, List<String>> =
        query("SELECT cefr, id FROM grammar_topic WHERE lang=?", arrayOf(lang.code)) { it.getString(0) to it.getString(1) }
            .groupBy({ it.first }, { it.second })

    companion object {
        val LEVELS = listOf("A1", "A2", "B1", "B2", "C1")

        /** Niveles hasta [max] incluido; null = todos. */
        fun levelsUpTo(max: String?): List<String>? =
            if (max == null || max == "ALL") null else LEVELS.take(LEVELS.indexOf(max).coerceAtLeast(0) + 1)

        /** Misma normalización que el generador de la base de datos (tools/build_db.py: plain). */
        fun normalize(s: String): String =
            Normalizer.normalize(s.lowercase(), Normalizer.Form.NFD)
                .replace(Regex("\\p{Mn}+"), "")
                .let { Normalizer.normalize(it, Normalizer.Form.NFC) }
                .replace('ё', 'е').replace('ς', 'σ')
    }
}
