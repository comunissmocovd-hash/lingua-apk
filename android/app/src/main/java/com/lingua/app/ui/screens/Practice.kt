package com.lingua.app.ui.screens

import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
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
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.lingua.app.AppViewModel
import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Labels
import com.lingua.app.data.Lang
import com.lingua.app.data.Settings
import com.lingua.app.srs.CardKind
import com.lingua.app.srs.Exercise
import com.lingua.app.srs.ExerciseFactory
import com.lingua.app.srs.Fsrs
import com.lingua.app.srs.LangStats
import com.lingua.app.srs.QuizType
import com.lingua.app.srs.ReviewEngine
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SectionTitle
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

// ====================================================================== centro de práctica

@Composable
fun PracticeScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val stats by produceState<LangStats?>(null, lang, version) { value = withContext(Dispatchers.IO) { vm.progress.stats(lang) } }
    ScreenScaffold("Practicar · ${lang.label}", settings) { pad ->
        LazyColumn(
            Modifier.fillMaxSize().testTag("practice_list"),
            contentPadding = PaddingValues(start = 16.dp, end = 16.dp, top = pad.calculateTopPadding() + 8.dp, bottom = 24.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item { LangSwitcher(vm, settings) }
            item {
                val s = stats
                Card(colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer)) {
                    Column(Modifier.fillMaxWidth().padding(16.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                        Text("Repaso espaciado", style = MaterialTheme.typography.titleLarge, color = MaterialTheme.colorScheme.onPrimaryContainer)
                        if (s == null) Text("…") else {
                            val newLeft = (settings.newPerDay - s.newToday).coerceAtLeast(0)
                            Text("Pendientes ahora: ${s.dueNow} · hoy: ${s.dueToday}", color = MaterialTheme.colorScheme.onPrimaryContainer)
                            Text("Tarjetas nuevas hoy: ${s.newToday} de ${settings.newPerDay}" + if (newLeft > 0) " (quedan $newLeft)" else "",
                                color = MaterialTheme.colorScheme.onPrimaryContainer)
                            Text("Repasos hoy: ${s.reviewsToday} · racha: ${s.streak} ${if (s.streak == 1) "día" else "días"}",
                                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onPrimaryContainer)
                        }
                        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            Button(onClick = { nav.go("review/0") }, modifier = Modifier.testTag("start_review")) { Text("Repasar") }
                            OutlinedButton(onClick = { nav.go("review/10") }) { Text("+10 nuevas") }
                        }
                        Text(
                            "Las palabras nuevas se toman por orden de frecuencia" +
                                (if (settings.newLevel != "ALL") " hasta el nivel ${settings.newLevel}" else "") +
                                ". Puedes añadir cualquier palabra, tema o expresión desde su ficha.",
                            style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onPrimaryContainer,
                        )
                    }
                }
            }
            item { SectionTitle("Examencillos") }
            items(QuizType.entries.filter { it != QuizType.ASPECT || lang == Lang.RU }, key = { it.code }) { t ->
                Card(Modifier.fillMaxWidth().clickable { nav.go("quizsetup/${t.code}") }.testTag("quiz_${t.code}")) {
                    Column(Modifier.padding(14.dp)) {
                        Text(t.title, style = MaterialTheme.typography.titleMedium)
                        Text(t.help, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                }
            }
            item { SectionTitle("Más") }
            item {
                Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    LinkCard("Exámenes oficiales y simulacros", "DELF/DALF, TORFL y Certificado de Griego: formato y qué estudiar") { nav.go("exams") }
                    LinkCard("Progreso y estadísticas", "Cobertura por nivel, previsión de repasos, copia de seguridad") { nav.go("progress") }
                    LinkCard("Guardados", "Palabras, temas y expresiones marcados") { nav.go("bookmarks") }
                    LinkCard("Mis tarjetas", "Ver, suspender o borrar tarjetas de repaso") { nav.go("cards") }
                    LinkCard("Ajustes de estudio", "Nuevas por día, tipos de ejercicio, retención") { nav.go("studysettings") }
                }
            }
        }
    }
}

@Composable
fun LinkCard(title: String, subtitle: String, onClick: () -> Unit) {
    Card(Modifier.fillMaxWidth().clickable(onClick = onClick)) {
        Column(Modifier.padding(14.dp)) {
            Text(title, style = MaterialTheme.typography.titleMedium)
            Text(subtitle, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}

// ====================================================================== sesión de repaso

@Composable
fun ReviewScreen(vm: AppViewModel, settings: Settings, nav: Nav, extraNew: Int) {
    val lang = settings.lang
    val scope = rememberCoroutineScope()
    val snackbar = remember { SnackbarHostState() }
    val speakL = rememberSpeak(vm, settings, snackbar)
    val engine = remember(lang) { ReviewEngine(vm.progress, vm.exercises, vm.content, lang, settings) }
    var item by remember { mutableStateOf<ReviewEngine.Item?>(null) }
    var st by remember { mutableStateOf(ExState()) }
    var loading by remember { mutableStateOf(true) }
    var done by remember { mutableStateOf(false) }
    var preview by remember { mutableStateOf<Map<Fsrs.Rating, Double>>(emptyMap()) }
    var busy by remember { mutableStateOf(false) }

    LaunchedEffect(engine) {
        withContext(Dispatchers.IO) { engine.start(extraNew) }
        val first = withContext(Dispatchers.IO) { engine.next() }
        item = first; done = first == null; loading = false
        first?.let { preview = withContext(Dispatchers.IO) { engine.preview(it) } }
    }

    fun grade(r: Fsrs.Rating) {
        val cur = item ?: return
        if (busy) return
        busy = true
        scope.launch {
            val nxt = withContext(Dispatchers.IO) { engine.answer(cur, r); engine.next() }
            st = ExState(); item = nxt; done = nxt == null
            nxt?.let { preview = withContext(Dispatchers.IO) { engine.preview(it) } }
            busy = false
        }
    }

    ScreenScaffold("Repaso · ${lang.label}", settings, onBack = nav::back, snackbar = snackbar) { pad ->
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState())
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            when {
                loading -> Row(Modifier.fillMaxWidth().padding(32.dp), horizontalArrangement = Arrangement.Center) { CircularProgressIndicator() }
                done -> {
                    Text(if (engine.reviewed == 0) "No hay nada pendiente ahora mismo." else "¡Sesión terminada!",
                        style = MaterialTheme.typography.headlineSmall, modifier = Modifier.testTag("review_done"))
                    if (engine.reviewed > 0) Text("Respuestas: ${engine.reviewed} · recordadas: ${engine.correct} (${engine.correct * 100 / engine.reviewed} %)")
                    if (engine.introducedWords > 0) Text("Palabras nuevas incorporadas: ${engine.introducedWords}")
                    Text("Vuelve más tarde: el programa mostrará cada tarjeta justo cuando estés a punto de olvidarla.",
                        style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(onClick = nav::back) { Text("Volver") }
                        OutlinedButton(onClick = { nav.back(); nav.go("review/10") }) { Text("Aprender 10 más") }
                    }
                }
                else -> {
                    val it = item!!
                    Text("Quedan ${engine.remaining + 1} · hechas ${engine.reviewed}", style = MaterialTheme.typography.labelMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant)
                    ExerciseView(it.exercise, st, settings, { t -> speakL(t, lang) }, { s -> st = s }, onOpenLexeme = { id -> nav.lexeme(id) })
                    if (st.revealed) {
                        val sug = suggestedRating(it.exercise, st, settings.acceptNoAccents)
                        Text(if (sug == null) "¿Cómo te ha ido?" else "Valoración sugerida resaltada; puedes cambiarla.",
                            style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                        GradeButtons(preview, sug, ::grade)
                    }
                }
            }
        }
    }
}

// ====================================================================== cuestionarios

@Composable
fun QuizSetupScreen(vm: AppViewModel, settings: Settings, nav: Nav, typeCode: String) {
    val type = QuizType.of(typeCode)
    val lang = settings.lang
    var levels by rememberSaveable { mutableStateOf(setOf<String>()) }
    var category by rememberSaveable { mutableStateOf<String?>(null) }
    var count by rememberSaveable { mutableIntStateOf(if (type == QuizType.MIXED) 30 else 15) }
    val cats by produceState(emptyList<Pair<String, Int>>(), lang) { value = withContext(Dispatchers.IO) { vm.content.categories(lang) } }
    val usesCategory = type in setOf(QuizType.MEANING, QuizType.WORD, QuizType.TYPE_WORD, QuizType.FORMS, QuizType.GENDER, QuizType.LISTENING)
    val usesLevel = type != QuizType.EXPRESSIONS
    ScreenScaffold(type.title, settings, onBack = nav::back) { pad ->
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState())
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            Text(type.help, style = MaterialTheme.typography.bodyLarge)
            Text("Idioma: ${lang.label}", style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
            if (usesLevel) {
                SectionTitle("Nivel (vacío = todos)")
                Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    ContentRepository.LEVELS.forEach { l ->
                        FilterChip(l in levels, { levels = if (l in levels) levels - l else levels + l }, { Text(l) })
                    }
                }
            }
            if (usesCategory) {
                SectionTitle("Tema del vocabulario")
                Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    FilterChip(category == null, { category = null }, { Text("Todos") })
                    cats.forEach { (c, n) -> FilterChip(category == c, { category = c }, { Text("${Labels.category(c)} ($n)") }) }
                }
            }
            SectionTitle("Número de preguntas")
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                listOf(10, 15, 20, 30, 50).forEach { n -> FilterChip(count == n, { count = n }, { Text("$n") }) }
            }
            if (type == QuizType.LISTENING) Text("Necesita la voz de ${lang.label.lowercase()} instalada en el sistema (Ajustes → Voz).",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            Spacer(Modifier.height(8.dp))
            Button(onClick = {
                val lv = levels.sortedBy { ContentRepository.LEVELS.indexOf(it) }.joinToString(",")
                nav.go("quiz/${type.code}?levels=$lv&cat=${category ?: ""}&n=$count")
            }, modifier = Modifier.fillMaxWidth().testTag("quiz_start")) { Text("Empezar") }
            if (settings.autoAddErrors) Text("Los fallos se añadirán a tu repaso espaciado (puedes desactivarlo en Ajustes de estudio).",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            val version by vm.progress.version.collectAsStateWithLifecycle()
            val history by produceState(emptyList<com.lingua.app.srs.QuizResult>(), lang, version) {
                value = withContext(Dispatchers.IO) { vm.progress.quizResults(lang, 200).filter { it.type == type.code }.take(8) }
            }
            if (history.isNotEmpty()) {
                SectionTitle("Resultados anteriores")
                history.forEach { r ->
                    Text("${formatDate(r.ts)} · ${r.level ?: "todos"} · ${r.correct}/${r.total} (${if (r.total > 0) r.correct * 100 / r.total else 0} %)",
                        style = MaterialTheme.typography.bodyMedium)
                }
            }
        }
    }
}

fun formatDate(ts: Long): String = java.text.SimpleDateFormat("d MMM yyyy, HH:mm", java.util.Locale("es", "ES")).format(java.util.Date(ts))

@Composable
fun QuizScreen(vm: AppViewModel, settings: Settings, nav: Nav, typeCode: String, levelsArg: String, catArg: String, count: Int, topicId: String?) {
    val type = QuizType.of(typeCode)
    val lang = if (topicId != null) Lang.of(topicId.substringBefore(":")) else settings.lang
    val levels = levelsArg.split(",").filter { it.isNotBlank() }.ifEmpty { null }
    val snackbar = remember { SnackbarHostState() }
    val speakL = rememberSpeak(vm, settings, snackbar)
    val scope = rememberCoroutineScope()
    var round by remember { mutableIntStateOf(0) }
    val exercises by produceState<List<Exercise>?>(null, round) {
        value = withContext(Dispatchers.IO) {
            runCatching {
                vm.exercises.quiz(ExerciseFactory.QuizSpec(type, lang, levels, catArg.ifBlank { null }, count, topicId), settings.showStress)
            }.getOrDefault(emptyList())
        }
    }
    var index by remember(round) { mutableIntStateOf(0) }
    var st by remember(round) { mutableStateOf(ExState()) }
    val results = remember(round) { mutableStateListOf<Boolean>() }
    val wrong = remember(round) { mutableStateListOf<Exercise>() }
    var started by remember(round) { mutableLongStateOf(System.currentTimeMillis()) }
    var saved by remember(round) { mutableStateOf(false) }

    val title = if (topicId != null) "Practicar el tema" else type.title
    ScreenScaffold(title, settings, onBack = nav::back, snackbar = snackbar) { pad ->
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState())
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            val list = exercises
            when {
                list == null -> Row(Modifier.fillMaxWidth().padding(32.dp), horizontalArrangement = Arrangement.Center) { CircularProgressIndicator() }
                list.isEmpty() -> Text("No hay suficiente material con estos filtros. Prueba con otro nivel o tema.")
                index >= list.size -> {
                    val ok = results.count { it }
                    LaunchedEffect(round) {
                        if (!saved) {
                            saved = true
                            val secs = ((System.currentTimeMillis() - started) / 1000).toInt()
                            withContext(Dispatchers.IO) {
                                vm.progress.saveQuiz(lang, if (topicId != null) "topic" else type.code, levels?.joinToString(","), ok, list.size, secs)
                                if (settings.autoAddErrors && wrong.isNotEmpty()) {
                                    vm.progress.addCards(lang, wrong.map { cardFor(it) }.distinct())
                                }
                            }
                        }
                    }
                    Text("Resultado: $ok / ${list.size}", style = MaterialTheme.typography.headlineMedium, modifier = Modifier.testTag("quiz_result"))
                    LinearProgressIndicator(progress = { ok.toFloat() / list.size }, modifier = Modifier.fillMaxWidth())
                    Text(verdictText(ok * 100 / list.size), style = MaterialTheme.typography.bodyLarge)
                    if (wrong.isNotEmpty()) {
                        SectionTitle("Para repasar")
                        wrong.forEach { w -> Text("• " + summary(w), style = MaterialTheme.typography.bodyMedium) }
                        if (settings.autoAddErrors) Text("Añadidos a tu repaso espaciado.", style = MaterialTheme.typography.bodySmall,
                            color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Button(onClick = { round++ }) { Text("Otra ronda") }
                        OutlinedButton(onClick = nav::back) { Text("Volver") }
                    }
                }
                else -> {
                    val ex = list[index]
                    Text("Pregunta ${index + 1} de ${list.size} · aciertos ${results.count { it }}", style = MaterialTheme.typography.labelMedium,
                        color = MaterialTheme.colorScheme.onSurfaceVariant)
                    LinearProgressIndicator(progress = { index.toFloat() / list.size }, modifier = Modifier.fillMaxWidth())
                    ExerciseView(ex, st, settings, { t -> speakL(t, lang) }, { s ->
                        val wasRevealed = st.revealed
                        st = s
                        if (!wasRevealed && s.revealed) {
                            val ok = isCorrect(ex, s, settings.acceptNoAccents) ?: true
                            results.add(ok)
                            if (!ok) wrong.add(ex)
                        }
                    })
                    if (st.revealed) {
                        Button(onClick = { scope.launch { index++; st = ExState() } }, modifier = Modifier.fillMaxWidth().testTag("quiz_next")) {
                            Text(if (index + 1 < list.size) "Siguiente" else "Ver resultado")
                        }
                    }
                }
            }
        }
    }
}

private fun cardFor(ex: Exercise): Pair<CardKind, String> = when (ex.kind) {
    CardKind.GRAM -> CardKind.GRAM to ex.ref
    CardKind.EXPR -> CardKind.EXPR to ex.ref
    else -> ex.kind to ex.ref
}

private fun summary(ex: Exercise): String = when (ex) {
    is Exercise.Flash -> "${ex.front} → ${ex.back}"
    is Exercise.Typing -> "${ex.prompt} (${ex.promptSub ?: ""}) → ${ex.shownAnswer}"
    is Exercise.Choice -> "${ex.prompt.takeIf { !it.startsWith("¿") && !it.startsWith("Escucha") } ?: ex.promptSub ?: ""} → ${ex.options[ex.correct]}"
}

private fun verdictText(pct: Int) = when {
    pct >= 90 -> "Excelente: este material está dominado."
    pct >= 75 -> "Muy bien. Repasa los fallos y sube de nivel cuando quieras."
    pct >= 50 -> "Aprobado justo: conviene repasar este bloque."
    else -> "Todavía cuesta: practica primero con el repaso espaciado y vuelve a intentarlo."
}

// ====================================================================== ajustes de estudio

@Composable
fun StudySettingsScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    ScreenScaffold("Ajustes de estudio", settings, onBack = nav::back) { pad ->
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState())
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp),
            verticalArrangement = Arrangement.spacedBy(6.dp),
        ) {
            SectionTitle("Tarjetas nuevas por día: ${settings.newPerDay}")
            Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                listOf(0, 5, 10, 15, 20, 30, 50).forEach { n -> FilterChip(settings.newPerDay == n, { vm.update { setNewPerDay(n) } }, { Text("$n") }) }
            }
            Text("Con 0 solo repasas lo que ya has empezado o añadido a mano.", style = MaterialTheme.typography.bodySmall)
            SectionTitle("Máximo de repasos por sesión: ${settings.maxReviews}")
            Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                listOf(50, 100, 200, 500, 9999).forEach { n -> FilterChip(settings.maxReviews == n, { vm.update { setMaxReviews(n) } }, { Text(if (n > 1000) "Sin límite" else "$n") }) }
            }
            SectionTitle("Palabras nuevas hasta el nivel")
            Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                (listOf("ALL") + ContentRepository.LEVELS).forEach { l ->
                    FilterChip(settings.newLevel == l, { vm.update { setNewLevel(l) } }, { Text(if (l == "ALL") "Todos" else l) })
                }
            }
            SectionTitle("Retención deseada: ${(settings.retention * 100).toInt()} %")
            Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                listOf(0.85f, 0.9f, 0.95f).forEach { r -> FilterChip(settings.retention == r, { vm.update { setRetention(r) } }, { Text("${(r * 100).toInt()} %") }) }
            }
            Text("Más retención = intervalos más cortos y más repasos. El 90 % es el equilibrio recomendado por FSRS.",
                style = MaterialTheme.typography.bodySmall)
            SectionTitle("Tipos de ejercicio en el repaso")
            CardKind.entries.forEach { k ->
                val on = k.code in settings.studyKinds
                Row(Modifier.fillMaxWidth().clickable {
                    val nk = if (on) settings.studyKinds - k.code else settings.studyKinds + k.code
                    if (nk.isNotEmpty()) vm.update { setStudyKinds(nk) }
                }.padding(vertical = 4.dp), verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Text(k.label, style = MaterialTheme.typography.bodyLarge)
                        Text(k.help, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    androidx.compose.material3.Switch(checked = on, onCheckedChange = null)
                }
            }
            SectionTitle("Corrección")
            ToggleRow("Aceptar respuestas sin tildes como «casi»", "Se valora como «Difícil» en vez de «Otra vez».", settings.acceptNoAccents) { v -> vm.update { setAcceptNoAccents(v) } }
            ToggleRow("Añadir los fallos de los examencillos al repaso", null, settings.autoAddErrors) { v -> vm.update { setAutoAddErrors(v) } }
            ToggleRow("Pronunciar la respuesta al mostrarla", "Usa la voz del sistema.", settings.speakOnReveal) { v -> vm.update { setSpeakOnReveal(v) } }
            SectionTitle("Recordatorio diario")
            val ctx = androidx.compose.ui.platform.LocalContext.current
            val permLauncher = androidx.activity.compose.rememberLauncherForActivityResult(
                androidx.activity.result.contract.ActivityResultContracts.RequestPermission()
            ) { granted -> vm.setReminder(granted, settings.reminderHour) }
            ToggleRow("Avisarme si tengo repasos pendientes", "Notificación a las ${settings.reminderHour}:00 (requiere permiso de notificaciones).",
                settings.reminderEnabled) { v ->
                if (v && android.os.Build.VERSION.SDK_INT >= 33 && !com.lingua.app.srs.Reminder.canNotify(ctx)) {
                    permLauncher.launch(android.Manifest.permission.POST_NOTIFICATIONS)
                } else vm.setReminder(v, settings.reminderHour)
            }
            if (settings.reminderEnabled) Row(Modifier.horizontalScroll(rememberScrollState()), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                listOf(8, 12, 15, 18, 19, 20, 21, 22).forEach { h -> FilterChip(settings.reminderHour == h, { vm.setReminder(true, h) }, { Text("$h:00") }) }
            }
            HorizontalDivider(Modifier.padding(vertical = 12.dp))
            Text("Algoritmo: FSRS-4.5 con los parámetros por defecto (open-spaced-repetition). Las tarjetas de reconocimiento se gradúan con pasos de 1 y 10 minutos; al dominarlas se añaden las de producción y formas.",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}

@Composable
fun ToggleRow(label: String, help: String?, checked: Boolean, onChange: (Boolean) -> Unit) {
    Row(Modifier.fillMaxWidth().clickable { onChange(!checked) }.padding(vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(label, style = MaterialTheme.typography.bodyLarge)
            if (help != null) Text(help, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        androidx.compose.material3.Switch(checked = checked, onCheckedChange = onChange)
    }
}

// ====================================================================== tarjetas y guardados

@Composable
fun CardsScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    var kind by rememberSaveable { mutableStateOf(CardKind.REC) }
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val counts by produceState(emptyMap<CardKind, Int>(), lang, version) { value = withContext(Dispatchers.IO) { vm.progress.countByKind(lang) } }
    val rows by produceState(emptyList<Pair<com.lingua.app.srs.StoredCard, String>>(), lang, kind, version) {
        value = withContext(Dispatchers.IO) {
            vm.progress.cardsByKind(lang, kind).take(500).map { c ->
                c to when (c.kind) {
                    CardKind.GRAM -> vm.content.topicRow(c.ref.substringBeforeLast("#"))?.title?.let { "$it (#${c.ref.substringAfterLast("#").toIntOrNull()?.plus(1)})" } ?: c.ref
                    CardKind.EXPR -> vm.content.expression(c.ref)?.text ?: c.ref
                    else -> vm.content.row(c.ref)?.let { "${it.display} · ${it.gloss}" } ?: c.ref
                }
            }
        }
    }
    val scope = rememberCoroutineScope()
    ScreenScaffold("Mis tarjetas · ${lang.label}", settings, onBack = nav::back) { pad ->
        LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(top = pad.calculateTopPadding(), bottom = 24.dp)) {
            item {
                Row(Modifier.horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp), horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                    CardKind.entries.forEach { k -> FilterChip(kind == k, { kind = k }, { Text("${k.label} (${counts[k] ?: 0})") }) }
                }
            }
            if (rows.isEmpty()) item { Text("Todavía no hay tarjetas de este tipo.", Modifier.padding(16.dp)) }
            items(rows, key = { it.first.id }) { (c, label) ->
                Row(Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f).clickable(enabled = c.kind !in setOf(CardKind.GRAM, CardKind.EXPR)) { nav.lexeme(c.ref) }) {
                        Text(label, style = MaterialTheme.typography.bodyLarge, fontWeight = if (c.suspended) FontWeight.Light else FontWeight.Normal)
                        val stateTxt = when (c.fsrs.state) {
                            Fsrs.State.NEW -> "nueva"; Fsrs.State.LEARNING -> "aprendiendo"; Fsrs.State.RELEARNING -> "reaprendiendo"
                            Fsrs.State.REVIEW -> "repaso · estabilidad ${Fsrs.formatInterval(c.fsrs.stability)}"
                        }
                        Text(stateTxt + (if (c.fsrs.state != Fsrs.State.NEW) " · próxima: ${formatDate(c.fsrs.due)}" else "") + if (c.suspended) " · suspendida" else "",
                            style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                    }
                    TextButton(onClick = { scope.launch(Dispatchers.IO) { vm.progress.setSuspended(c.id, !c.suspended) } }) { Text(if (c.suspended) "Reactivar" else "Suspender") }
                    TextButton(onClick = { scope.launch(Dispatchers.IO) { vm.progress.deleteCard(c.id) } }) { Text("Borrar") }
                }
                HorizontalDivider()
            }
        }
    }
}

@Composable
fun BookmarksScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val lang = settings.lang
    val version by vm.progress.version.collectAsStateWithLifecycle()
    val items by produceState(emptyList<Triple<String, String, String>>(), lang, version) {
        value = withContext(Dispatchers.IO) {
            vm.progress.bookmarks(lang).map { (id, kind) ->
                val label = when (kind) {
                    "topic" -> vm.content.topicRow(id)?.title ?: id
                    "expression" -> vm.content.expression(id)?.let { "${it.text} — ${it.meaning}" } ?: id
                    else -> vm.content.row(id)?.let { "${it.display} · ${it.gloss}" } ?: id
                }
                Triple(id, kind, label)
            }
        }
    }
    ScreenScaffold("Guardados · ${lang.label}", settings, onBack = nav::back) { pad ->
        LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(top = pad.calculateTopPadding(), bottom = 24.dp)) {
            item { LangSwitcher(vm, settings, Modifier.padding(horizontal = 16.dp)) }
            if (items.isEmpty()) item {
                Text("Aún no has guardado nada. Usa el corazón (♡) en la ficha de una palabra, un tema o una expresión.", Modifier.padding(16.dp))
            }
            items(items, key = { it.first }) { (id, kind, label) ->
                Column(Modifier.fillMaxWidth().clickable(enabled = kind != "expression") {
                    if (kind == "topic") nav.topic(id) else nav.lexeme(id)
                }.padding(horizontal = 16.dp, vertical = 10.dp)) {
                    Text(label, style = MaterialTheme.typography.bodyLarge)
                    Text(when (kind) { "topic" -> "Tema de gramática"; "expression" -> "Expresión"; else -> "Palabra" },
                        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
                HorizontalDivider()
            }
        }
    }
}
