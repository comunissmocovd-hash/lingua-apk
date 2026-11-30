package com.lingua.app.ui.screens

import android.net.Uri
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.lingua.app.AppViewModel
import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Lang
import com.lingua.app.data.Settings
import com.lingua.app.srs.LangStats
import com.lingua.app.srs.QuizResult
import com.lingua.app.srs.QuizType
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SectionTitle
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONObject
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

private data class Coverage(val level: String, val total: Int, val started: Int, val learning: Int, val mature: Int, val seen: Int,
                            val topics: Int, val topicsSeen: Int, val topicsPracticed: Int)

private data class ProgressData(
    val stats: LangStats, val perDay: List<Int>, val forecast: List<Int>, val coverage: List<Coverage>, val quizzes: List<QuizResult>,
)

@Composable
fun ProgressScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val data by produceState<ProgressData?>(null, lang, version) {
        value = withContext(Dispatchers.IO) {
            val lexProg = vm.progress.lexemeProgress(lang)
            val seenLex = vm.progress.seenIds(lang, "lexeme")
            val seenTop = vm.progress.seenIds(lang, "topic")
            val topProg = vm.progress.topicProgress(lang)
            val byLevel = vm.content.lexemeIdsByLevel(lang)
            val topicsByLevel = vm.content.topicIdsByLevel(lang)
            val cov = ContentRepository.LEVELS.map { lv ->
                val ids = byLevel[lv].orEmpty()
                val tids = topicsByLevel[lv].orEmpty()
                Coverage(lv, ids.size, ids.count { it in lexProg }, ids.count { (lexProg[it] ?: 0) >= 1 }, ids.count { lexProg[it] == 2 },
                    ids.count { it in seenLex }, tids.size, tids.count { it in seenTop }, tids.count { it in topProg })
            }
            ProgressData(vm.progress.stats(lang), vm.progress.reviewsPerDay(lang, 30), vm.progress.forecast(lang, 14), cov, vm.progress.quizResults(lang, 15))
        }
    }
    val snackbar = remember { SnackbarHostState() }
    ScreenScaffold("Progreso · ${lang.label}", settings, onBack = nav::back, snackbar = snackbar) { pad ->
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState()).testTag("progress_screen")
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp),
            verticalArrangement = Arrangement.spacedBy(6.dp),
        ) {
            LangSwitcher(vm, settings)
            Text("El progreso solo informa: todo el contenido sigue disponible en cualquier orden.",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            val d = data ?: return@Column
            val s = d.stats
            SectionTitle("Resumen")
            Card(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(14.dp), verticalArrangement = Arrangement.spacedBy(2.dp)) {
                    Text("Racha: ${s.streak} ${if (s.streak == 1) "día" else "días"} · repasos totales: ${s.totalReviews}")
                    Text("Tarjetas: ${s.cards} (nuevas ${s.newCards}, aprendiendo ${s.learning}, en repaso ${s.review}, consolidadas ${s.mature}" +
                        (if (s.suspended > 0) ", suspendidas ${s.suspended}" else "") + ")")
                    Text("Palabras en estudio: ${s.lexemesInCards} · fichas consultadas: ${s.seenLexemes} · temas leídos: ${s.seenTopics}")
                    Text("Pendientes hoy: ${s.dueToday} · repasos hechos hoy: ${s.reviewsToday}")
                    s.accuracy30?.let { Text("Acierto en repasos (30 días): ${(it * 100).toInt()} %") }
                }
            }
            SectionTitle("Cobertura por nivel (orientativo)")
            Text("Consolidada = estabilidad de memoria de 21 días o más. Los niveles del léxico son orientativos (frecuencia).",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            d.coverage.forEach { c ->
                Column(Modifier.fillMaxWidth().padding(vertical = 4.dp)) {
                    Text("${c.level} · palabras: ${c.learning}/${c.total} en estudio, ${c.mature} consolidadas · fichas vistas ${c.seen}",
                        style = MaterialTheme.typography.bodyMedium)
                    LinearProgressIndicator(progress = { if (c.total == 0) 0f else c.mature.toFloat() / c.total }, modifier = Modifier.fillMaxWidth().height(6.dp))
                    LinearProgressIndicator(progress = { if (c.total == 0) 0f else c.learning.toFloat() / c.total }, modifier = Modifier.fillMaxWidth().height(4.dp),
                        color = MaterialTheme.colorScheme.tertiary)
                    Text("Gramática ${c.level}: ${c.topicsSeen}/${c.topics} temas leídos · ${c.topicsPracticed} practicados",
                        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
            SectionTitle("Repasos de los últimos 30 días")
            BarChart(d.perDay, MaterialTheme.colorScheme.primary)
            SectionTitle("Previsión de repasos (14 días)")
            BarChart(d.forecast, MaterialTheme.colorScheme.tertiary)
            Text("Hoy → dentro de 13 días", style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            if (d.quizzes.isNotEmpty()) {
                SectionTitle("Últimos examencillos")
                d.quizzes.forEach { r ->
                    val name = if (r.type == "topic") "Tema de gramática" else QuizType.of(r.type).title
                    Text("${formatDate(r.ts)} · $name · ${r.level ?: "todos"} · ${r.correct}/${r.total}", style = MaterialTheme.typography.bodyMedium)
                }
            }
            BackupSection(vm, settings, snackbar)
        }
    }
}

@Composable
private fun BarChart(values: List<Int>, color: Color) {
    val max = (values.maxOrNull() ?: 0).coerceAtLeast(1)
    val track = MaterialTheme.colorScheme.surfaceVariant
    Row(verticalAlignment = Alignment.Bottom) {
        Canvas(Modifier.weight(1f).height(90.dp)) {
            val n = values.size.coerceAtLeast(1)
            val w = size.width / n
            values.forEachIndexed { i, v ->
                drawRect(track, Offset(i * w + w * 0.15f, 0f), Size(w * 0.7f, size.height))
                val h = size.height * v / max
                drawRect(color, Offset(i * w + w * 0.15f, size.height - h), Size(w * 0.7f, h))
            }
        }
        Text("  máx. $max", style = MaterialTheme.typography.labelSmall, modifier = Modifier.width(56.dp))
    }
}

@Composable
private fun BackupSection(vm: AppViewModel, settings: Settings, snackbar: SnackbarHostState) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    var pendingImport by remember { mutableStateOf<JSONObject?>(null) }
    var confirmReset by remember { mutableStateOf<Lang?>(null) }
    var confirmResetAll by remember { mutableStateOf(false) }

    val exportLauncher = rememberLauncherForActivityResult(ActivityResultContracts.CreateDocument("application/json")) { uri: Uri? ->
        if (uri != null) scope.launch {
            val r = withContext(Dispatchers.IO) {
                runCatching {
                    val json = vm.progress.exportJson(vm.settingsRepo.toJson(settings))
                    ctx.contentResolver.openOutputStream(uri, "wt")!!.use { it.write(json.toString(1).toByteArray(Charsets.UTF_8)) }
                }
            }
            snackbar.showSnackbar(if (r.isSuccess) "Copia guardada." else "No se pudo guardar: ${r.exceptionOrNull()?.message}")
        }
    }
    val importLauncher = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri: Uri? ->
        if (uri != null) scope.launch {
            val r = withContext(Dispatchers.IO) {
                runCatching { JSONObject(ctx.contentResolver.openInputStream(uri)!!.bufferedReader(Charsets.UTF_8).use { it.readText() }) }
            }
            r.onSuccess { o ->
                if (o.optString("format") == "lingua-progress") pendingImport = o
                else snackbar.showSnackbar("Ese archivo no es una copia de progreso de Lingua.")
            }.onFailure { snackbar.showSnackbar("No se pudo leer el archivo: ${it.message}") }
        }
    }

    SectionTitle("Copia de seguridad")
    Text("Exporta todo tu progreso (tarjetas, historial, guardados, resultados) y los ajustes a un archivo JSON. " +
        "Android también hace copia automática del progreso si la tienes activada.",
        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        Button(onClick = {
            val day = SimpleDateFormat("yyyyMMdd-HHmm", Locale.ROOT).format(Date())
            exportLauncher.launch("lingua-progreso-$day.json")
        }, modifier = Modifier.testTag("export")) { Text("Exportar JSON") }
        OutlinedButton(onClick = { importLauncher.launch(arrayOf("application/json", "text/plain", "*/*")) }) { Text("Importar JSON") }
    }
    SectionTitle("Reiniciar")
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        TextButton(onClick = { confirmReset = settings.lang }) { Text("Borrar progreso de ${settings.lang.label.lowercase()}") }
        TextButton(onClick = { confirmResetAll = true }) { Text("Borrar todo") }
    }

    pendingImport?.let { o ->
        val nCards = o.optJSONArray("cards")?.length() ?: 0
        val nRev = o.optJSONArray("reviews")?.length() ?: 0
        val exported = o.optLong("exported_at").takeIf { it > 0 }?.let { formatDate(it) } ?: "?"
        AlertDialog(
            onDismissRequest = { pendingImport = null },
            title = { Text("Importar copia") },
            text = {
                Text("Copia del $exported con $nCards tarjetas y $nRev repasos.\n\n" +
                    "Combinar: une la copia con lo que ya tienes (de cada tarjeta se queda la versión repasada más recientemente).\n" +
                    "Reemplazar: borra el progreso actual y deja solo el de la copia.\n\nEn ambos casos se restauran también los ajustes guardados en la copia.")
            },
            confirmButton = {
                TextButton(onClick = {
                    pendingImport = null
                    scope.launch {
                        val r = withContext(Dispatchers.IO) { runCatching { vm.progress.importJson(o, replace = false) } }
                        o.optJSONObject("settings")?.let { vm.settingsRepo.fromJson(it) }
                        snackbar.showSnackbar(r.fold({ "Combinado: ${it.cards} tarjetas, ${it.reviews} repasos." }, { "Error: ${it.message}" }))
                    }
                }) { Text("Combinar") }
            },
            dismissButton = {
                TextButton(onClick = {
                    pendingImport = null
                    scope.launch {
                        val r = withContext(Dispatchers.IO) { runCatching { vm.progress.importJson(o, replace = true) } }
                        o.optJSONObject("settings")?.let { vm.settingsRepo.fromJson(it) }
                        snackbar.showSnackbar(r.fold({ "Reemplazado: ${it.cards} tarjetas, ${it.reviews} repasos." }, { "Error: ${it.message}" }))
                    }
                }) { Text("Reemplazar") }
            },
        )
    }
    confirmReset?.let { l ->
        AlertDialog(
            onDismissRequest = { confirmReset = null },
            title = { Text("¿Borrar el progreso de ${l.label.lowercase()}?") },
            text = { Text("Se eliminan sus tarjetas, historial, guardados y resultados. No afecta al contenido. Exporta una copia antes si quieres conservarlo.") },
            confirmButton = { TextButton(onClick = { confirmReset = null; scope.launch(Dispatchers.IO) { vm.progress.resetAll(l) } }) { Text("Borrar") } },
            dismissButton = { TextButton(onClick = { confirmReset = null }) { Text("Cancelar") } },
        )
    }
    if (confirmResetAll) AlertDialog(
        onDismissRequest = { confirmResetAll = false },
        title = { Text("¿Borrar todo el progreso?") },
        text = { Text("Se elimina el progreso de los tres idiomas. Los ajustes se conservan.") },
        confirmButton = { TextButton(onClick = { confirmResetAll = false; scope.launch(Dispatchers.IO) { vm.progress.resetAll(null) } }) { Text("Borrar todo") } },
        dismissButton = { TextButton(onClick = { confirmResetAll = false }) { Text("Cancelar") } },
    )
}
