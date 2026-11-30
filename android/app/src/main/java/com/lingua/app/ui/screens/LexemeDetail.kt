package com.lingua.app.ui.screens

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.SnackbarResult
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Favorite
import androidx.compose.material.icons.filled.FavoriteBorder
import androidx.compose.ui.platform.testTag
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import com.lingua.app.AppViewModel
import com.lingua.app.data.Example
import com.lingua.app.data.Labels
import com.lingua.app.data.Lang
import com.lingua.app.data.Lexeme
import com.lingua.app.data.Paradigms
import com.lingua.app.data.Settings
import com.lingua.app.tts.Speaker
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.GridTable
import com.lingua.app.ui.components.Pill
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SectionTitle
import com.lingua.app.ui.components.SpeakButton
import com.lingua.app.ui.components.StatusBadge
import com.lingua.app.ui.components.highlighted
import com.lingua.app.ui.theme.StatusColors
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

/** Devuelve una función que pronuncia un texto y avisa si falta la voz del idioma. */
@Composable
fun rememberSpeak(vm: AppViewModel, settings: Settings, snackbar: SnackbarHostState): (String, Lang) -> Unit {
    val scope = rememberCoroutineScope()
    val ctx = LocalContext.current
    return remember(settings.ttsRate) {
        val f: (String, Lang) -> Unit = { text, lang ->
            when (vm.speaker.speak(text, lang, settings.ttsRate)) {
                Speaker.Availability.READY -> {}
                Speaker.Availability.NOT_READY -> {
                    scope.launch { snackbar.showSnackbar("La voz del sistema aún se está iniciando…") }
                }
                Speaker.Availability.MISSING_VOICE -> {
                    scope.launch {
                        val r = snackbar.showSnackbar("Falta la voz de ${lang.label.lowercase()} en el dispositivo", actionLabel = "Instalar")
                        if (r == SnackbarResult.ActionPerformed) runCatching { ctx.startActivity(vm.speaker.installVoicesIntent()) }
                    }
                }
            }
        }
        f
    }
}

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun LexemeScreen(vm: AppViewModel, settings: Settings, nav: Nav, id: String) {
    val lx by produceState<Lexeme?>(initialValue = null, id) {
        value = withContext(Dispatchers.IO) { vm.content.lexeme(id) }
    }
    val snackbar = remember { SnackbarHostState() }
    val speak = rememberSpeak(vm, settings, snackbar)
    val scope = rememberCoroutineScope()
    val l = lx
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val marked by produceState(false, id, version) { value = withContext(Dispatchers.IO) { vm.progress.isBookmarked(id) } }
    val inStudy by produceState(false, id, version) { value = withContext(Dispatchers.IO) { vm.progress.cardsForRef(id).isNotEmpty() } }
    LaunchedEffect(l?.id) { l?.let { withContext(Dispatchers.IO) { vm.progress.markSeen(it.id, it.lang, "lexeme") } } }
    ScreenScaffold(l?.display ?: "", settings, onBack = nav::back, snackbar = snackbar, actions = {
        if (l != null) {
            SpeakButton { speak(l.lemma, l.lang) }
            BookmarkButton(marked) { scope.launch(Dispatchers.IO) { vm.progress.toggleBookmark(l.id, l.lang, "lexeme") } }
        }
    }) { pad ->
        if (l == null) return@ScreenScaffold
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState())
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp)
        ) {
            // Cabecera
            Text(if (settings.showStress) l.display else l.lemma, style = MaterialTheme.typography.displaySmall, fontWeight = FontWeight.SemiBold)
            val pron = buildList {
                if (settings.showTranslit && l.translit != null) add(l.translit)
                if (settings.showIpa && l.ipa != null) add(l.ipa)
            }
            if (pron.isNotEmpty()) Text(pron.joinToString("   "), style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
            Spacer(Modifier.height(8.dp))
            FlowRow(horizontalArrangement = Arrangement.spacedBy(6.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                Pill(Labels.pos[l.pos] ?: l.pos, MaterialTheme.colorScheme.primary)
                l.gender?.let { Pill(Labels.gender[it] ?: it, MaterialTheme.colorScheme.primary) }
                l.aspect?.let { Pill(Labels.aspect[it] ?: it, MaterialTheme.colorScheme.primary) }
                if (l.animate == true) Pill("animado", MaterialTheme.colorScheme.primary)
                l.cefr?.let { Pill("Nivel orientativo $it", MaterialTheme.colorScheme.secondary) }
                if (l.irregular) Pill("Irregular", StatusColors.irregular)
                if (settings.showStatus) StatusBadge(l.status)
            }
            SectionTitle("Significado")
            Text(l.glosses.joinToString("; "), style = MaterialTheme.typography.titleLarge)
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.padding(top = 6.dp)) {
                if (!inStudy) OutlinedButton(onClick = {
                    scope.launch {
                        val n = withContext(Dispatchers.IO) {
                            val cards = vm.exercises.cardsForNewLexeme(l, settings.studyKinds) + vm.exercises.followUpCards(l, settings.studyKinds)
                            vm.progress.addCards(l.lang, cards.ifEmpty { listOf(com.lingua.app.srs.CardKind.REC to l.id) })
                        }
                        snackbar.showSnackbar("Añadida al repaso ($n ${if (n == 1) "tarjeta" else "tarjetas"}).")
                    }
                }, modifier = Modifier.testTag("add_to_review")) { Text("Añadir al repaso") }
                else Text("En tu repaso espaciado", style = MaterialTheme.typography.bodySmall, color = StatusColors.verified,
                    modifier = Modifier.padding(top = 10.dp))
            }
            if (l.categories.isNotEmpty()) {
                Text(l.categories.joinToString(" · ") { Labels.category(it) }, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            l.aspectPartner?.let { partner ->
                SectionTitle("Pareja aspectual")
                val pid by produceState<String?>(null, partner) { value = withContext(Dispatchers.IO) { vm.content.findByLemma(l.lang, partner) } }
                Text(
                    partner + if (pid != null) "  →" else "",
                    style = MaterialTheme.typography.titleMedium,
                    color = if (pid != null) MaterialTheme.colorScheme.primary else MaterialTheme.colorScheme.onSurface,
                    modifier = Modifier.clickable(enabled = pid != null) { pid?.let { nav.lexeme(it) } },
                )
            }
            if (l.principalParts.isNotEmpty()) {
                SectionTitle("Partes principales")
                val names = mapOf("aor" to "Aoristo", "aor_pass" to "Aoristo pasivo", "part" to "Participio pasivo", "dep_stem" to "Raíz del subjuntivo",
                    "aux" to "Auxiliar", "participe_passé" to "Participio pasado", "groupe" to "Grupo")
                l.principalParts.forEach { (k, v) -> Text("${names[k] ?: k}: $v", style = MaterialTheme.typography.bodyLarge) }
            }
            if (!l.usageNotes.isNullOrBlank()) {
                SectionTitle("Notas de uso")
                Text(l.usageNotes, style = MaterialTheme.typography.bodyLarge)
            }
            SectionTitle("Ejemplos")
            l.examples.forEach { ExampleCard(it, settings) { speak(it.text, l.lang) } }
            FormsSection(l, settings)
            ProvenanceSection(l)
        }
    }
}

@Composable
fun BookmarkButton(marked: Boolean, onClick: () -> Unit) {
    IconButton(onClick = onClick, modifier = Modifier.testTag("bookmark")) {
        Icon(if (marked) Icons.Filled.Favorite else Icons.Filled.FavoriteBorder, contentDescription = if (marked) "Quitar de guardados" else "Guardar")
    }
}

@Composable
fun ExampleCard(ex: Example, settings: Settings, onSpeak: () -> Unit) {
    Card(Modifier.fillMaxWidth().padding(vertical = 4.dp), colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surfaceVariant)) {
        Row(Modifier.padding(start = 12.dp, top = 8.dp, bottom = 8.dp), verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text(highlighted(ex.text, ex.highlight), style = MaterialTheme.typography.bodyLarge)
                if (settings.showTranslit && ex.translit != null) {
                    Text(ex.translit, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                Text(ex.es, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            SpeakButton(onSpeak)
        }
    }
}

@Composable
private fun FormsSection(l: Lexeme, settings: Settings) {
    if (l.forms.isEmpty()) return
    val byTags = l.forms.associateBy { it.tags }
    val used = mutableSetOf<Set<String>>()
    for (sec in Paradigms.sections(l.lang, l.pos)) {
        val cells = sec.rows.map { (label, tagList) -> label to tagList.map { t -> byTags[t] } }
        if (cells.all { (_, fs) -> fs.all { it == null } }) continue
        SectionTitle(sec.title)
        val shown = cells.filter { (_, fs) -> fs.any { it != null } }
        shown.forEach { (_, fs) -> fs.filterNotNull().forEach { used.add(it.tags) } }
        GridTable(
            columns = sec.columns,
            rows = shown.map { (label, fs) -> label to fs.map { f -> f?.let { display(it.form, it.ipa, settings, l.lang) } ?: "—" } },
            irregular = { r, c -> shown[r].second[c]?.irregular == true },
        )
    }
    val rest = l.forms.filter { it.tags !in used }
    if (rest.isNotEmpty()) {
        SectionTitle("Otras formas")
        GridTable(columns = listOf(""), rows = rest.map { it.tags.joinToString(" ") to listOf(display(it.form, it.ipa, settings, l.lang)) })
    }
    Text(
        "Las formas en color son irregulares. Las tablas se generan desde formas confirmadas por fuentes externas.",
        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant, modifier = Modifier.padding(top = 6.dp),
    )
}

private fun display(form: String, ipa: String?, settings: Settings, lang: Lang): String {
    var f = form
    if (lang == Lang.RU && !settings.showStress) f = f.replace("́", "")
    return if (settings.showIpa && ipa != null && lang == Lang.FR) "$f  /$ipa/" else f
}

@Composable
private fun ProvenanceSection(l: Lexeme) {
    SectionTitle("Procedencia y verificación")
    StatusBadge(l.status)
    Spacer(Modifier.height(4.dp))
    Text(l.status.help, style = MaterialTheme.typography.bodySmall)
    var open by remember { mutableStateOf(false) }
    TextButton(onClick = { open = !open }) { Text(if (open) "Ocultar detalles" else "Ver detalles") }
    if (open) {
        Text("Fuentes: " + l.sources.joinToString(", "), style = MaterialTheme.typography.bodySmall)
        l.checks.forEach { Text("✓ $it", style = MaterialTheme.typography.bodySmall) }
        l.issues.forEach { Text("⚠ $it", style = MaterialTheme.typography.bodySmall, color = StatusColors.pending) }
    }
}
