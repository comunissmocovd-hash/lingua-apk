package com.lingua.app.ui.screens

import android.content.Intent
import android.net.Uri
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.Clear
import androidx.compose.material.icons.filled.KeyboardArrowDown
import androidx.compose.material.icons.filled.KeyboardArrowUp
import androidx.compose.material3.FilterChip
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Switch
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import com.lingua.app.AppViewModel
import com.lingua.app.data.Accent
import com.lingua.app.data.Lang
import com.lingua.app.data.LexemeRow
import com.lingua.app.data.Settings
import com.lingua.app.data.SourceInfo
import com.lingua.app.data.ThemeMode
import com.lingua.app.ui.Nav
import com.lingua.app.ui.components.ScreenScaffold
import com.lingua.app.ui.components.SectionTitle
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext

@Composable
fun SearchScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    var q by rememberSaveable { mutableStateOf("") }
    var all by rememberSaveable { mutableStateOf(true) }
    val scope: Lang? = if (all) null else settings.lang
    val results by produceState(initialValue = emptyList<LexemeRow>(), q, scope) {
        delay(150) // pequeña espera mientras se escribe
        value = if (q.isBlank()) emptyList() else withContext(Dispatchers.IO) { runCatching { vm.content.search(q, scope) }.getOrDefault(emptyList()) }
    }
    ScreenScaffold("Buscar", settings) { pad ->
        LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(top = pad.calculateTopPadding(), bottom = 24.dp)) {
            item {
                Column(Modifier.padding(horizontal = 16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(
                        value = q, onValueChange = { q = it }, singleLine = true, modifier = Modifier.fillMaxWidth(),
                        label = { Text("Palabra, forma flexionada o traducción") },
                        trailingIcon = { if (q.isNotEmpty()) IconButton(onClick = { q = "" }) { Icon(Icons.Filled.Clear, "Borrar") } },
                    )
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        FilterChip(all, { all = true }, { Text("Los tres idiomas") })
                        FilterChip(!all, { all = false }, { Text("Solo ${settings.lang.label.lowercase()}") })
                    }
                    Text(
                        "No hace falta escribir tildes ni acentos. Puedes buscar formas flexionadas (дочери, εγραψα, yeux) o la traducción española (hermana).",
                        style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
            }
            items(results, key = { it.id }) { r ->
                LexemeListItem(r, settings, showLang = true) { nav.lexeme(r.id) }
                HorizontalDivider()
            }
            if (q.isNotBlank() && results.isEmpty()) item {
                Text("Sin resultados.", modifier = Modifier.padding(16.dp))
            }
        }
    }
}

@Composable
private fun SwitchRow(label: String, help: String?, checked: Boolean, onChange: (Boolean) -> Unit) {
    Row(Modifier.fillMaxWidth().clickable { onChange(!checked) }.padding(vertical = 6.dp), verticalAlignment = Alignment.CenterVertically) {
        Column(Modifier.weight(1f)) {
            Text(label, style = MaterialTheme.typography.bodyLarge)
            if (help != null) Text(help, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
        Switch(checked = checked, onCheckedChange = onChange)
    }
}

@Composable
fun SettingsScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    var font by remember(settings.fontScale) { mutableFloatStateOf(settings.fontScale) }
    var top by remember(settings.extraTopMargin) { mutableFloatStateOf(settings.extraTopMargin.toFloat()) }
    var rate by remember(settings.ttsRate) { mutableFloatStateOf(settings.ttsRate) }
    val ctx = LocalContext.current
    ScreenScaffold("Ajustes", settings) { pad ->
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState())
                .padding(top = pad.calculateTopPadding()).padding(horizontal = 16.dp).padding(bottom = 32.dp)
        ) {
            SectionTitle("Tema")
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                ThemeMode.entries.forEach { m -> FilterChip(settings.theme == m, { vm.update { setTheme(m) } }, { Text(m.label) }) }
            }
            SectionTitle("Color de acento")
            Accent.entries.forEach { a ->
                Row(
                    Modifier.fillMaxWidth().clickable { vm.update { setAccent(a) } }.padding(vertical = 6.dp),
                    verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(12.dp),
                ) {
                    Surface(Modifier.size(28.dp), shape = CircleShape, color = Color(a.argb)) {}
                    Text(a.label, Modifier.weight(1f))
                    if (settings.accent == a) Icon(Icons.Filled.Check, contentDescription = "Seleccionado")
                }
            }
            SectionTitle("Tamaño de letra: ${(font * 100).toInt()} %")
            Slider(value = font, onValueChange = { font = it }, valueRange = 0.85f..1.6f, steps = 14,
                onValueChangeFinished = { vm.update { setFontScale(font) } })
            Text("Ejemplo: Η μητέρα · ма́терью · nous‿avons", style = MaterialTheme.typography.bodyLarge)
            SectionTitle("Margen superior extra: ${top.toInt()} dp")
            Text("La app ya respeta la zona de la cámara; añade más espacio si tu pantalla lo necesita.",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            Slider(value = top, onValueChange = { top = it }, valueRange = 0f..48f, steps = 11,
                onValueChangeFinished = { vm.update { setExtraTopMargin(top.toInt()) } })

            SectionTitle("Orden de las secciones de inicio")
            settings.sectionOrder.forEachIndexed { i, s ->
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text("${i + 1}. ${s.label}", Modifier.weight(1f))
                    IconButton(enabled = i > 0, onClick = {
                        val l = settings.sectionOrder.toMutableList(); l.add(i - 1, l.removeAt(i)); vm.update { setSectionOrder(l) }
                    }) { Icon(Icons.Filled.KeyboardArrowUp, "Subir") }
                    IconButton(enabled = i < settings.sectionOrder.lastIndex, onClick = {
                        val l = settings.sectionOrder.toMutableList(); l.add(i + 1, l.removeAt(i)); vm.update { setSectionOrder(l) }
                    }) { Icon(Icons.Filled.KeyboardArrowDown, "Bajar") }
                }
            }

            SectionTitle("Ayudas de lectura")
            SwitchRow("Transliteración", "Griego (ELOT 743) y ruso (ISO 9)", settings.showTranslit) { v -> vm.update { setShowTranslit(v) } }
            SwitchRow("Acento ruso marcado", "Desactívalo para leer como un nativo", settings.showStress) { v -> vm.update { setShowStress(v) } }
            SwitchRow("IPA (francés)", null, settings.showIpa) { v -> vm.update { setShowIpa(v) } }
            SwitchRow("Mostrar estado de verificación", "Verificado, fuente única, borrador IA, pendiente", settings.showStatus) { v -> vm.update { setShowStatus(v) } }

            SectionTitle("Voz: velocidad ${"%.2f".format(rate)}×")
            Slider(value = rate, onValueChange = { rate = it }, valueRange = 0.5f..1.3f, steps = 7,
                onValueChangeFinished = { vm.update { setTtsRate(rate) } })
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = { runCatching { ctx.startActivity(vm.speaker.installVoicesIntent()) } }) { Text("Instalar voces") }
                OutlinedButton(onClick = { runCatching { ctx.startActivity(Intent("com.android.settings.TTS_SETTINGS").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)) } }) { Text("Ajustes de voz") }
            }
            Text("La app usa la voz sintética del sistema, que funciona sin conexión una vez descargadas las voces de griego, ruso y francés.",
                style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)

            SectionTitle("Contenido")
            val version by produceState("…") { value = withContext(Dispatchers.IO) { vm.content.contentVersion() } }
            Text("Versión del contenido: $version", style = MaterialTheme.typography.bodyMedium)
            TextButton(onClick = { nav.go("sources") }) { Text("Fuentes y licencias") }
            TextButton(onClick = { vm.update { resetAppearance() } }) { Text("Restablecer apariencia") }
        }
    }
}

@Composable
fun SourcesScreen(vm: AppViewModel, settings: Settings, nav: Nav) {
    val sources by produceState(initialValue = emptyList<SourceInfo>()) { value = withContext(Dispatchers.IO) { vm.content.sources() } }
    val ctx = LocalContext.current
    ScreenScaffold("Fuentes y licencias", settings, onBack = nav::back) { pad ->
        LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(top = pad.calculateTopPadding(), bottom = 24.dp, start = 16.dp, end = 16.dp)) {
            item {
                Text("El contenido combina datos abiertos con redacción propia. Los datos con licencia CC BY-SA se redistribuyen bajo la misma licencia.",
                    style = MaterialTheme.typography.bodyMedium, modifier = Modifier.padding(vertical = 8.dp))
            }
            items(sources, key = { it.id }) { s ->
                Column(Modifier.fillMaxWidth().clickable(enabled = s.url != null) {
                    runCatching { ctx.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(s.url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)) }
                }.padding(vertical = 10.dp)) {
                    Text(s.name, style = MaterialTheme.typography.titleSmall)
                    Text("Licencia: ${s.license}", style = MaterialTheme.typography.bodySmall)
                    s.note?.let { Text(it, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant) }
                    s.url?.let { Text(it, style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.primary) }
                }
                HorizontalDivider()
            }
        }
    }
}
