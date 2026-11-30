package com.lingua.app.srs

import kotlin.math.exp
import kotlin.math.max
import kotlin.math.min
import kotlin.math.pow
import kotlin.math.roundToLong

/**
 * Planificador de repasos FSRS-4.5 (Free Spaced Repetition Scheduler, J. Ye et al., open-spaced-repetition).
 *
 * Modelo DSR: cada tarjeta tiene dificultad D (1–10) y estabilidad S (días hasta que la probabilidad de recuerdo
 * baja al 90 %). La recuperabilidad tras t días es R(t) = (1 + FACTOR·t/S)^DECAY.
 * Se usan los pesos por defecto publicados para FSRS-4.5 y una fase de aprendizaje con pasos cortos
 * (en minutos) antes de pasar a intervalos en días, como en Anki.
 *
 * Es código puro (sin Android) para poder probarlo con pruebas unitarias en la JVM.
 */
object Fsrs {
    /** Pesos por defecto de FSRS-4.5. */
    val W = doubleArrayOf(
        0.4872, 1.4003, 3.7145, 13.8206, 5.1618, 1.2298, 0.8975, 0.031, 1.6474, 0.1367,
        1.0461, 2.1072, 0.0793, 0.3246, 1.587, 0.2272, 2.8755,
    )
    const val DECAY = -0.5
    const val FACTOR = 19.0 / 81.0
    const val MINUTE = 60_000L
    const val DAY = 86_400_000L

    /** Pasos de aprendizaje y reaprendizaje, en minutos. */
    val LEARNING_STEPS = longArrayOf(1, 10)
    val RELEARNING_STEPS = longArrayOf(10)

    enum class Rating(val value: Int, val label: String) { AGAIN(1, "Otra vez"), HARD(2, "Difícil"), GOOD(3, "Bien"), EASY(4, "Fácil") }

    enum class State(val code: Int) {
        NEW(0), LEARNING(1), REVIEW(2), RELEARNING(3);
        companion object { fun of(c: Int) = entries.firstOrNull { it.code == c } ?: NEW }
    }

    data class Card(
        val state: State = State.NEW,
        val due: Long = 0L,
        val stability: Double = 0.0,
        val difficulty: Double = 0.0,
        val reps: Int = 0,
        val lapses: Int = 0,
        val step: Int = 0,
        val lastReview: Long = 0L,
    )

    data class Result(val card: Card, val scheduledDays: Double, val elapsedDays: Double)

    fun retrievability(elapsedDays: Double, stability: Double): Double =
        if (stability <= 0) 0.0 else (1 + FACTOR * max(0.0, elapsedDays) / stability).pow(DECAY)

    /** Intervalo en días para alcanzar la retención deseada (por defecto 0,9). */
    fun interval(stability: Double, retention: Double = 0.9, maxDays: Int = 36500): Long {
        val i = stability / FACTOR * (retention.pow(1 / DECAY) - 1)
        return min(maxDays.toLong(), max(1L, i.roundToLong()))
    }

    private fun clampD(d: Double) = min(10.0, max(1.0, d))
    private fun initStability(r: Rating) = max(0.1, W[r.value - 1])
    private fun initDifficulty(r: Rating) = clampD(W[4] - (r.value - 3) * W[5])

    private fun nextDifficulty(d: Double, r: Rating): Double {
        val next = d - W[6] * (r.value - 3)
        // reversión a la media hacia la dificultad inicial de «Bien»
        return clampD(W[7] * initDifficulty(Rating.GOOD) + (1 - W[7]) * next)
    }

    private fun recallStability(d: Double, s: Double, rRet: Double, r: Rating): Double {
        val hard = if (r == Rating.HARD) W[15] else 1.0
        val easy = if (r == Rating.EASY) W[16] else 1.0
        return s * (1 + exp(W[8]) * (11 - d) * s.pow(-W[9]) * (exp((1 - rRet) * W[10]) - 1) * hard * easy)
    }

    private fun forgetStability(d: Double, s: Double, rRet: Double): Double =
        W[11] * d.pow(-W[12]) * ((s + 1).pow(W[13]) - 1) * exp((1 - rRet) * W[14])

    /** Aplica una respuesta a la tarjeta en el instante [now] (milisegundos). */
    fun review(card: Card, rating: Rating, now: Long, retention: Double = 0.9): Result {
        val elapsed = if (card.lastReview > 0) (now - card.lastReview).toDouble() / DAY else 0.0
        return when (card.state) {
            State.NEW -> {
                val s = initStability(rating)
                val d = initDifficulty(rating)
                learningStep(Card(State.LEARNING, 0, s, d, card.reps + 1, card.lapses, 0, now), rating, now, LEARNING_STEPS, elapsed, retention, fromNew = true)
            }
            State.LEARNING, State.RELEARNING -> {
                // en la fase de pasos cortos la estabilidad se ajusta suavemente según la respuesta
                val factor = when (rating) { Rating.AGAIN -> 0.8; Rating.HARD -> 0.95; Rating.GOOD -> 1.1; Rating.EASY -> 1.3 }
                val s = max(0.1, card.stability * factor)
                val d = nextDifficulty(card.difficulty, rating)
                val steps = if (card.state == State.LEARNING) LEARNING_STEPS else RELEARNING_STEPS
                learningStep(card.copy(stability = s, difficulty = d, reps = card.reps + 1, lastReview = now), rating, now, steps, elapsed, retention, fromNew = false)
            }
            State.REVIEW -> {
                val rRet = retrievability(elapsed, card.stability)
                val d = nextDifficulty(card.difficulty, rating)
                if (rating == Rating.AGAIN) {
                    val s = min(card.stability, forgetStability(card.difficulty, card.stability, rRet))
                    val c = Card(State.RELEARNING, now + RELEARNING_STEPS[0] * MINUTE, s, d, card.reps + 1, card.lapses + 1, 0, now)
                    Result(c, RELEARNING_STEPS[0] / 1440.0, elapsed)
                } else {
                    val s = recallStability(card.difficulty, card.stability, rRet, rating)
                    var days = interval(s, retention)
                    // garantiza el orden Difícil ≤ Bien ≤ Fácil respecto al intervalo anterior
                    val prev = max(1L, ((card.due - card.lastReview).toDouble() / DAY).roundToLong())
                    if (rating == Rating.HARD) days = max(1L, min(days, prev))
                    if (rating == Rating.GOOD) days = max(days, prev + 1)
                    if (rating == Rating.EASY) days = max(days, prev + 2)
                    Result(Card(State.REVIEW, now + days * DAY, s, d, card.reps + 1, card.lapses, 0, now), days.toDouble(), elapsed)
                }
            }
        }
    }

    private fun learningStep(card: Card, rating: Rating, now: Long, steps: LongArray, elapsed: Double, retention: Double, fromNew: Boolean): Result {
        val step = if (fromNew) 0 else card.step
        return when (rating) {
            Rating.AGAIN -> Result(card.copy(step = 0, due = now + steps[0] * MINUTE), steps[0] / 1440.0, elapsed)
            Rating.HARD -> {
                val m = if (steps.size > 1) (steps[min(step, steps.lastIndex)] + steps[min(step + 1, steps.lastIndex)]) / 2 else steps[0] * 3 / 2
                Result(card.copy(step = step, due = now + m * MINUTE), m / 1440.0, elapsed)
            }
            Rating.GOOD -> {
                val next = step + 1
                if (next < steps.size) Result(card.copy(step = next, due = now + steps[next] * MINUTE), steps[next] / 1440.0, elapsed)
                else graduate(card, now, retention, elapsed, bonus = 0)
            }
            Rating.EASY -> graduate(card, now, retention, elapsed, bonus = 1)
        }
    }

    private fun graduate(card: Card, now: Long, retention: Double, elapsed: Double, bonus: Int): Result {
        val days = interval(card.stability, retention) + bonus
        return Result(card.copy(state = State.REVIEW, step = 0, due = now + days * DAY), days.toDouble(), elapsed)
    }

    /** Vista previa del intervalo de cada botón, para mostrarlo bajo los botones. */
    fun preview(card: Card, now: Long, retention: Double = 0.9): Map<Rating, Double> =
        Rating.entries.associateWith { review(card, it, now, retention).scheduledDays }

    fun formatInterval(days: Double): String = when {
        days < 1.0 / 24 -> "${max(1, (days * 1440).roundToLong())} min"
        days < 1 -> "${(days * 24).roundToLong()} h"
        days < 30 -> "${days.roundToLong()} d"
        days < 365 -> "${oneDecimal(days / 30)} m"
        else -> "${oneDecimal(days / 365)} a"
    }

    private fun oneDecimal(x: Double): String {
        val r = (x * 10).roundToLong()
        return if (r % 10 == 0L) "${r / 10}" else "${r / 10},${r % 10}"
    }

    /** Estimación de días de memoria a largo plazo: tarjetas con S ≥ 21 días se consideran «consolidadas». */
    fun isMature(stability: Double) = stability >= 21.0
}
