package com.lingua.app.ui.screens

import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.material3.Card
import androidx.compose.material3.FilterChip
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.lingua.app.AppViewModel
import com.lingua.app.data.Expression
import com.lingua.app.data.Settings
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.Pill
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SpeakButton
import com.lingua.app.ui.components.StatusBadge
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.coroutines.launch
import androidx.compose.material.icons.filled.Add
import androidx.lifecycle.compose.collectAsStateWithLifecycle

@Composable
fun ExpressionsScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    val all by produceState(initialValue = emptyList<Expression>(), lang) {
        value = withContext(Dispatchers.IO) { vm.content.expressions(lang) }
    }
    var kind by rememberSaveable { mutableStateOf<String?>(null) }
    val shown = if (kind == null) all else all.filter { it.kind == kind }
    val snackbar = remember { SnackbarHostState() }
    val speak = rememberSpeak(vm, settings, snackbar)
    val scope = androidx.compose.runtime.rememberCoroutineScope()
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val marks by produceState(emptySet<String>(), lang, version) {
        value = withContext(Dispatchers.IO) { vm.progress.bookmarks(lang).filter { it.second == "expression" }.map { it.first }.toSet() }
    }
    val studied by produceState(emptySet<String>(), lang, version) {
        value = withContext(Dispatchers.IO) { vm.progress.cardsByKind(lang, com.lingua.app.srs.CardKind.EXPR).map { it.ref }.toSet() }
    }
    ScreenScaffold("Expresiones · ${lang.label}", settings, onBack = nav::back, snackbar = snackbar) { pad ->
        LazyColumn(
            Modifier.fillMaxSize(),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, top = pad.calculateTopPadding(), bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            item { LangSwitcher(vm, settings) }
            item {
                Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    FilterChip(kind == null, { kind = null }, { Text("Todo") })
                    listOf("idiom" to "Frases hechas", "proverb" to "Refranes", "collocation" to "Colocaciones", "slang" to "Coloquial").forEach { (k, l) ->
                        FilterChip(kind == k, { kind = if (kind == k) null else k }, { Text(l) })
                    }
                }
            }
            items(shown, key = { it.id }) { e ->
                Card(Modifier.fillMaxWidth()) {
                    Row(Modifier.padding(start = 12.dp, top = 10.dp, bottom = 10.dp), verticalAlignment = Alignment.Top) {
                        Column(Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                                Pill(e.kindLabel, MaterialTheme.colorScheme.primary)
                                e.register?.takeIf { it != "neutral" }?.let { Pill(it, MaterialTheme.colorScheme.secondary) }
                                if (settings.showStatus) StatusBadge(e.status)
                            }
                            Text(e.text, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold)
                            if (settings.showTranslit && e.translit != null) {
                                Text(e.translit, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            }
                            Text("Literal: ${e.literal}", style = MaterialTheme.typography.bodySmall, fontStyle = FontStyle.Italic)
                            Text(e.meaning, style = MaterialTheme.typography.bodyLarge)
                            if (!e.exampleText.isNullOrBlank()) {
                                Text(e.exampleText, style = MaterialTheme.typography.bodyMedium, modifier = Modifier.padding(top = 4.dp))
                                Text(e.exampleEs ?: "", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                            }
                        }
                        Column {
                            SpeakButton { speak(e.text, lang) }
                            BookmarkButton(e.id in marks) { scope.launch(Dispatchers.IO) { vm.progress.toggleBookmark(e.id, lang, "expression") } }
                            if (e.id !in studied) androidx.compose.material3.IconButton(onClick = {
                                scope.launch {
                                    withContext(Dispatchers.IO) { vm.progress.addCards(lang, listOf(com.lingua.app.srs.CardKind.EXPR to e.id)) }
                                    snackbar.showSnackbar("Añadida al repaso.")
                                }
                            }) { androidx.compose.material3.Icon(androidx.compose.material.icons.Icons.Filled.Add, contentDescription = "Añadir al repaso") }
                        }
                    }
                }
            }
        }
    }
}
