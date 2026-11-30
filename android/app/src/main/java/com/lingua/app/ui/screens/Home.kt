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
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.unit.dp
import com.lingua.app.AppViewModel
import com.lingua.app.data.Lang
import com.lingua.app.data.Section
import com.lingua.app.data.Settings
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SearchAction
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

@Composable
fun LangSwitcher(vm: AppViewModel, settings: Settings, modifier: Modifier = Modifier) {
    Row(modifier, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        Lang.entries.forEach { l ->
            FilterChip(
                selected = settings.lang == l,
                onClick = { vm.update { setLang(l) } },
                label = { Text(l.native) },
            )
        }
    }
}

@Composable
fun HomeScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    val counts by produceState(initialValue = emptyMap<String, Int>(), lang) {
        value = withContext(Dispatchers.IO) { vm.content.counts(lang) }
    }
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val due by produceState(initialValue = -1, lang, version) { value = withContext(Dispatchers.IO) { vm.progress.stats(lang).dueNow } }
    ScreenScaffold("Lingua · ${lang.label}", settings, actions = { SearchAction { nav.go("search") } }) { pad ->
        LazyColumn(
            Modifier.fillMaxSize().testTag("home_list"),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, top = pad.calculateTopPadding() + 8.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item { LangSwitcher(vm, settings) }
            item {
                Text(
                    "Todo el contenido está siempre disponible. El orden por frecuencia y nivel es solo una ruta sugerida.",
                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
            items(settings.sectionOrder) { s ->
                val (subtitle, action) = when (s) {
                    Section.LEXICON -> "${counts["lexemes"] ?: "…"} palabras · ${counts["forms"] ?: "…"} formas" to { nav.tab("lexicon") }
                    Section.GRAMMAR -> "${counts["topics"] ?: "…"} temas con tablas y errores frecuentes" to { nav.tab("grammar") }
                    Section.DIFFICULTIES -> "Lo que más cuesta en ${lang.label.lowercase()}" to { nav.go("difficulties") }
                    Section.PREPOSITIONS -> "${counts["preps"] ?: "…"} preposiciones con el caso que rigen" to { nav.go("preps") }
                    Section.EXPRESSIONS -> "${counts["expressions"] ?: "…"} frases hechas, refranes, colocaciones y coloquialismos" to { nav.go("expressions") }
                    Section.PRACTICE -> (if (due < 0) "…" else if (due == 0) "Nada pendiente ahora · aprende palabras nuevas o haz un examencillo"
                        else "$due repasos pendientes · examencillos y simulacros") to { nav.tab("practice") }
                    Section.EXAMS -> "DELF/DALF, TORFL y Certificado de Griego: formato, nivel y qué estudiar" to { nav.go("exams") }
                    Section.PROGRESS -> "Cobertura por nivel, estadísticas y copia de seguridad" to { nav.go("progress") }
                }
                Card(
                    Modifier.fillMaxWidth().clickable(onClick = action),
                    colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer),
                ) {
                    Column(Modifier.padding(16.dp)) {
                        Text(s.label, style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.onPrimaryContainer)
                        Spacer(Modifier.height(4.dp))
                        Text(subtitle, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onPrimaryContainer)
                    }
                }
            }
            item {
                Card(Modifier.fillMaxWidth().clickable { nav.go("irregulars") }) {
                    Column(Modifier.padding(16.dp)) {
                        Text("Palabras irregulares", style = MaterialTheme.typography.titleMedium)
                        Text("Listado filtrado de las palabras con irregularidades marcadas", style = MaterialTheme.typography.bodyMedium)
                    }
                }
            }
        }
    }
}

@Composable
fun PlaceholderScreen(settings: Settings, nav: Nav, what: String) {
    ScreenScaffold(what, settings, onBack = nav::back) { pad ->
        Column(Modifier.padding(pad).padding(24.dp)) {
            Text("Esta sección se construirá en una fase posterior del plan.", style = MaterialTheme.typography.bodyLarge)
        }
    }
}
