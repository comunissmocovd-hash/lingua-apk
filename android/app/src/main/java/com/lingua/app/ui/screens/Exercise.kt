package com.lingua.app.ui.screens

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.focus.FocusRequester
import androidx.compose.ui.focus.focusRequester
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import com.lingua.app.data.Settings
import com.lingua.app.srs.Exercise
import com.lingua.app.srs.ExerciseFactory
import com.lingua.app.srs.Fsrs
import com.lingua.app.srs.Verdict
import com.lingua.app.ui.components.Pill
import com.lingua.app.ui.components.SpeakButton
import com.lingua.app.ui.components.highlighted
import com.lingua.app.ui.theme.StatusColors

/** Estado de respuesta de un ejercicio (se guarda por fuera para sobrevivir a recomposiciones). */
data class ExState(val revealed: Boolean = false, val typed: String = "", val verdict: Verdict? = null, val chosen: Int? = null)

/** ¿Acertó? (null en las tarjetas de autoevaluación). */
fun isCorrect(ex: Exercise, st: ExState, acceptNoAccents: Boolean): Boolean? = when (ex) {
    is Exercise.Flash -> null
    is Exercise.Typing -> st.verdict == Verdict.CORRECT || (st.verdict == Verdict.ACCENT && acceptNoAccents)
    is Exercise.Choice -> st.chosen == ex.correct
}

/** Valoración que se sugiere tras un ejercicio corregido automáticamente. */
fun suggestedRating(ex: Exercise, st: ExState, acceptNoAccents: Boolean): Fsrs.Rating? = when (ex) {
    is Exercise.Flash -> null
    is Exercise.Typing -> when (st.verdict) {
        Verdict.CORRECT -> Fsrs.Rating.GOOD
        Verdict.ACCENT -> if (acceptNoAccents) Fsrs.Rating.HARD else Fsrs.Rating.AGAIN
        else -> Fsrs.Rating.AGAIN
    }
    is Exercise.Choice -> if (st.chosen == ex.correct) Fsrs.Rating.GOOD else Fsrs.Rating.AGAIN
}

private val keyboardHint = mapOf(
    com.lingua.app.data.Lang.EL to "Necesitas el teclado griego del sistema. Si solo faltan las tildes, se acepta como «casi».",
    com.lingua.app.data.Lang.RU to "Necesitas el teclado ruso del sistema. No hace falta escribir el acento; е y ё valen igual.",
    com.lingua.app.data.Lang.FR to "Escribe sin artículo. Si solo fallan los acentos, se acepta como «casi».",
)

@Composable
fun ExerciseView(
    ex: Exercise,
    st: ExState,
    settings: Settings,
    speak: (String) -> Unit,
    onState: (ExState) -> Unit,
    onOpenLexeme: ((String) -> Unit)? = null,
) {
    LaunchedEffect(ex) {
        if (ex is Exercise.Choice && ex.autoSpeak && ex.speakPrompt != null) speak(ex.speakPrompt)
    }
    Column(Modifier.fillMaxWidth(), verticalArrangement = Arrangement.spacedBy(10.dp)) {
        val tag = when (ex) { is Exercise.Flash -> ex.tag; is Exercise.Typing -> ex.tag; is Exercise.Choice -> ex.tag }
        Row(horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            Pill(ex.kind.label, MaterialTheme.colorScheme.primary)
            tag?.let { Pill(it, MaterialTheme.colorScheme.secondary) }
        }
        when (ex) {
            is Exercise.Flash -> FlashView(ex, st, settings, speak, onState)
            is Exercise.Typing -> TypingView(ex, st, settings, speak, onState)
            is Exercise.Choice -> ChoiceView(ex, st, speak, onState)
        }
        if (st.revealed && ex.lexemeId != null && onOpenLexeme != null) {
            TextButton(onClick = { onOpenLexeme(ex.lexemeId!!) }) { Text("Ver ficha completa de la palabra") }
        }
    }
}

@Composable
private fun BigPrompt(text: String, sub: String?, speakText: String?, speak: (String) -> Unit) {
    Card(Modifier.fillMaxWidth(), colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer)) {
        Row(Modifier.padding(16.dp), verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text(text, style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.SemiBold,
                    color = MaterialTheme.colorScheme.onPrimaryContainer, modifier = Modifier.testTag("exercise_prompt"))
                if (!sub.isNullOrBlank()) Text(sub, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onPrimaryContainer)
            }
            if (speakText != null) SpeakButton { speak(speakText) }
        }
    }
}

@Composable
private fun FlashView(ex: Exercise.Flash, st: ExState, settings: Settings, speak: (String) -> Unit, onState: (ExState) -> Unit) {
    BigPrompt(ex.front, ex.frontSub, ex.speak, speak)
    if (!st.revealed) {
        Button(onClick = {
            onState(st.copy(revealed = true))
            if (settings.speakOnReveal && ex.speak != null) speak(ex.speak)
        }, modifier = Modifier.fillMaxWidth().testTag("reveal")) { Text("Mostrar respuesta") }
    } else {
        Card(Modifier.fillMaxWidth()) {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
                Text(ex.back, style = MaterialTheme.typography.titleLarge)
                ex.backSub?.let { Text(it, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant) }
                ex.example?.let { e ->
                    Spacer(Modifier.height(4.dp))
                    Text(highlighted(e.text, e.highlight), style = MaterialTheme.typography.bodyLarge)
                    if (settings.showTranslit && e.translit != null) Text(e.translit, style = MaterialTheme.typography.bodySmall)
                    Text(e.es, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
                }
            }
        }
    }
}

@Composable
private fun TypingView(ex: Exercise.Typing, st: ExState, settings: Settings, speak: (String) -> Unit, onState: (ExState) -> Unit) {
    BigPrompt(ex.prompt, ex.promptSub, null, speak)
    val focus = androidx.compose.runtime.remember { FocusRequester() }
    LaunchedEffect(ex) { runCatching { focus.requestFocus() } }
    val submit = {
        if (!st.revealed) {
            val v = ExerciseFactory.check(st.typed, ex.answers, ex.lang, ex.stripArticles)
            onState(st.copy(revealed = true, verdict = v))
            if (settings.speakOnReveal && ex.speak != null) speak(ex.speak)
        }
    }
    OutlinedTextField(
        value = st.typed, onValueChange = { if (!st.revealed) onState(st.copy(typed = it)) },
        label = { Text("Tu respuesta") }, singleLine = true, enabled = !st.revealed,
        keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.None, autoCorrectEnabled = false, imeAction = ImeAction.Done),
        keyboardActions = KeyboardActions(onDone = { submit() }),
        modifier = Modifier.fillMaxWidth().focusRequester(focus).testTag("answer_field"),
    )
    if (!st.revealed) {
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            Button(onClick = submit, modifier = Modifier.weight(1f).testTag("check")) { Text("Comprobar") }
            OutlinedButton(onClick = { onState(st.copy(revealed = true, verdict = Verdict.WRONG)) }, modifier = Modifier.weight(1f)) { Text("No lo sé") }
        }
        Text(keyboardHint[ex.lang] ?: "", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
    } else {
        val (msg, color) = when (st.verdict) {
            Verdict.CORRECT -> "¡Correcto!" to StatusColors.verified
            Verdict.ACCENT -> (if (settings.acceptNoAccents) "Casi: revisa las tildes o acentos" else "Incorrecto: faltan o sobran tildes") to StatusColors.ai
            else -> (if (st.typed.isBlank()) "Respuesta" else "Incorrecto") to StatusColors.pending
        }
        Card(Modifier.fillMaxWidth()) {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(4.dp)) {
                Text(msg, color = color, fontWeight = FontWeight.SemiBold)
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(ex.shownAnswer, style = MaterialTheme.typography.titleLarge, modifier = Modifier.weight(1f))
                    if (ex.speak != null) SpeakButton { speak(ex.speak) }
                }
                ex.extra?.takeIf { it.isNotBlank() }?.let { Text(it, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant) }
            }
        }
    }
}

@Composable
private fun ChoiceView(ex: Exercise.Choice, st: ExState, speak: (String) -> Unit, onState: (ExState) -> Unit) {
    BigPrompt(ex.prompt, ex.promptSub, ex.speakPrompt, speak)
    ex.options.forEachIndexed { i, o ->
        val isRight = i == ex.correct
        val chosen = st.chosen == i
        val border = when {
            !st.revealed -> MaterialTheme.colorScheme.outline
            isRight -> StatusColors.verified
            chosen -> StatusColors.pending
            else -> MaterialTheme.colorScheme.outlineVariant
        }
        OutlinedButton(
            onClick = { if (!st.revealed) onState(st.copy(revealed = true, chosen = i)) },
            border = BorderStroke(if (st.revealed && (isRight || chosen)) 2.dp else 1.dp, border),
            colors = ButtonDefaults.outlinedButtonColors(contentColor = MaterialTheme.colorScheme.onSurface),
            modifier = Modifier.fillMaxWidth().testTag("option_$i"),
        ) {
            Text(
                (if (st.revealed && isRight) "✓ " else if (st.revealed && chosen) "✗ " else "") + o,
                textAlign = TextAlign.Start, modifier = Modifier.fillMaxWidth(), style = MaterialTheme.typography.bodyLarge,
            )
        }
    }
    if (st.revealed && !ex.explanation.isNullOrBlank()) {
        Card(Modifier.fillMaxWidth()) {
            Text(ex.explanation, style = MaterialTheme.typography.bodyMedium, modifier = Modifier.padding(12.dp))
        }
    }
}

/** Botones de autoevaluación con el intervalo previsto bajo cada uno. */
@Composable
fun GradeButtons(preview: Map<Fsrs.Rating, Double>, suggested: Fsrs.Rating?, onGrade: (Fsrs.Rating) -> Unit) {
    Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(4.dp)) {
        Fsrs.Rating.entries.forEach { r ->
            val color = when (r) {
                Fsrs.Rating.AGAIN -> StatusColors.pending; Fsrs.Rating.HARD -> StatusColors.ai
                Fsrs.Rating.GOOD -> StatusColors.verified; Fsrs.Rating.EASY -> StatusColors.single
            }
            val primary = suggested == null || suggested == r
            Column(Modifier.weight(1f), horizontalAlignment = Alignment.CenterHorizontally) {
                val pad = PaddingValues(horizontal = 2.dp, vertical = 8.dp)
                val label: @Composable () -> Unit = {
                    Text(r.label, maxLines = 1, softWrap = false, style = MaterialTheme.typography.labelMedium, textAlign = TextAlign.Center)
                }
                if (primary) Button(onClick = { onGrade(r) }, colors = ButtonDefaults.buttonColors(containerColor = color), contentPadding = pad,
                    modifier = Modifier.fillMaxWidth().testTag("grade_${r.name}")) { label() }
                else OutlinedButton(onClick = { onGrade(r) }, contentPadding = pad, modifier = Modifier.fillMaxWidth().testTag("grade_${r.name}")) { label() }
                Text(preview[r]?.let { Fsrs.formatInterval(it) } ?: "", style = MaterialTheme.typography.labelSmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
        }
    }
}
