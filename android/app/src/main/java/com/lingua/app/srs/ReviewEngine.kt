package com.lingua.app.srs

import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Lang
import com.lingua.app.data.Settings

/**
 * Lógica de una sesión de repaso: arma la cola (aprendizaje pendiente, repasos vencidos y tarjetas nuevas
 * intercaladas), aplica las respuestas con FSRS y vuelve a mostrar en la misma sesión las tarjetas cuyo
 * siguiente paso de aprendizaje cae dentro de unos minutos.
 * No es una clase de interfaz: se llama desde corrutinas en el hilo de E/S.
 */
class ReviewEngine(
    private val store: ProgressStore,
    private val factory: ExerciseFactory,
    private val content: ContentRepository,
    private val lang: Lang,
    private val settings: Settings,
) {
    data class Item(val card: StoredCard, val exercise: Exercise, val shownAt: Long = System.currentTimeMillis())

    private val queue = ArrayDeque<StoredCard>()
    private val later = mutableListOf<StoredCard>()
    private val shownRefs = mutableSetOf<String>()
    var reviewed = 0; private set
    var correct = 0; private set
    var introducedWords = 0; private set
    val remaining: Int get() = queue.size + later.size

    private val kinds: Set<CardKind> get() = settings.studyKinds.map { CardKind.of(it) }.toSet().ifEmpty { CardKind.entries.toSet() }

    /** Prepara la sesión. [extraNew] permite aprender más palabras que el límite diario si se pide expresamente. */
    fun start(extraNew: Int = 0, now: Long = System.currentTimeMillis()) {
        queue.clear(); later.clear(); shownRefs.clear()
        val learning = store.dueCards(lang, now, 500, kinds).filter { it.fsrs.state == Fsrs.State.LEARNING || it.fsrs.state == Fsrs.State.RELEARNING }
        val due = store.dueCards(lang, now, settings.maxReviews, kinds).filter { it.fsrs.state == Fsrs.State.REVIEW }
        val newBudget = (settings.newPerDay - store.newIntroducedToday(lang)).coerceAtLeast(0) + extraNew
        var fresh = store.newCards(lang, newBudget, kinds)
        if (fresh.size < newBudget) {
            introducedWords = introduceWords(newBudget - fresh.size, now)
            fresh = store.newCards(lang, newBudget, kinds)
        }
        // intercalado: cada 3 repasos, una tarjeta nueva
        learning.forEach { queue.add(it) }
        val r = due.iterator()
        val n = fresh.iterator()
        var i = 0
        while (r.hasNext() || n.hasNext()) {
            if (n.hasNext() && (i % 4 == 3 || !r.hasNext())) queue.add(n.next()) else if (r.hasNext()) queue.add(r.next())
            i++
        }
    }

    /** Añade al estudio las siguientes palabras por frecuencia que aún no tienen tarjeta. */
    private fun introduceWords(count: Int, now: Long): Int {
        if (count <= 0) return 0
        val have = store.lexemeRefs(lang)
        val ks = settings.studyKinds
        var added = 0
        for (row in content.studyCandidates(lang, settings.newLevel)) {
            if (added >= count) break
            if (row.id in have) continue
            val lx = content.lexeme(row.id) ?: continue
            val cards = factory.cardsForNewLexeme(lx, ks).ifEmpty { listOf(CardKind.REC to lx.id) }
            if (store.addCards(lang, cards, now + added * 10L) > 0) added++
        }
        return added
    }

    /** Siguiente ejercicio, o null si la sesión ha terminado. */
    fun next(now: Long = System.currentTimeMillis()): Item? {
        while (true) {
            val card = if (queue.isNotEmpty()) {
                // evita mostrar dos tarjetas nuevas de la misma palabra en la misma sesión
                val idx = queue.indexOfFirst { !(it.fsrs.state == Fsrs.State.NEW && it.ref in shownRefs) }
                if (idx < 0) { queue.clear(); continue } // quedan como nuevas para otra sesión
                queue.removeAt(idx)
            } else {
                val soon = later.filter { it.fsrs.due <= now + LEARN_AHEAD }.minByOrNull { it.fsrs.due } ?: return null
                later.remove(soon)
                soon
            }
            val fresh = store.card(card.id) ?: continue
            if (fresh.suspended) continue
            val ex = runCatching { factory.forCard(fresh, settings.showStress) }.getOrNull()
            if (ex == null) {
                // el contenido ya no permite este ejercicio (p. ej. cambió la base de datos): se suspende
                store.setSuspended(fresh.id, true); continue
            }
            shownRefs.add(fresh.ref)
            return Item(fresh, ex, now)
        }
    }

    /** Registra la respuesta y reprograma la tarjeta. */
    fun answer(item: Item, rating: Fsrs.Rating, now: Long = System.currentTimeMillis()) {
        val before = item.card.fsrs
        val result = Fsrs.review(before, rating, now, settings.retention.toDouble())
        store.saveReview(item.card, rating, result, now, (now - item.shownAt).coerceAtLeast(0))
        reviewed++
        if (rating != Fsrs.Rating.AGAIN) correct++
        val updated = item.card.copy(fsrs = result.card)
        if (result.card.state != Fsrs.State.REVIEW && result.card.due <= now + 60 * Fsrs.MINUTE) later.add(updated)
        // al graduarse el reconocimiento de una palabra se abren la producción y las formas
        if (item.card.kind == CardKind.REC && before.state != Fsrs.State.REVIEW && result.card.state == Fsrs.State.REVIEW) {
            content.lexeme(item.card.ref)?.let { lx -> store.addCards(lang, factory.followUpCards(lx, settings.studyKinds), now) }
        }
    }

    fun preview(item: Item, now: Long = System.currentTimeMillis()) = Fsrs.preview(item.card.fsrs, now, settings.retention.toDouble())

    companion object {
        /** Margen para mostrar antes de tiempo tarjetas en aprendizaje cuando ya no queda nada más. */
        const val LEARN_AHEAD = 20 * Fsrs.MINUTE
    }
}
