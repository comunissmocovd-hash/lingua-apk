package com.lingua.app.ui.screens

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.material3.Button
import androidx.compose.material3.OutlinedButton
import androidx.compose.ui.platform.testTag
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import kotlinx.coroutines.launch
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import com.lingua.app.AppViewModel
import com.lingua.app.data.GrammarTopic
import com.lingua.app.data.GrammarTopicRow
import com.lingua.app.data.PrepGov
import com.lingua.app.data.Settings
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.GridTable
import com.lingua.app.ui.components.MarkdownText
import com.lingua.app.ui.components.Pill
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SectionTitle
import com.lingua.app.ui.components.StatusBadge
import com.lingua.app.ui.theme.StatusColors
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

@Composable
fun GrammarListScreen(vm: AppViewModel, settings: Settings, nav: Nav, onlyDifficulties: Boolean, onBack: (() -> Unit)? = null) {
    val lang = settings.lang
    val topics by produceState(initialValue = emptyList<GrammarTopicRow>(), lang) {
        value = withContext(Dispatchers.IO) { vm.content.topics(lang) }
    }
    val shown = if (onlyDifficulties) topics.filter { it.isDifficulty } else topics
    ScreenScaffold(if (onlyDifficulties) "Dificultades · ${lang.label}" else "Gramática · ${lang.label}", settings, onBack = onBack,
        actions = { com.lingua.app.ui.components.SearchAction { nav.go("search") } }) { pad ->
        LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(top = pad.calculateTopPadding(), bottom = 24.dp)) {
            item { LangSwitcher(vm, settings, Modifier.padding(horizontal = 16.dp)) }
            if (!onlyDifficulties) item {
                Card(
                    Modifier.fillMaxWidth().padding(16.dp).clickable { nav.go("preps") },
                    colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer),
                ) {
                    Column(Modifier.padding(16.dp)) {
                        Text("Preposiciones y caso que rigen", style = MaterialTheme.typography.titleMedium)
                        Text("Tabla de consulta rápida", style = MaterialTheme.typography.bodyMedium)
                    }
                }
            }
            items(shown, key = { it.id }) { t ->
                Row(
                    Modifier.fillMaxWidth().clickable { nav.topic(t.id) }.padding(horizontal = 16.dp, vertical = 12.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Column(Modifier.weight(1f)) {
                        Text(t.title, style = MaterialTheme.typography.titleMedium)
                        if (t.isDifficulty) Text("Dificultad prevalente", style = MaterialTheme.typography.labelSmall, color = StatusColors.irregular)
                    }
                    Pill(t.cefr, MaterialTheme.colorScheme.primary)
                }
                HorizontalDivider()
            }
        }
    }
}

@Composable
fun GrammarTopicScreen(vm: AppViewModel, settings: Settings, nav: Nav, id: String) {
    val topic by produceState<GrammarTopic?>(initialValue = null, id) {
        value = withContext(Dispatchers.IO) { vm.content.topic(id) }
    }
    val snackbar = remember { SnackbarHostState() }
    val speak = rememberSpeak(vm, settings, snackbar)
    val scope = rememberCoroutineScope()
    val t = topic
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val marked by produceState(false, id, version) { value = withContext(Dispatchers.IO) { vm.progress.isBookmarked(id) } }
    LaunchedEffect(t?.id) { t?.let { withContext(Dispatchers.IO) { vm.progress.markSeen(it.id, it.lang, "topic") } } }
    ScreenScaffold(t?.title ?: "", settings, onBack = nav::back, snackbar = snackbar, actions = {
        if (t != null) BookmarkButton(marked) { scope.launch(Dispatchers.IO) { vm.progress.toggleBookmark(t.id, t.lang, "topic") } }
    }) { pad ->
        if (t == null) return@ScreenScaffold
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState())
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp)
        ) {
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                Pill(t.cefr, MaterialTheme.colorScheme.primary)
                if (t.isDifficulty) Pill("Dificultad prevalente", StatusColors.irregular)
                if (settings.showStatus) StatusBadge(t.status)
            }
            if (t.errors.isNotEmpty()) Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.padding(top = 8.dp)) {
                Button(onClick = { nav.topicQuiz(t.id) }, modifier = Modifier.testTag("practice_topic")) { Text("Practicar este tema") }
                OutlinedButton(onClick = {
                    scope.launch {
                        val n = withContext(Dispatchers.IO) {
                            vm.progress.addCards(t.lang, t.errors.indices.map { com.lingua.app.srs.CardKind.GRAM to "${t.id}#$it" })
                        }
                        snackbar.showSnackbar(if (n > 0) "Añadidos $n ejercicios al repaso." else "Este tema ya estaba en tu repaso.")
                    }
                }) { Text("Añadir al repaso") }
            }
            if (t.skills.isNotEmpty()) {
                SectionTitle("Puntos gramaticales y habilidades")
                t.skills.forEach { Text("• $it", style = MaterialTheme.typography.bodyMedium) }
            }
            SectionTitle("Explicación")
            MarkdownText(t.body)
            t.tables.forEach { tb ->
                SectionTitle(tb.title)
                GridTable(
                    columns = tb.columns,
                    rows = tb.rows.map { it.label to it.cells },
                    irregular = { r, c -> c in tb.rows[r].irregular },
                    labelWidth = if (tb.columns.size <= 2) 120 else 108,
                )
                tb.note?.let { Text(it, style = MaterialTheme.typography.bodySmall, modifier = Modifier.padding(top = 4.dp)) }
            }
            if (t.errors.isNotEmpty()) {
                SectionTitle("Errores frecuentes previstos")
                t.errors.forEach { e ->
                    Card(Modifier.fillMaxWidth().padding(vertical = 4.dp)) {
                        Column(Modifier.padding(12.dp)) {
                            Text("✗ ${e.wrong}", color = StatusColors.pending, textDecoration = TextDecoration.LineThrough)
                            Text("✓ ${e.right}", color = StatusColors.verified, fontWeight = FontWeight.SemiBold)
                            Text(e.why, style = MaterialTheme.typography.bodySmall)
                        }
                    }
                }
            }
            if (t.examples.isNotEmpty()) {
                SectionTitle("Ejemplos")
                t.examples.forEach { ExampleCard(it, settings) { speak(it.text, t.lang) } }
            }
            if (t.related.isNotEmpty()) {
                SectionTitle("Palabras relacionadas")
                t.related.forEach { rid ->
                    val label = rid.split(":").getOrNull(1) ?: rid
                    Text(label, color = MaterialTheme.colorScheme.primary, style = MaterialTheme.typography.titleMedium,
                        modifier = Modifier.clickable { nav.lexeme(rid) }.padding(vertical = 4.dp))
                }
            }
            if (t.exams.isNotEmpty()) {
                SectionTitle("Competencias de examen")
                t.exams.forEach { Text("• $it", style = MaterialTheme.typography.bodySmall) }
            }
            if (t.refs.isNotEmpty()) {
                SectionTitle("Referencias")
                t.refs.forEach { Text("• $it", style = MaterialTheme.typography.bodySmall) }
            }
            Spacer(Modifier.height(8.dp))
            Text("Texto explicativo redactado por IA y contrastado con las tablas validadas; no revisado por una persona.",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}

@Composable
fun PrepositionsScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    val preps by produceState(initialValue = emptyList<PrepGov>(), lang) {
        value = withContext(Dispatchers.IO) { vm.content.preps(lang) }
    }
    ScreenScaffold("Preposiciones · ${lang.label}", settings, onBack = nav::back) { pad ->
        LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(top = pad.calculateTopPadding(), bottom = 24.dp)) {
            item { LangSwitcher(vm, settings, Modifier.padding(horizontal = 16.dp)) }
            items(preps, key = { it.id }) { p ->
                Column(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 10.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Text(p.preposition, style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.SemiBold)
                        Pill(p.case, MaterialTheme.colorScheme.primary)
                    }
                    Text(p.meaning, style = MaterialTheme.typography.bodyLarge)
                    p.note?.let { Text(it, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant) }
                    p.examples.forEach { (tx, es) ->
                        Text(tx, style = MaterialTheme.typography.bodyMedium, fontWeight = FontWeight.Medium)
                        Text(es, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
                HorizontalDivider()
            }
        }
    }
}
