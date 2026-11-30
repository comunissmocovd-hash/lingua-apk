package com.lingua.app.srs

import android.content.ContentValues
import android.content.Context
import android.database.Cursor
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import com.lingua.app.data.Lang
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import org.json.JSONArray
import org.json.JSONObject
import java.util.Calendar

/** Tipos de tarjeta de repaso. */
enum class CardKind(val code: String, val label: String, val help: String) {
    REC("rec", "Reconocer", "Ves la palabra y recuerdas su significado"),
    PROD("prod", "Producir", "Ves el significado y escribes la palabra"),
    FORM("form", "Formas", "Escribes una forma flexionada concreta"),
    GENDER("gender", "Género", "Eliges el género del sustantivo"),
    ASPECT("aspect", "Aspecto", "Eliges la pareja aspectual (ruso)"),
    GRAM("gram", "Gramática", "Eliges la frase correcta entre dos"),
    EXPR("expr", "Expresiones", "Recuerdas el significado de una expresión");

    companion object { fun of(c: String) = entries.firstOrNull { it.code == c } ?: REC }
}

data class StoredCard(
    val id: String, val lang: Lang, val kind: CardKind, val ref: String,
    val fsrs: Fsrs.Card, val created: Long, val suspended: Boolean,
)

data class QuizResult(val id: Long, val ts: Long, val lang: Lang, val type: String, val level: String?, val correct: Int, val total: Int, val seconds: Int)

data class LangStats(
    val cards: Int, val newCards: Int, val learning: Int, val review: Int, val mature: Int, val suspended: Int,
    val dueNow: Int, val dueToday: Int, val reviewsToday: Int, val newToday: Int,
    val lexemesInCards: Int, val seenLexemes: Int, val seenTopics: Int, val bookmarks: Int,
    val accuracy30: Double?, val streak: Int, val totalReviews: Int,
)

/**
 * Progreso del usuario en una base SQLite propia (progress.db), separada del contenido de solo lectura.
 * Nada de lo guardado aquí bloquea el acceso al contenido: solo registra lo estudiado.
 */
class ProgressStore(context: Context) : SQLiteOpenHelper(context.applicationContext, "progress.db", null, 1) {

    /** Se incrementa con cada cambio para que las pantallas se refresquen. */
    private val _version = MutableStateFlow(0L)
    val version: StateFlow<Long> = _version
    private fun bump() { _version.value = _version.value + 1 }

    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("""CREATE TABLE card (
            id TEXT PRIMARY KEY, lang TEXT NOT NULL, kind TEXT NOT NULL, ref TEXT NOT NULL,
            state INTEGER NOT NULL, due INTEGER NOT NULL, stability REAL NOT NULL, difficulty REAL NOT NULL,
            reps INTEGER NOT NULL, lapses INTEGER NOT NULL, step INTEGER NOT NULL, last_review INTEGER NOT NULL,
            created INTEGER NOT NULL, suspended INTEGER NOT NULL DEFAULT 0)""")
        db.execSQL("CREATE INDEX card_due ON card(lang, suspended, state, due)")
        db.execSQL("CREATE INDEX card_ref ON card(ref)")
        db.execSQL("""CREATE TABLE review (
            id INTEGER PRIMARY KEY AUTOINCREMENT, card_id TEXT NOT NULL, lang TEXT NOT NULL, ts INTEGER NOT NULL,
            rating INTEGER NOT NULL, state_before INTEGER NOT NULL, elapsed REAL NOT NULL, scheduled REAL NOT NULL, ms INTEGER NOT NULL)""")
        db.execSQL("CREATE INDEX review_ts ON review(lang, ts)")
        db.execSQL("""CREATE TABLE seen (
            id TEXT PRIMARY KEY, lang TEXT NOT NULL, kind TEXT NOT NULL, first_ts INTEGER NOT NULL, last_ts INTEGER NOT NULL, count INTEGER NOT NULL)""")
        db.execSQL("CREATE TABLE bookmark (id TEXT PRIMARY KEY, lang TEXT NOT NULL, kind TEXT NOT NULL, ts INTEGER NOT NULL)")
        db.execSQL("""CREATE TABLE quiz_result (
            id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, lang TEXT NOT NULL, type TEXT NOT NULL, level TEXT,
            correct INTEGER NOT NULL, total INTEGER NOT NULL, seconds INTEGER NOT NULL)""")
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        // versión 1: sin migraciones todavía
    }

    // ------------------------------------------------------------------ utilidades
    private inline fun <T> q(sql: String, args: Array<String> = emptyArray(), map: (Cursor) -> T): List<T> =
        readableDatabase.rawQuery(sql, args).use { c -> buildList { while (c.moveToNext()) add(map(c)) } }

    private fun int(sql: String, vararg args: String): Int = q(sql, arrayOf(*args)) { it.getInt(0) }.firstOrNull() ?: 0

    private fun cardOf(c: Cursor) = StoredCard(
        id = c.getString(0), lang = Lang.of(c.getString(1)), kind = CardKind.of(c.getString(2)), ref = c.getString(3),
        fsrs = Fsrs.Card(Fsrs.State.of(c.getInt(4)), c.getLong(5), c.getDouble(6), c.getDouble(7), c.getInt(8), c.getInt(9), c.getInt(10), c.getLong(11)),
        created = c.getLong(12), suspended = c.getInt(13) == 1,
    )

    private val cardCols = "id, lang, kind, ref, state, due, stability, difficulty, reps, lapses, step, last_review, created, suspended"

    companion object {
        fun cardId(kind: CardKind, ref: String) = "${kind.code}|$ref"

        /** Comienzo del día local (las sesiones «de hoy» se cuentan desde la medianoche). */
        fun startOfDay(now: Long = System.currentTimeMillis()): Long = Calendar.getInstance().run {
            timeInMillis = now; set(Calendar.HOUR_OF_DAY, 0); set(Calendar.MINUTE, 0); set(Calendar.SECOND, 0); set(Calendar.MILLISECOND, 0); timeInMillis
        }
        fun endOfDay(now: Long = System.currentTimeMillis()) = startOfDay(now) + Fsrs.DAY
    }

    // ------------------------------------------------------------------ tarjetas
    fun card(id: String): StoredCard? = q("SELECT $cardCols FROM card WHERE id=?", arrayOf(id), ::cardOf).firstOrNull()

    fun hasCard(id: String) = int("SELECT COUNT(*) FROM card WHERE id=?", id) > 0

    /** Crea tarjetas nuevas (las existentes se conservan). Devuelve cuántas se añadieron. */
    fun addCards(lang: Lang, items: List<Pair<CardKind, String>>, now: Long = System.currentTimeMillis()): Int {
        var n = 0
        writableDatabase.run {
            beginTransaction()
            try {
                items.forEachIndexed { i, (kind, ref) ->
                    val cv = ContentValues().apply {
                        put("id", cardId(kind, ref)); put("lang", lang.code); put("kind", kind.code); put("ref", ref)
                        put("state", Fsrs.State.NEW.code); put("due", now + i); put("stability", 0.0); put("difficulty", 0.0)
                        put("reps", 0); put("lapses", 0); put("step", 0); put("last_review", 0L); put("created", now + i); put("suspended", 0)
                    }
                    if (insertWithOnConflict("card", null, cv, SQLiteDatabase.CONFLICT_IGNORE) != -1L) n++
                }
                setTransactionSuccessful()
            } finally { endTransaction() }
        }
        if (n > 0) bump()
        return n
    }

    fun saveReview(card: StoredCard, rating: Fsrs.Rating, result: Fsrs.Result, now: Long, ms: Long) {
        writableDatabase.run {
            beginTransaction()
            try {
                val f = result.card
                update("card", ContentValues().apply {
                    put("state", f.state.code); put("due", f.due); put("stability", f.stability); put("difficulty", f.difficulty)
                    put("reps", f.reps); put("lapses", f.lapses); put("step", f.step); put("last_review", f.lastReview)
                }, "id=?", arrayOf(card.id))
                insert("review", null, ContentValues().apply {
                    put("card_id", card.id); put("lang", card.lang.code); put("ts", now); put("rating", rating.value)
                    put("state_before", card.fsrs.state.code); put("elapsed", result.elapsedDays); put("scheduled", result.scheduledDays); put("ms", ms)
                })
                setTransactionSuccessful()
            } finally { endTransaction() }
        }
        bump()
    }

    fun setSuspended(id: String, v: Boolean) {
        writableDatabase.update("card", ContentValues().apply { put("suspended", if (v) 1 else 0) }, "id=?", arrayOf(id)); bump()
    }

    fun deleteCard(id: String) { writableDatabase.delete("card", "id=?", arrayOf(id)); bump() }

    /** Tarjetas ya vistas cuyo repaso vence antes de [until], ordenadas por vencimiento. */
    fun dueCards(lang: Lang, until: Long, limit: Int, kinds: Set<CardKind>): List<StoredCard> {
        val k = kinds.joinToString(",") { "'${it.code}'" }
        return q("SELECT $cardCols FROM card WHERE lang=? AND suspended=0 AND state<>0 AND due<=? AND kind IN ($k) ORDER BY due LIMIT $limit",
            arrayOf(lang.code, until.toString()), ::cardOf)
    }

    /** Tarjetas nuevas en espera, en el orden en que se añadieron (frecuencia). */
    fun newCards(lang: Lang, limit: Int, kinds: Set<CardKind>): List<StoredCard> {
        if (limit <= 0) return emptyList()
        val k = kinds.joinToString(",") { "'${it.code}'" }
        return q("SELECT $cardCols FROM card WHERE lang=? AND suspended=0 AND state=0 AND kind IN ($k) ORDER BY created LIMIT $limit",
            arrayOf(lang.code), ::cardOf)
    }

    fun cardsForRef(ref: String): List<StoredCard> = q("SELECT $cardCols FROM card WHERE ref=?", arrayOf(ref), ::cardOf)

    fun cardsByKind(lang: Lang, kind: CardKind): List<StoredCard> =
        q("SELECT $cardCols FROM card WHERE lang=? AND kind=? ORDER BY due", arrayOf(lang.code, kind.code), ::cardOf)

    /** Identificadores de lexemas con alguna tarjeta (para no volver a proponerlos como nuevos). */
    fun lexemeRefs(lang: Lang): Set<String> =
        q("SELECT DISTINCT ref FROM card WHERE lang=? AND kind IN ('rec','prod','form','gender','aspect')", arrayOf(lang.code)) { it.getString(0) }.toSet()

    fun newIntroducedToday(lang: Lang): Int = int(
        "SELECT COUNT(DISTINCT card_id) FROM review WHERE lang=? AND state_before=0 AND ts>=?", lang.code, startOfDay().toString())

    // ------------------------------------------------------------------ vistos y guardados
    fun markSeen(id: String, lang: Lang, kind: String, now: Long = System.currentTimeMillis()) {
        // Android 8 trae SQLite 3.18, sin UPSERT: se actualiza y, si no existía, se inserta.
        val db = writableDatabase
        db.execSQL("UPDATE seen SET last_ts=?, count=count+1 WHERE id=?", arrayOf<Any>(now, id))
        db.execSQL("INSERT OR IGNORE INTO seen(id, lang, kind, first_ts, last_ts, count) VALUES(?,?,?,?,?,1)", arrayOf<Any>(id, lang.code, kind, now, now))
        bump()
    }

    fun seenIds(lang: Lang, kind: String): Set<String> =
        q("SELECT id FROM seen WHERE lang=? AND kind=?", arrayOf(lang.code, kind)) { it.getString(0) }.toSet()

    fun isBookmarked(id: String) = int("SELECT COUNT(*) FROM bookmark WHERE id=?", id) > 0

    fun toggleBookmark(id: String, lang: Lang, kind: String): Boolean {
        val on = !isBookmarked(id)
        if (on) writableDatabase.insertWithOnConflict("bookmark", null, ContentValues().apply {
            put("id", id); put("lang", lang.code); put("kind", kind); put("ts", System.currentTimeMillis())
        }, SQLiteDatabase.CONFLICT_REPLACE) else writableDatabase.delete("bookmark", "id=?", arrayOf(id))
        bump()
        return on
    }

    fun bookmarks(lang: Lang): List<Pair<String, String>> =
        q("SELECT id, kind FROM bookmark WHERE lang=? ORDER BY ts DESC", arrayOf(lang.code)) { it.getString(0) to it.getString(1) }

    // ------------------------------------------------------------------ resultados de cuestionarios
    fun saveQuiz(lang: Lang, type: String, level: String?, correct: Int, total: Int, seconds: Int) {
        writableDatabase.insert("quiz_result", null, ContentValues().apply {
            put("ts", System.currentTimeMillis()); put("lang", lang.code); put("type", type); put("level", level)
            put("correct", correct); put("total", total); put("seconds", seconds)
        })
        bump()
    }

    fun quizResults(lang: Lang, limit: Int = 50): List<QuizResult> =
        q("SELECT id, ts, lang, type, level, correct, total, seconds FROM quiz_result WHERE lang=? ORDER BY ts DESC LIMIT $limit", arrayOf(lang.code)) {
            QuizResult(it.getLong(0), it.getLong(1), Lang.of(it.getString(2)), it.getString(3), if (it.isNull(4)) null else it.getString(4),
                it.getInt(5), it.getInt(6), it.getInt(7))
        }

    // ------------------------------------------------------------------ estadísticas
    fun stats(lang: Lang, now: Long = System.currentTimeMillis()): LangStats {
        val l = lang.code
        val sod = startOfDay(now)
        val reviews30 = q("SELECT rating FROM review WHERE lang=? AND ts>=? AND state_before=2", arrayOf(l, (now - 30 * Fsrs.DAY).toString())) { it.getInt(0) }
        return LangStats(
            cards = int("SELECT COUNT(*) FROM card WHERE lang=?", l),
            newCards = int("SELECT COUNT(*) FROM card WHERE lang=? AND state=0 AND suspended=0", l),
            learning = int("SELECT COUNT(*) FROM card WHERE lang=? AND state IN (1,3) AND suspended=0", l),
            review = int("SELECT COUNT(*) FROM card WHERE lang=? AND state=2 AND suspended=0", l),
            mature = int("SELECT COUNT(*) FROM card WHERE lang=? AND state=2 AND stability>=21 AND suspended=0", l),
            suspended = int("SELECT COUNT(*) FROM card WHERE lang=? AND suspended=1", l),
            dueNow = int("SELECT COUNT(*) FROM card WHERE lang=? AND suspended=0 AND state<>0 AND due<=?", l, now.toString()),
            dueToday = int("SELECT COUNT(*) FROM card WHERE lang=? AND suspended=0 AND state<>0 AND due<?", l, endOfDay(now).toString()),
            reviewsToday = int("SELECT COUNT(*) FROM review WHERE lang=? AND ts>=?", l, sod.toString()),
            newToday = newIntroducedToday(lang),
            lexemesInCards = int("SELECT COUNT(DISTINCT ref) FROM card WHERE lang=? AND kind IN ('rec','prod')", l),
            seenLexemes = int("SELECT COUNT(*) FROM seen WHERE lang=? AND kind='lexeme'", l),
            seenTopics = int("SELECT COUNT(*) FROM seen WHERE lang=? AND kind='topic'", l),
            bookmarks = int("SELECT COUNT(*) FROM bookmark WHERE lang=?", l),
            accuracy30 = if (reviews30.isEmpty()) null else reviews30.count { it > 1 }.toDouble() / reviews30.size,
            streak = streak(lang, now),
            totalReviews = int("SELECT COUNT(*) FROM review WHERE lang=?", l),
        )
    }

    /** Días consecutivos (hasta hoy o ayer) con al menos un repaso o cuestionario. */
    fun streak(lang: Lang?, now: Long = System.currentTimeMillis()): Int {
        val where = if (lang != null) "WHERE lang='${lang.code}'" else ""
        val days = (q("SELECT ts FROM review $where", emptyArray()) { it.getLong(0) } + q("SELECT ts FROM quiz_result $where", emptyArray()) { it.getLong(0) })
            .map { startOfDay(it) }.toSet()
        var d = startOfDay(now)
        if (d !in days) d -= Fsrs.DAY
        var n = 0
        while (d in days) { n++; d = startOfDay(d - Fsrs.DAY / 2) }
        return n
    }

    /** Repasos por día de los últimos [days] días (índice 0 = hace days-1 días). */
    fun reviewsPerDay(lang: Lang, days: Int = 30, now: Long = System.currentTimeMillis()): List<Int> {
        val start = startOfDay(now) - (days - 1) * Fsrs.DAY
        val out = IntArray(days)
        q("SELECT ts FROM review WHERE lang=? AND ts>=?", arrayOf(lang.code, start.toString())) { it.getLong(0) }.forEach { ts ->
            val i = ((startOfDay(ts) - start + Fsrs.DAY / 2) / Fsrs.DAY).toInt()
            if (i in 0 until days) out[i]++
        }
        return out.toList()
    }

    /** Previsión de repasos para los próximos [days] días. */
    fun forecast(lang: Lang, days: Int = 14, now: Long = System.currentTimeMillis()): List<Int> {
        val start = startOfDay(now)
        val out = IntArray(days)
        q("SELECT due FROM card WHERE lang=? AND suspended=0 AND state<>0 AND due<?", arrayOf(lang.code, (start + days * Fsrs.DAY).toString())) { it.getLong(0) }
            .forEach { due -> out[(((max0(due - start)) / Fsrs.DAY).toInt()).coerceIn(0, days - 1)]++ }
        return out.toList()
    }

    private fun max0(x: Long) = if (x < 0) 0 else x

    /**
     * Situación de cada palabra estudiada: 0 = añadida (aún nueva), 1 = en aprendizaje o repaso, 2 = consolidada (S ≥ 21 d).
     * Se toma el mejor estado de sus tarjetas de vocabulario.
     */
    fun lexemeProgress(lang: Lang): Map<String, Int> =
        q("SELECT ref, MAX(CASE WHEN state=2 AND stability>=21 THEN 2 WHEN state<>0 THEN 1 ELSE 0 END) FROM card " +
            "WHERE lang=? AND kind IN ('rec','prod','form','gender','aspect') GROUP BY ref", arrayOf(lang.code)) { it.getString(0) to it.getInt(1) }.toMap()

    /** Temas con alguna tarjeta de gramática, con el mejor estado (misma escala). */
    fun topicProgress(lang: Lang): Map<String, Int> =
        q("SELECT ref, MAX(CASE WHEN state=2 AND stability>=21 THEN 2 WHEN state<>0 THEN 1 ELSE 0 END) FROM card WHERE lang=? AND kind='gram' GROUP BY ref",
            arrayOf(lang.code)) { it.getString(0).substringBeforeLast("#") to it.getInt(1) }
            .groupBy({ it.first }, { it.second }).mapValues { it.value.max() }

    fun countByKind(lang: Lang): Map<CardKind, Int> =
        q("SELECT kind, COUNT(*) FROM card WHERE lang=? GROUP BY kind", arrayOf(lang.code)) { CardKind.of(it.getString(0)) to it.getInt(1) }.toMap()

    // ------------------------------------------------------------------ copia de seguridad (JSON)
    fun exportJson(settings: JSONObject?): JSONObject {
        fun table(sql: String, cols: List<String>): JSONArray = JSONArray().also { arr ->
            readableDatabase.rawQuery(sql, emptyArray()).use { c ->
                while (c.moveToNext()) {
                    val o = JSONObject()
                    cols.forEachIndexed { i, name ->
                        when (c.getType(i)) {
                            Cursor.FIELD_TYPE_NULL -> o.put(name, JSONObject.NULL)
                            Cursor.FIELD_TYPE_INTEGER -> o.put(name, c.getLong(i))
                            Cursor.FIELD_TYPE_FLOAT -> o.put(name, c.getDouble(i))
                            else -> o.put(name, c.getString(i))
                        }
                    }
                    arr.put(o)
                }
            }
        }
        val cardCols = listOf("id", "lang", "kind", "ref", "state", "due", "stability", "difficulty", "reps", "lapses", "step", "last_review", "created", "suspended")
        val revCols = listOf("card_id", "lang", "ts", "rating", "state_before", "elapsed", "scheduled", "ms")
        val seenCols = listOf("id", "lang", "kind", "first_ts", "last_ts", "count")
        val bmCols = listOf("id", "lang", "kind", "ts")
        val qCols = listOf("ts", "lang", "type", "level", "correct", "total", "seconds")
        return JSONObject().apply {
            put("format", "lingua-progress"); put("version", 1); put("exported_at", System.currentTimeMillis())
            if (settings != null) put("settings", settings)
            put("cards", table("SELECT ${cardCols.joinToString()} FROM card", cardCols))
            put("reviews", table("SELECT ${revCols.joinToString()} FROM review ORDER BY ts", revCols))
            put("seen", table("SELECT ${seenCols.joinToString()} FROM seen", seenCols))
            put("bookmarks", table("SELECT ${bmCols.joinToString()} FROM bookmark", bmCols))
            put("quiz_results", table("SELECT ${qCols.joinToString()} FROM quiz_result ORDER BY ts", qCols))
        }
    }

    data class ImportReport(val cards: Int, val reviews: Int, val seen: Int, val bookmarks: Int, val quizzes: Int)

    /**
     * Importa una copia. Con [replace] se borra antes todo el progreso; si no, se combina:
     * de cada tarjeta se conserva la versión repasada más recientemente y los historiales se unen sin duplicados.
     */
    fun importJson(o: JSONObject, replace: Boolean): ImportReport {
        require(o.optString("format") == "lingua-progress") { "El archivo no es una copia de progreso de Lingua." }
        var nc = 0; var nr = 0; var ns = 0; var nb = 0; var nq = 0
        val db = writableDatabase
        db.beginTransaction()
        try {
            if (replace) listOf("card", "review", "seen", "bookmark", "quiz_result").forEach { db.delete(it, null, null) }
            fun each(key: String, f: (JSONObject) -> Unit) { val a = o.optJSONArray(key) ?: return; for (i in 0 until a.length()) f(a.getJSONObject(i)) }
            each("cards") { c ->
                val id = c.getString("id")
                val existingLast = q("SELECT last_review FROM card WHERE id=?", arrayOf(id)) { it.getLong(0) }.firstOrNull()
                if (existingLast == null || c.optLong("last_review") > existingLast) {
                    db.insertWithOnConflict("card", null, ContentValues().apply {
                        put("id", id); put("lang", c.getString("lang")); put("kind", c.getString("kind")); put("ref", c.getString("ref"))
                        put("state", c.getInt("state")); put("due", c.getLong("due")); put("stability", c.getDouble("stability")); put("difficulty", c.getDouble("difficulty"))
                        put("reps", c.getInt("reps")); put("lapses", c.getInt("lapses")); put("step", c.optInt("step")); put("last_review", c.getLong("last_review"))
                        put("created", c.getLong("created")); put("suspended", c.optInt("suspended"))
                    }, SQLiteDatabase.CONFLICT_REPLACE)
                    nc++
                }
            }
            each("reviews") { r ->
                val dup = int("SELECT COUNT(*) FROM review WHERE card_id=? AND ts=?", r.getString("card_id"), r.getLong("ts").toString()) > 0
                if (!dup) {
                    db.insert("review", null, ContentValues().apply {
                        put("card_id", r.getString("card_id")); put("lang", r.getString("lang")); put("ts", r.getLong("ts")); put("rating", r.getInt("rating"))
                        put("state_before", r.getInt("state_before")); put("elapsed", r.getDouble("elapsed")); put("scheduled", r.getDouble("scheduled")); put("ms", r.optLong("ms"))
                    }); nr++
                }
            }
            each("seen") { s ->
                val sid = s.getString("id")
                db.execSQL("UPDATE seen SET first_ts=min(first_ts, ?), last_ts=max(last_ts, ?), count=max(count, ?) WHERE id=?",
                    arrayOf<Any>(s.getLong("first_ts"), s.getLong("last_ts"), s.getInt("count"), sid))
                db.execSQL("INSERT OR IGNORE INTO seen(id, lang, kind, first_ts, last_ts, count) VALUES(?,?,?,?,?,?)",
                    arrayOf<Any>(sid, s.getString("lang"), s.getString("kind"), s.getLong("first_ts"), s.getLong("last_ts"), s.getInt("count")))
                ns++
            }
            each("bookmarks") { b ->
                db.insertWithOnConflict("bookmark", null, ContentValues().apply {
                    put("id", b.getString("id")); put("lang", b.getString("lang")); put("kind", b.getString("kind")); put("ts", b.getLong("ts"))
                }, SQLiteDatabase.CONFLICT_IGNORE); nb++
            }
            each("quiz_results") { r ->
                val dup = int("SELECT COUNT(*) FROM quiz_result WHERE ts=? AND type=?", r.getLong("ts").toString(), r.getString("type")) > 0
                if (!dup) {
                    db.insert("quiz_result", null, ContentValues().apply {
                        put("ts", r.getLong("ts")); put("lang", r.getString("lang")); put("type", r.getString("type"))
                        put("level", if (r.isNull("level")) null else r.getString("level"))
                        put("correct", r.getInt("correct")); put("total", r.getInt("total")); put("seconds", r.optInt("seconds"))
                    }); nq++
                }
            }
            db.setTransactionSuccessful()
        } finally { db.endTransaction() }
        bump()
        return ImportReport(nc, nr, ns, nb, nq)
    }

    fun resetAll(lang: Lang?) {
        val db = writableDatabase
        if (lang == null) listOf("card", "review", "seen", "bookmark", "quiz_result").forEach { db.delete(it, null, null) }
        else listOf("card", "review", "seen", "bookmark", "quiz_result").forEach { db.delete(it, "lang=?", arrayOf(lang.code)) }
        bump()
    }
}
