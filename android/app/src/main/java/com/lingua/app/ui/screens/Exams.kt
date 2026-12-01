package com.lingua.app.ui.screens

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalUriHandler
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.lingua.app.AppViewModel
import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Exam
import com.lingua.app.data.GrammarTopicRow
import com.lingua.app.data.Lang
import com.lingua.app.data.Settings
import com.lingua.app.data.Status
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.Pill
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SectionTitle
import com.lingua.app.ui.theme.StatusColors
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

private const val PENDING = "[PENDIENTE DE VERIFICACIÓN]"

/** Preparación orientativa para un nivel: vocabulario en estudio y temas trabajados hasta ese nivel. */
private data class Readiness(val words: Int, val wordsTotal: Int, val mature: Int, val topics: Int, val topicsTotal: Int)

private fun readiness(vm: AppViewModel, lang: Lang): Map<String, Readiness> {
    val lex = vm.progress.lexemeProgress(lang)
    val top = vm.progress.topicProgress(lang)
    val seenTop = vm.progress.seenIds(lang, "topic")
    val byLevel = vm.content.lexemeIdsByLevel(lang)
    val topicsByLevel = vm.content.topicIdsByLevel(lang)
    val out = LinkedHashMap<String, Readiness>()
    var ids = emptyList<String>()
    var tids = emptyList<String>()
    for (lv in ContentRepository.LEVELS) {
        ids = ids + byLevel[lv].orEmpty()
        tids = tids + topicsByLevel[lv].orEmpty()
        out[lv] = Readiness(
            words = ids.count { (lex[it] ?: 0) >= 1 }, wordsTotal = ids.size, mature = ids.count { (lex[it] ?: 0) >= 2 },
            topics = tids.count { it in seenTop || (top[it] ?: 0) >= 1 }, topicsTotal = tids.size,
        )
    }
    return out
}

private val skillLabel = mapOf(
    "grammar" to "Gramática y vocabulario", "reading" to "Comprensión lectora", "listening" to "Comprensión auditiva",
    "writing" to "Expresión escrita", "speaking" to "Expresión oral",
)

private fun examShort(lang: Lang) = when (lang) {
    Lang.FR -> "DELF / DALF"
    Lang.RU -> "TORFL (ТРКИ)"
    Lang.EL -> "Certificado de Griego (Πιστοποίηση Ελληνομάθειας)"
}

@Composable
fun ExamsScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val exams by produceState(emptyList<Exam>(), lang) { value = withContext(Dispatchers.IO) { vm.content.exams(lang) } }
    val ready by produceState(emptyMap<String, Readiness>(), lang, version) { value = withContext(Dispatchers.IO) { readiness(vm, lang) } }
    ScreenScaffold("Exámenes oficiales", settings, onBack = nav::back) { pad ->
        LazyColumn(
            Modifier.fillMaxSize().testTag("exams_list"),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, top = pad.calculateTopPadding() + 8.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item { LangSwitcher(vm, settings) }
            item {
                Text(
                    "${examShort(lang)}: formato de cada nivel, cómo se aprueba y qué estudiar en la app. " +
                        "Los niveles de las palabras y los temas son orientativos; la barra indica qué parte del vocabulario hasta ese nivel " +
                        "ya está en tu repaso y cuántos temas has leído o practicado.",
                    style = MaterialTheme.typography.bodyMedium,
                )
            }
            items(exams, key = { it.id }) { e ->
                val r = ready[e.cefr]
                Card(Modifier.fillMaxWidth().clickable { nav.exam(e.id) }.testTag("exam_${e.cefr}")) {
                    Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            Pill(e.cefr, MaterialTheme.colorScheme.primary)
                            Text(e.name, style = MaterialTheme.typography.titleMedium, modifier = Modifier.weight(1f))
                        }
                        Text(e.summary, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        Text("Pruebas escritas: ${e.writtenTotal}", style = MaterialTheme.typography.bodySmall)
                        if (e.status == Status.PENDING) Pill("Datos parciales", StatusColors.pending)
                        if (r != null && r.wordsTotal > 0) {
                            LinearProgressIndicator(progress = { r.words.toFloat() / r.wordsTotal }, modifier = Modifier.fillMaxWidth())
                            Text("Vocabulario hasta ${e.cefr}: ${r.words} de ${r.wordsTotal} en estudio (${r.mature} consolidadas) · " +
                                "temas: ${r.topics} de ${r.topicsTotal}", style = MaterialTheme.typography.labelSmall)
                        }
                    }
                }
            }
            item {
                Text(
                    "Los formatos cambian de vez en cuando: antes de inscribirte, comprueba los detalles en la web del organismo " +
                        "o en tu centro examinador. Los datos que no se han podido confirmar aparecen como $PENDING.",
                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        }
    }
}

@Composable
fun ExamDetailScreen(vm: AppViewModel, settings: Settings, nav: Nav, id: String) {
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val exam by produceState<Exam?>(null, id) { value = withContext(Dispatchers.IO) { vm.content.exam(id) } }
    val e = exam
    val topics by produceState(emptyList<GrammarTopicRow>(), e?.id) {
        value = if (e == null) emptyList() else withContext(Dispatchers.IO) { vm.content.topicsForExam(e.lang, e.cefr) }
    }
    val progress by produceState<Pair<Set<String>, Map<String, Int>>>(emptySet<String>() to emptyMap(), e?.id, version) {
        value = if (e == null) emptySet<String>() to emptyMap() else withContext(Dispatchers.IO) {
            vm.progress.seenIds(e.lang, "topic") to vm.progress.topicProgress(e.lang)
        }
    }
    val ready by produceState<Readiness?>(null, e?.id, version) {
        value = if (e == null) null else withContext(Dispatchers.IO) { readiness(vm, e.lang)[e.cefr] }
    }
    val uri = LocalUriHandler.current
    ScreenScaffold(e?.name ?: "Examen", settings, onBack = nav::back) { pad ->
        if (e == null) return@ScreenScaffold
        val levels = ContentRepository.levelsUpTo(e.cefr)?.joinToString(",") ?: e.cefr
        LazyColumn(
            Modifier.fillMaxSize().testTag("exam_detail"),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, top = pad.calculateTopPadding() + 8.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(10.dp),
        ) {
            item {
                Column(verticalArrangement = Arrangement.spacedBy(4.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Pill(e.cefr, MaterialTheme.colorScheme.primary)
                        if (e.status == Status.PENDING) Pill("Datos parciales", StatusColors.pending)
                        else Pill(e.status.label, if (e.status == Status.VERIFIED) StatusColors.verified else StatusColors.single)
                    }
                    Text(e.org, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    Text(e.summary, style = MaterialTheme.typography.bodyMedium)
                }
            }
            item {
                Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer)) {
                    Column(Modifier.fillMaxWidth().padding(14.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                        Text("Entrenar para este examen", style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.onPrimaryContainer)
                        Text(
                            "Los botones «Gramática» y «Léxico» preguntan solo el nivel ${e.cefr}. El simulacro mezcla vocabulario, gramática, formas y expresiones de los niveles ${levels.replace(",", ", ")}. " +
                                "Entrena la parte de lengua (léxico y gramática); no sustituye a las pruebas de comprensión y expresión.",
                            style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onPrimaryContainer,
                        )
                        Button(onClick = { nav.go("quiz/mixed?levels=$levels&cat=&n=40") }, modifier = Modifier.fillMaxWidth().testTag("exam_mock")) {
                            Text("Simulacro (40 preguntas)")
                        }
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.fillMaxWidth()) {
                            OutlinedButton(onClick = { nav.go("quiz/grammar?levels=${e.cefr}&cat=&n=20") }, modifier = Modifier.weight(1f)) {
                                Text("Gramática", maxLines = 1)
                            }
                            OutlinedButton(onClick = { nav.go("quiz/meaning?levels=${e.cefr}&cat=&n=20") }, modifier = Modifier.weight(1f)) {
                                Text("Léxico", maxLines = 1)
                            }
                        }
                        OutlinedButton(onClick = { nav.go("quiz/listen?levels=$levels&cat=&n=15") }, modifier = Modifier.fillMaxWidth()) {
                            Text("Escucha y elige")
                        }
                    }
                }
            }
            item { SectionTitle("Pruebas") }
            items(e.sections) { s ->
                Card(Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                        Text(s.name, style = MaterialTheme.typography.titleSmall)
                        Text(skillLabel[s.skill] ?: s.skill, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.primary)
                        val facts = listOfNotNull(
                            s.duration.takeIf { it.isNotBlank() }?.let { "Duración: $it" },
                            s.points.takeIf { it.isNotBlank() }?.let { "Puntuación: $it" },
                        )
                        if (facts.isNotEmpty()) Text(facts.joinToString(" · "), style = MaterialTheme.typography.bodySmall)
                        if (s.notes.isNotBlank()) Text(s.notes, style = MaterialTheme.typography.bodySmall)
                        e.skillHelp[s.skill]?.let {
                            Text("En la app: $it", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                }
            }
            item {
                Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
                    SectionTitle("Cómo se aprueba")
                    Text("Duración de las pruebas escritas: ${e.writtenTotal}", style = MaterialTheme.typography.bodyMedium)
                    Text(e.passRule, style = MaterialTheme.typography.bodyMedium)
                    e.lexicalMinimum?.let { lm ->
                        SectionTitle("Vocabulario")
                        Text("Léxico mínimo oficial del nivel: $lm.", style = MaterialTheme.typography.bodyMedium)
                    }
                    ready?.let { r ->
                        Text(
                            "En la app hay ${r.wordsTotal} palabras clasificadas hasta ${e.cefr} (nivel orientativo, por frecuencia). " +
                                "Tienes ${r.words} en estudio y ${r.mature} consolidadas.",
                            style = MaterialTheme.typography.bodySmall,
                        )
                        if (r.wordsTotal > 0) LinearProgressIndicator(progress = { r.words.toFloat() / r.wordsTotal }, modifier = Modifier.fillMaxWidth())
                    }
                }
            }
            item {
                SectionTitle("Gramática relacionada (${topics.size} temas)")
                Text("Temas del nivel ${e.cefr} y temas de otros niveles que se citan como competencia de este examen.",
                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            items(topics, key = { it.id }) { t ->
                val (seen, prog) = progress
                val state = when {
                    (prog[t.id] ?: 0) >= 2 -> "consolidado"
                    (prog[t.id] ?: 0) >= 1 -> "en repaso"
                    t.id in seen -> "leído"
                    else -> null
                }
                Card(Modifier.fillMaxWidth().clickable { nav.topic(t.id) }) {
                    Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Pill(t.cefr, MaterialTheme.colorScheme.secondary)
                        Column(Modifier.weight(1f)) {
                            Text(t.title, style = MaterialTheme.typography.bodyMedium)
                            val sub = listOfNotNull(if (t.isDifficulty) "dificultad frecuente" else null, state).joinToString(" · ")
                            if (sub.isNotEmpty()) Text(sub, style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        }
                    }
                }
            }
            item { SectionTitle("Fuentes") }
            items(e.sources) { src ->
                Text(
                    src, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.primary,
                    textDecoration = TextDecoration.Underline,
                    modifier = Modifier.fillMaxWidth().clickable { runCatching { uri.openUri(src) } }.padding(vertical = 2.dp),
                )
            }
            item {
                Text(
                    "Datos consultados en diciembre de 2026. Si algo aparece como $PENDING, no se ha podido confirmar en una fuente fiable: " +
                        "pregunta en tu centro examinador.",
                    style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.padding(top = 8.dp),
                )
            }
        }
    }
}
