package com.lingua.app.ui.screens

import androidx.compose.foundation.clickable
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
import androidx.compose.material3.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.lingua.app.AppViewModel
import com.lingua.app.data.Labels
import com.lingua.app.data.LexemeRow
import com.lingua.app.data.LexiconFilter
import com.lingua.app.data.Settings
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.Pill
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.StatusBadge
import com.lingua.app.ui.theme.StatusColors
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

@Composable
private fun ChipRow(content: @Composable () -> Unit) {
    Row(Modifier.fillMaxWidth().horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(8.dp)) { content() }
}

@Composable
fun LexiconScreen(vm: AppViewModel, settings: Settings, nav: Nav, initialIrregular: Boolean, onBack: (() -> Unit)? = null) {
    val lang = settings.lang
    var pos by rememberSaveable { mutableStateOf<String?>(null) }
    var cat by rememberSaveable { mutableStateOf<String?>(null) }
    var cefr by rememberSaveable { mutableStateOf<String?>(null) }
    var irr by rememberSaveable { mutableStateOf(initialIrregular) }
    var sort by rememberSaveable { mutableStateOf(LexiconFilter.Sort.FREQUENCY) }
    val filter = LexiconFilter(pos, cat, cefr, irr, sort)

    val rows by produceState(initialValue = emptyList<LexemeRow>(), lang, filter) {
        value = withContext(Dispatchers.IO) { vm.content.lexemes(lang, filter) }
    }
    val cats by produceState(initialValue = emptyList<Pair<String, Int>>(), lang) {
        value = withContext(Dispatchers.IO) { vm.content.categories(lang) }
    }

    ScreenScaffold(if (initialIrregular) "Irregulares · ${lang.label}" else "Léxico · ${lang.label}", settings, onBack = onBack,
        actions = { com.lingua.app.ui.components.SearchAction { nav.go("search") } }) { pad ->
        LazyColumn(Modifier.fillMaxSize().testTag("list"), contentPadding = PaddingValues(top = pad.calculateTopPadding(), bottom = 24.dp)) {
            item {
                Column(Modifier.padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    LangSwitcher(vm, settings)
                    ChipRow {
                        FilterChip(pos == null, { pos = null }, { Text("Todo") })
                        listOf("noun", "verb", "adj", "adv").forEach { p ->
                            FilterChip(pos == p, { pos = if (pos == p) null else p }, { Text(Labels.pos[p] ?: p) })
                        }
                        FilterChip(irr, { irr = !irr }, { Text("Irregulares") })
                    }
                    ChipRow {
                        listOf("A1", "A2", "B1", "B2", "C1").forEach { c ->
                            FilterChip(cefr == c, { cefr = if (cefr == c) null else c }, { Text(c) })
                        }
                        LexiconFilter.Sort.entries.forEach { s ->
                            FilterChip(sort == s, { sort = s }, { Text(s.label) })
                        }
                    }
                    ChipRow {
                        FilterChip(cat == null, { cat = null }, { Text("Todas las categorías") })
                        cats.forEach { (c, n) ->
                            FilterChip(cat == c, { cat = if (cat == c) null else c }, { Text("${Labels.category(c)} ($n)") })
                        }
                    }
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("${rows.size} palabras", style = MaterialTheme.typography.labelMedium, modifier = Modifier.weight(1f))
                        if (pos != null || cat != null || cefr != null || irr != initialIrregular) {
                            TextButton(onClick = { pos = null; cat = null; cefr = null; irr = initialIrregular }) { Text("Quitar filtros") }
                        }
                    }
                }
            }
            items(rows, key = { it.id }) { r ->
                LexemeListItem(r, settings) { nav.lexeme(r.id) }
                HorizontalDivider()
            }
        }
    }
}

@Composable
fun LexemeListItem(r: LexemeRow, settings: Settings, showLang: Boolean = false, onClick: () -> Unit) {
    Row(
        Modifier.fillMaxWidth().clickable(onClick = onClick).padding(horizontal = 16.dp, vertical = 10.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(Modifier.weight(1f)) {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Text(
                    if (settings.showStress) r.display else r.lemma,
                    style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold,
                )
                Text(Labels.posShort[r.pos] ?: r.pos, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                if (showLang) Text(r.lang.native, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.primary)
            }
            Text(r.gloss, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        Column(horizontalAlignment = Alignment.End, verticalArrangement = Arrangement.spacedBy(4.dp)) {
            Row(horizontalArrangement = Arrangement.spacedBy(4.dp)) {
                if (r.irregular) Pill("irreg.", StatusColors.irregular)
                r.cefr?.let { Pill(it, MaterialTheme.colorScheme.primary) }
            }
            if (settings.showStatus) StatusBadge(r.status)
        }
    }
}
