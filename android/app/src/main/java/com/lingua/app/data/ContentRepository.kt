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
 * Acceso de solo lectura al contenido empaquetado (assets/content.db.gz, descomprimido en el primer arranque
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
            GZIPInputStream(context.assets.open("content.db.gz").buffered(1 shl 16)).use { input -> tmp.outputStream().use { input.copyTo(it, 1 shl 16) } }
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

    companion object {
        /** Misma normalización que el generador de la base de datos (tools/build_db.py: plain). */
        fun normalize(s: String): String =
            Normalizer.normalize(s.lowercase(), Normalizer.Form.NFD)
                .replace(Regex("\\p{Mn}+"), "")
                .let { Normalizer.normalize(it, Normalizer.Form.NFC) }
                .replace('ё', 'е').replace('ς', 'σ')
    }
}
