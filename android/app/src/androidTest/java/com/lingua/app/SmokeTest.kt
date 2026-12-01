package com.lingua.app

import android.graphics.Bitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.hasTestTag
import androidx.compose.ui.test.hasClickAction
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onAllNodesWithText
import androidx.compose.ui.test.onFirst
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onAllNodesWithContentDescription
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.printToLog
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performSemanticsAction
import androidx.compose.ui.semantics.SemanticsActions
import androidx.compose.ui.test.performScrollToNode
import androidx.compose.ui.test.performScrollToKey
import androidx.compose.ui.test.performScrollToIndex
import androidx.compose.ui.test.performTextInput
import androidx.compose.ui.test.performTextClearance
import androidx.compose.ui.test.performScrollTo
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.hasScrollAction
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Lang
import com.lingua.app.data.LexiconFilter
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import java.io.File

@RunWith(AndroidJUnit4::class)
class RepositoryTest {
    private val repo = ContentRepository(InstrumentationRegistry.getInstrumentation().targetContext)

    @Test fun countsPerLanguage() {
        Lang.entries.forEach { assertTrue(repo.lexemes(it, LexiconFilter()).size >= 4800) }
        Lang.entries.forEach { assertTrue(repo.expressions(it).size >= 80) }
    }

    @Test fun searchByInflectedFormAndGloss() {
        assertEquals("дочь", repo.search("дочери").first().lemma)
        assertEquals("γράφω", repo.search("εγραψα").first().lemma)
        assertEquals("œil", repo.search("yeux").first().lemma)
        assertTrue(repo.search("hermana").map { it.lemma }.containsAll(listOf("αδερφή", "сестра", "sœur")))
    }

    @Test fun lexemeDetailAndGrammar() {
        val id = repo.findByLemma(Lang.RU, "мать")!!
        val lx = repo.lexeme(id)!!
        assertTrue(lx.forms.any { it.form == "ма́терью" })
        val topics = repo.topics(Lang.EL)
        assertTrue(topics.size >= 44)
        assertTrue(Lang.entries.all { repo.topics(it).count { t -> t.isDifficulty } >= 20 })
        assertTrue(repo.topic(topics.first().id)!!.tables.isNotEmpty())
        assertTrue(Lang.entries.all { repo.topics(it).size >= 48 })
    }

    @Test fun examsPerLanguage() {
        Lang.entries.forEach { l ->
            val ex = repo.exams(l)
            assertEquals(5, ex.size)
            assertEquals(ContentRepository.LEVELS, ex.map { it.cefr })
            ex.forEach { e ->
                assertTrue(e.sections.size >= 4)
                assertTrue(e.passRule.isNotBlank())
                assertTrue(e.sources.isNotEmpty())
                assertTrue(repo.topicsForExam(l, e.cefr).isNotEmpty())
            }
        }
        assertTrue(repo.exam("ru:trki-1")!!.sections.first().points == "165")
    }
}

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class UiSmokeTest {
    @get:Rule val rule = createAndroidComposeRule<MainActivity>()

    // AGP recoge este directorio tras las pruebas (build/outputs/connected_android_test_additional_output)
    private val shots: File by lazy {
        val d = InstrumentationRegistry.getArguments().getString("additionalTestOutputDir")
        (if (d != null) File(d) else File(InstrumentationRegistry.getInstrumentation().targetContext.getExternalFilesDir(null), "shots")).apply { mkdirs() }
    }

    private fun scrollListTo(text: String, key: String) {
        rule.waitUntil(15_000) { rule.onAllNodes(hasTestTag("list")).fetchSemanticsNodes().isNotEmpty() }
        rule.waitUntil(15_000) { runCatching { rule.onNode(hasTestTag("list")).performScrollToKey(key) }.isSuccess }
        rule.waitUntil(5_000) { rule.onAllNodesWithText(text).fetchSemanticsNodes().isNotEmpty() }
    }

    private fun shot(name: String) {
        rule.waitForIdle()
        val bmp = rule.onRoot().captureToImage().asAndroidBitmap()
        File(shots, "$name.png").outputStream().use { bmp.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    private var step = 0

    private fun waitText(t: String, ms: Long = 15_000) {
        try {
            rule.waitUntil(ms) { rule.onAllNodesWithText(t, substring = true, useUnmergedTree = true).fetchSemanticsNodes().isNotEmpty() }
        } catch (e: Throwable) {
            runCatching { shot("FAIL_${step}_" + t.filter { it.isLetterOrDigit() }.take(20)) }
            rule.onRoot(useUnmergedTree = true).printToLog("LINGUA_TREE")
            throw AssertionError("No apareció «$t» (paso $step)", e)
        }
        step++
    }

    @Test fun navigateMainScreens() {
        rule.waitForIdle()
        shot("00_arranque")
        waitText("Lingua ·")
        rule.onAllNodesWithText("Ελληνικά").onFirst().performClick()  // otra prueba puede haber dejado otro idioma
        waitText("Lingua · Griego")
        shot("01_inicio")

        rule.onNodeWithTag("tab_lexicon").performClick()
        waitText(" palabras")
        shot("02a_lexico_inicio")
        scrollListTo("άνθρωπος", "el:άνθρωπος:noun:1")
        shot("02_lexico_el")
        rule.onAllNodesWithText("άνθρωπος").onFirst().performClick()
        waitText("Declinación")
        shot("03_ficha_anthropos")
        rule.onNodeWithTag("tab_home").performClick()
        waitText("Lingua ·")
        rule.onAllNodesWithText("Русский").onFirst().performClick()
        waitText("Lingua · Ruso")
        rule.onNodeWithTag("tab_lexicon").performClick()
        waitText("Léxico · Ruso")
        scrollListTo("челове́к", "ru:человек:noun:1")
        rule.onAllNodesWithText("челове́к").onFirst().performClick()
        waitText("Declinación")
        shot("04_ficha_chelovek")
        rule.onAllNodesWithText("Declinación").onFirst().performScrollTo()
        shot("04b_declinacion_chelovek")
        rule.onNodeWithContentDescription("Atrás").performClick()

        rule.onNodeWithTag("tab_grammar").performClick()
        waitText("Gramática · Ruso")
        rule.onAllNodesWithText("Alfabeto cirílico", substring = true).onFirst().performClick()
        waitText("Errores frecuentes", 15_000)
        shot("05_tema_alfabeto")

        rule.onNodeWithTag("tab_home").performClick()
        waitText("Lingua ·")
        rule.onAllNodesWithContentDescription("Buscar").onFirst().performClick()
        rule.waitUntil(10_000) { rule.onAllNodes(hasSetTextAction()).fetchSemanticsNodes().isNotEmpty() }
        rule.onAllNodes(hasSetTextAction()).onFirst().performTextInput("hermana")
        waitText("sœur")
        shot("06_buscar_hermana")
        rule.onNodeWithTag("tab_home").performClick()
        waitText("Lingua ·")
        rule.onAllNodesWithText("Ελληνικά").onFirst().performClick()
        waitText("Lingua · Griego")
        rule.onNodeWithTag("tab_lexicon").performClick()
        waitText("Léxico · Griego")
        scrollListTo("γράφω", "el:γράφω:verb:1")
        rule.onAllNodesWithText("γράφω").onFirst().performClick()
        waitText("Aoristo")
        rule.onAllNodesWithText("Aoristo (pasado puntual)").onFirst().performScrollTo()
        shot("06b_grafo_aoristo")
        rule.onAllNodesWithText("Voz pasiva · aoristo").onFirst().performScrollTo()
        shot("06c_grafo_pasiva")
        rule.onNodeWithContentDescription("Atrás").performClick()

        rule.onNodeWithTag("tab_settings").performClick()
        waitText("Tamaño de letra")
        rule.onAllNodesWithText("Oscuro").onFirst().performClick()
        rule.waitForIdle()
        shot("07_ajustes_oscuro")

        rule.onNodeWithTag("tab_home").performClick()
        rule.onAllNodesWithText("Français").onFirst().performClick()
        waitText("Lingua · Francés")
        rule.onNodeWithTag("tab_lexicon").performClick()
        waitText("Léxico · Francés")
        scrollListTo("être", "fr:être:verb:1")
        rule.onAllNodesWithText("être").onFirst().performClick()
        waitText("Presente")
        shot("08_ficha_etre_oscuro")
        rule.onAllNodesWithText("Subjuntivo presente").onFirst().performScrollTo()
        shot("09_etre_subjuntivo")
        rule.onNodeWithTag("tab_home").performClick()
        waitText("Lingua ·")
        rule.onNodeWithTag("home_list").performScrollToNode(hasText("Expresiones y refranes"))
        // acción semántica: en pantallas pequeñas la tarjeta puede quedar medio tapada por la barra superior
        rule.onAllNodesWithText("Expresiones y refranes").onFirst().performSemanticsAction(SemanticsActions.OnClick)
        waitText("Colocaciones")
        rule.onAllNodesWithText("Refranes").onFirst().performClick()
        waitText("Refrán")
        shot("10_expresiones_fr")
    }
}

@OptIn(ExperimentalTestApi::class)
@RunWith(AndroidJUnit4::class)
class PracticeFlowTest {
    @get:Rule val rule = createAndroidComposeRule<MainActivity>()

    private val shots: File by lazy {
        val d = InstrumentationRegistry.getArguments().getString("additionalTestOutputDir")
        (if (d != null) File(d) else File(InstrumentationRegistry.getInstrumentation().targetContext.getExternalFilesDir(null), "shots")).apply { mkdirs() }
    }

    private fun shot(name: String) {
        rule.waitForIdle()
        val bmp = rule.onRoot().captureToImage().asAndroidBitmap()
        File(shots, "$name.png").outputStream().use { bmp.compress(Bitmap.CompressFormat.PNG, 100, it) }
    }

    private fun exists(tag: String) = rule.onAllNodes(hasTestTag(tag)).fetchSemanticsNodes().isNotEmpty()

    private fun waitTag(vararg tags: String, ms: Long = 20_000) {
        try {
            rule.waitUntil(ms) { tags.any { exists(it) } }
        } catch (e: Throwable) {
            runCatching { shot("FAIL_tag_" + tags.joinToString("_")) }
            rule.onRoot(useUnmergedTree = true).printToLog("LINGUA_TREE")
            throw AssertionError("No apareció ninguna de ${tags.toList()}", e)
        }
    }

    private fun tap(tag: String) {
        rule.onNodeWithTag(tag).performScrollTo().performClick()
        rule.waitForIdle()
    }

    /** Responde el ejercicio visible sea del tipo que sea (opción, escritura o tarjeta). */
    private fun answerCurrent() {
        waitTag("option_0", "answer_field", "reveal")
        when {
            exists("option_0") -> tap("option_0")
            exists("answer_field") -> {
                rule.onNodeWithTag("answer_field").performScrollTo().performTextInput("x")
                tap("check")
            }
            else -> tap("reveal")
        }
    }

    private fun openFromPractice(tag: String? = null, text: String? = null) {
        rule.onNodeWithTag("tab_practice").performClick()
        waitTag("practice_list")
        val m = if (tag != null) hasTestTag(tag) else hasText(text!!)
        rule.onNodeWithTag("practice_list").performScrollToNode(m)
        rule.onNode(m).performSemanticsAction(SemanticsActions.OnClick)
        rule.waitForIdle()
    }

    @Test fun reviewQuizProgressAndExams() {
        rule.waitUntil(20_000) { rule.onAllNodesWithText("Lingua ·", substring = true).fetchSemanticsNodes().isNotEmpty() }
        rule.onAllNodesWithText("Français").onFirst().performClick()
        rule.onNodeWithTag("tab_practice").performClick()
        waitTag("practice_list")
        shot("20_practicar")

        // Repaso espaciado: se introducen palabras nuevas y se califican
        tap("start_review")
        waitTag("exercise_prompt", "review_done")
        shot("21_repaso_pregunta")
        var n = 0
        while (n < 6 && !exists("review_done")) {
            answerCurrent()
            waitTag("grade_GOOD")
            if (n == 0) shot("22_repaso_respuesta")
            tap("grade_GOOD")
            waitTag("exercise_prompt", "review_done")
            n++
        }
        assertTrue(n > 0)
        rule.onNodeWithContentDescription("Atrás").performClick()

        // Examencillo de significado completo
        openFromPractice(tag = "quiz_meaning")
        waitTag("quiz_start")
        shot("23_quiz_config")
        tap("quiz_start")
        var q = 0
        while (!exists("quiz_result") && q < 40) {
            answerCurrent()
            if (q == 0) shot("24_quiz_pregunta")
            waitTag("quiz_next")
            tap("quiz_next")
            waitTag("quiz_result", "option_0", "answer_field", "reveal")
            q++
        }
        waitTag("quiz_result")
        shot("25_quiz_resultado")
        rule.onNodeWithContentDescription("Atrás").performClick()
        rule.onNodeWithContentDescription("Atrás").performClick()

        // Progreso
        openFromPractice(text = "Progreso y estadísticas")
        waitTag("progress_screen")
        rule.waitUntil(20_000) { rule.onAllNodesWithText("Resumen").fetchSemanticsNodes().isNotEmpty() }
        shot("26_progreso")
        rule.onNodeWithTag("export").performScrollTo()
        shot("27_progreso_copia")
        rule.onNodeWithContentDescription("Atrás").performClick()

        // Exámenes oficiales
        openFromPractice(text = "Exámenes oficiales y simulacros")
        waitTag("exams_list")
        shot("28_examenes_fr")
        rule.onNodeWithTag("exams_list").performScrollToNode(hasTestTag("exam_B1"))
        rule.onNodeWithTag("exam_B1").performClick()
        waitTag("exam_detail")
        shot("29_examen_delf_b1")
        rule.onNodeWithTag("exam_detail").performScrollToNode(hasText("Cómo se aprueba"))
        shot("30_examen_aprobado")
        rule.onNodeWithTag("exam_detail").performScrollToNode(hasTestTag("exam_mock"))
        rule.onNodeWithTag("exam_mock").performClick()
        repeat(3) {
            answerCurrent()
            if (it == 0) shot("31_simulacro")
            waitTag("quiz_next")
            tap("quiz_next")
        }
        rule.onNodeWithContentDescription("Atrás").performClick()
        rule.onNodeWithContentDescription("Atrás").performClick()
        waitTag("exams_list")
        rule.onNodeWithTag("exams_list").performScrollToIndex(0)
        rule.onAllNodesWithText("Русский").onFirst().performClick()
        rule.waitUntil(15_000) { rule.onAllNodesWithText("ТЭУ", substring = true).fetchSemanticsNodes().isNotEmpty() }
        shot("32_examenes_ru")
    }
}
