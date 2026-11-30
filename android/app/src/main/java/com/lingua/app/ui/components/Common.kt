package com.lingua.app.ui.components

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.horizontalScroll
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBars
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.layout.windowInsetsTopHeight
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.material.icons.filled.Search
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Settings
import com.lingua.app.data.Status
import com.lingua.app.ui.theme.StatusColors

/** Andamio común: barra superior que respeta la zona de la cámara/notch + margen extra configurable. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ScreenScaffold(
    title: String,
    settings: Settings,
    onBack: (() -> Unit)? = null,
    snackbar: SnackbarHostState? = null,
    actions: @Composable RowScope.() -> Unit = {},
    content: @Composable (PaddingValues) -> Unit,
) {
    Scaffold(
        contentWindowInsets = WindowInsets(0, 0, 0, 0),
        snackbarHost = { if (snackbar != null) SnackbarHost(snackbar) },
        topBar = {
            Column(Modifier.background(MaterialTheme.colorScheme.surface)) {
                Spacer(Modifier.windowInsetsTopHeight(WindowInsets.statusBars))
                if (settings.extraTopMargin > 0) Spacer(Modifier.height(settings.extraTopMargin.dp))
                TopAppBar(
                    title = { Text(title, maxLines = 1, overflow = TextOverflow.Ellipsis) },
                    navigationIcon = {
                        if (onBack != null) IconButton(onClick = onBack) {
                            Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Atrás")
                        }
                    },
                    actions = actions,
                    windowInsets = WindowInsets(0, 0, 0, 0),
                    colors = TopAppBarDefaults.topAppBarColors(containerColor = MaterialTheme.colorScheme.surface),
                )
            }
        },
    ) { content(it) }
}

@Composable
fun StatusBadge(status: Status, modifier: Modifier = Modifier) {
    val c = when (status) {
        Status.VERIFIED -> StatusColors.verified
        Status.SINGLE -> StatusColors.single
        Status.AI -> StatusColors.ai
        Status.PENDING -> StatusColors.pending
    }
    Pill(status.label, c, modifier)
}

@Composable
fun Pill(text: String, color: Color, modifier: Modifier = Modifier) {
    Box(
        modifier
            .border(1.dp, color, RoundedCornerShape(50))
            .padding(horizontal = 8.dp, vertical = 2.dp)
    ) { Text(text, color = color, style = MaterialTheme.typography.labelSmall) }
}

@Composable
fun SearchAction(onClick: () -> Unit) {
    IconButton(onClick = onClick) { Icon(androidx.compose.material.icons.Icons.Filled.Search, contentDescription = "Buscar") }
}

@Composable
fun SpeakButton(onClick: () -> Unit) {
    IconButton(onClick = onClick) { Icon(Icons.Filled.PlayArrow, contentDescription = "Escuchar") }
}

@Composable
fun SectionTitle(text: String, modifier: Modifier = Modifier) {
    Text(text, style = MaterialTheme.typography.titleMedium, color = MaterialTheme.colorScheme.primary,
        modifier = modifier.padding(top = 16.dp, bottom = 6.dp))
}

/** Resalta en negrita las palabras del texto que coinciden (sin tildes) con [highlight]. */
fun highlighted(text: String, highlight: String?): AnnotatedString {
    if (highlight.isNullOrBlank()) return AnnotatedString(text)
    val target = ContentRepository.normalize(highlight)
    val word = Regex("[\\p{L}\\p{M}]+")
    return buildAnnotatedString {
        var last = 0
        for (m in word.findAll(text)) {
            append(text.substring(last, m.range.first))
            if (ContentRepository.normalize(m.value) == target) {
                withStyle(SpanStyle(fontWeight = FontWeight.Bold, color = Color(0xFF1565C0))) { append(m.value) }
            } else append(m.value)
            last = m.range.last + 1
        }
        append(text.substring(last))
    }
}

/** Tabla con columna de etiquetas y desplazamiento horizontal. */
@Composable
fun GridTable(
    columns: List<String>,
    rows: List<Pair<String, List<String>>>,
    irregular: (rowIdx: Int, colIdx: Int) -> Boolean = { _, _ -> false },
    labelWidth: Int = 108,
    cellMin: Int = 104,
) {
    val line = MaterialTheme.colorScheme.outlineVariant
    Column(
        Modifier
            .fillMaxWidth()
            .border(1.dp, line, RoundedCornerShape(8.dp))
            .horizontalScroll(rememberScrollState())
    ) {
        if (columns.any { it.isNotBlank() }) {
            Row(Modifier.background(MaterialTheme.colorScheme.surfaceVariant)) {
                Spacer(Modifier.width(labelWidth.dp))
                columns.forEach {
                    Text(it, style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.SemiBold,
                        modifier = Modifier.widthIn(min = cellMin.dp).padding(8.dp))
                }
            }
        }
        rows.forEachIndexed { r, (label, cells) ->
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text(label, style = MaterialTheme.typography.labelMedium, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    modifier = Modifier.width(labelWidth.dp).padding(8.dp))
                cells.forEachIndexed { c, v ->
                    val irr = irregular(r, c)
                    Text(
                        v, style = MaterialTheme.typography.bodyMedium,
                        color = if (irr) StatusColors.irregular else MaterialTheme.colorScheme.onSurface,
                        fontWeight = if (irr) FontWeight.SemiBold else FontWeight.Normal,
                        modifier = Modifier.widthIn(min = cellMin.dp).padding(8.dp),
                    )
                }
            }
        }
    }
}

/** Renderizador mínimo de Markdown: párrafos, **negrita**, *cursiva*, listas y tablas con barras. */
@Composable
fun MarkdownText(md: String) {
    val lines = md.lines()
    var i = 0
    Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
        while (i < lines.size) {
            val l = lines[i].trimEnd()
            when {
                l.isBlank() -> { i++ }
                l.trimStart().startsWith("|") -> {
                    val block = mutableListOf<List<String>>()
                    while (i < lines.size && lines[i].trimStart().startsWith("|")) {
                        val cells = lines[i].trim().trim('|').split("|").map { it.trim() }
                        if (!cells.all { it.matches(Regex(":?-{2,}:?")) }) block.add(cells)
                        i++
                    }
                    if (block.isNotEmpty()) {
                        val header = block.first()
                        GridTable(columns = header.drop(1), rows = block.drop(1).map { it.first() to it.drop(1) }, labelWidth = 96, cellMin = 80)
                    }
                }
                l.startsWith("#") -> {
                    Text(inline(l.trimStart('#').trim()), style = MaterialTheme.typography.titleSmall); i++
                }
                l.trimStart().startsWith("- ") || l.trimStart().startsWith("* ") -> {
                    Row(Modifier.padding(start = 8.dp)) {
                        Text("•  ", style = MaterialTheme.typography.bodyMedium)
                        Text(inline(l.trimStart().substring(2)), style = MaterialTheme.typography.bodyMedium)
                    }
                    i++
                }
                else -> {
                    val para = StringBuilder(l)
                    i++
                    while (i < lines.size && lines[i].isNotBlank() && !lines[i].trimStart().let { it.startsWith("- ") || it.startsWith("|") || it.startsWith("#") }) {
                        para.append(' ').append(lines[i].trim()); i++
                    }
                    Text(inline(para.toString()), style = MaterialTheme.typography.bodyMedium)
                }
            }
        }
    }
}

private val inlineRe = Regex("\\*\\*(.+?)\\*\\*|\\*(.+?)\\*")

fun inline(s: String): AnnotatedString = buildAnnotatedString {
    var last = 0
    for (m in inlineRe.findAll(s)) {
        append(s.substring(last, m.range.first))
        val bold = m.groups[1]?.value
        if (bold != null) withStyle(SpanStyle(fontWeight = FontWeight.Bold)) { append(bold) }
        else withStyle(SpanStyle(fontStyle = FontStyle.Italic)) { append(m.groups[2]?.value ?: "") }
        last = m.range.last + 1
    }
    append(s.substring(last))
}
