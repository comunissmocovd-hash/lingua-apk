package com.lingua.app

import com.lingua.app.data.Lang
import com.lingua.app.srs.ExerciseFactory
import com.lingua.app.srs.Fsrs
import com.lingua.app.srs.Fsrs.Rating
import com.lingua.app.srs.Fsrs.State
import com.lingua.app.srs.Verdict
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

class FsrsTest {
    private val t0 = 1_700_000_000_000L

    @Test fun newCardGoesThroughLearningSteps() {
        val r1 = Fsrs.review(Fsrs.Card(), Rating.GOOD, t0)
        assertEquals(State.LEARNING, r1.card.state)
        assertEquals(t0 + 10 * Fsrs.MINUTE, r1.card.due)
        val r2 = Fsrs.review(r1.card, Rating.GOOD, r1.card.due)
        assertEquals(State.REVIEW, r2.card.state)
        assertTrue(r2.scheduledDays >= 1.0)
    }

    @Test fun easyGraduatesImmediatelyAndAgainRestarts() {
        assertEquals(State.REVIEW, Fsrs.review(Fsrs.Card(), Rating.EASY, t0).card.state)
        val again = Fsrs.review(Fsrs.Card(), Rating.AGAIN, t0)
        assertEquals(State.LEARNING, again.card.state)
        assertEquals(t0 + Fsrs.MINUTE, again.card.due)
    }

    @Test fun reviewIntervalsAreOrdered() {
        var c = Fsrs.review(Fsrs.Card(), Rating.EASY, t0).card
        repeat(4) { c = Fsrs.review(c, Rating.GOOD, c.due).card }
        val p = Fsrs.preview(c, c.due)
        assertTrue(p[Rating.AGAIN]!! < 1.0)
        assertTrue(p[Rating.HARD]!! <= p[Rating.GOOD]!!)
        assertTrue(p[Rating.GOOD]!! < p[Rating.EASY]!!)
        val lapse = Fsrs.review(c, Rating.AGAIN, c.due).card
        assertEquals(State.RELEARNING, lapse.state)
        assertEquals(c.lapses + 1, lapse.lapses)
        assertTrue(lapse.stability <= c.stability)
    }

    @Test fun stabilityGrowsWithSuccessfulReviews() {
        var c = Fsrs.review(Fsrs.Card(), Rating.EASY, t0).card
        var last = c.stability
        repeat(5) {
            c = Fsrs.review(c, Rating.GOOD, c.due).card
            assertTrue(c.stability > last)
            last = c.stability
        }
        assertTrue(Fsrs.isMature(c.stability))
    }

    @Test fun retrievabilityAtIntervalMatchesRetention() {
        val s = 10.0
        val days = Fsrs.interval(s, 0.9)
        assertEquals(10L, days)
        assertEquals(0.9, Fsrs.retrievability(days.toDouble(), s), 0.01)
        assertTrue(Fsrs.interval(s, 0.8) > Fsrs.interval(s, 0.95))
    }

    @Test fun intervalFormatting() {
        assertEquals("10 min", Fsrs.formatInterval(10.0 / 1440))
        assertEquals("3 h", Fsrs.formatInterval(3.0 / 24))
        assertEquals("4 d", Fsrs.formatInterval(4.0))
        assertEquals("1,5 m", Fsrs.formatInterval(45.0))
        assertEquals("2 a", Fsrs.formatInterval(730.0))
    }
}

class AnswerCheckTest {
    @Test fun exactAndCaseInsensitive() {
        assertEquals(Verdict.CORRECT, ExerciseFactory.check("Maison", listOf("maison"), Lang.FR, false))
        assertEquals(Verdict.CORRECT, ExerciseFactory.check(" maison. ", listOf("maison"), Lang.FR, false))
    }

    @Test fun articlesAndPronounsCanBeIgnored() {
        assertEquals(Verdict.CORRECT, ExerciseFactory.check("la maison", listOf("maison"), Lang.FR, true))
        assertEquals(Verdict.CORRECT, ExerciseFactory.check("l'homme", listOf("homme"), Lang.FR, true))
        assertEquals(Verdict.CORRECT, ExerciseFactory.check("το σπίτι", listOf("σπίτι"), Lang.EL, true))
        assertEquals(Verdict.WRONG, ExerciseFactory.check("la maison", listOf("maison"), Lang.FR, false))
    }

    @Test fun missingAccentsAreReportedSeparately() {
        assertEquals(Verdict.ACCENT, ExerciseFactory.check("ete", listOf("été"), Lang.FR, false))
        assertEquals(Verdict.ACCENT, ExerciseFactory.check("σπιτι", listOf("σπίτι"), Lang.EL, false))
    }

    @Test fun russianStressMarksAndYoAreIgnored() {
        assertEquals(Verdict.CORRECT, ExerciseFactory.check("мама", listOf("ма́ма"), Lang.RU, false))
        assertEquals(Verdict.CORRECT, ExerciseFactory.check("еще", listOf("ещё"), Lang.RU, false))
    }

    @Test fun alternativesSeparatedByCommas() {
        assertEquals(Verdict.CORRECT, ExerciseFactory.check("beau", listOf("bel, beau"), Lang.FR, false))
        assertEquals(Verdict.WRONG, ExerciseFactory.check("belle", listOf("bel, beau"), Lang.FR, false))
        assertEquals(Verdict.WRONG, ExerciseFactory.check("", listOf("x"), Lang.FR, false))
    }
}
