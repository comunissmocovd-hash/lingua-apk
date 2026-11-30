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
import androidx.compose.ui.test.onRoot
import androidx.compose.ui.test.printToLog
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performScrollToNode
import androidx.compose.ui.test.performScrollToKey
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
        Lang.entries.forEach { assertTrue(repo.expressions(it).size >= 85) }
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

        rule.onNodeWithTag("tab_search").performClick()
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
        rule.onAllNodesWithText("Expresiones y refranes").onFirst().performClick()
        waitText("Colocaciones")
        rule.onAllNodesWithText("Refranes").onFirst().performClick()
        waitText("Refrán")
        shot("10_expresiones_fr")
    }
}
