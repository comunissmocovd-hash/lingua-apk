package com.lingua.app.ui.theme

import android.os.Build
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.lerp
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.unit.Density
import com.lingua.app.data.Accent
import com.lingua.app.data.Settings
import com.lingua.app.data.ThemeMode

private fun schemeFor(seed: Color, dark: Boolean): ColorScheme {
    val white = Color.White
    val black = Color.Black
    return if (!dark) lightColorScheme(
        primary = seed,
        onPrimary = white,
        primaryContainer = lerp(seed, white, 0.82f),
        onPrimaryContainer = lerp(seed, black, 0.55f),
        secondary = lerp(seed, Color(0xFF6B6B6B), 0.5f),
        secondaryContainer = lerp(seed, white, 0.9f),
        onSecondaryContainer = lerp(seed, black, 0.6f),
        tertiary = Color(0xFF7A5900),
        tertiaryContainer = Color(0xFFFFE08A),
        surface = Color(0xFFFCFCFF),
        surfaceVariant = lerp(seed, white, 0.93f),
        background = Color(0xFFFCFCFF),
    ) else darkColorScheme(
        primary = lerp(seed, white, 0.45f),
        onPrimary = lerp(seed, black, 0.7f),
        primaryContainer = lerp(seed, black, 0.45f),
        onPrimaryContainer = lerp(seed, white, 0.85f),
        secondary = lerp(seed, white, 0.55f),
        secondaryContainer = lerp(seed, black, 0.6f),
        onSecondaryContainer = lerp(seed, white, 0.85f),
        tertiary = Color(0xFFF2C14E),
        tertiaryContainer = Color(0xFF5A4300),
        surface = Color(0xFF121316),
        surfaceVariant = lerp(seed, black, 0.75f),
        background = Color(0xFF121316),
    )
}

@Composable
fun LinguaTheme(settings: Settings, content: @Composable () -> Unit) {
    val dark = when (settings.theme) {
        ThemeMode.SYSTEM -> isSystemInDarkTheme()
        ThemeMode.LIGHT -> false
        ThemeMode.DARK -> true
    }
    val ctx = LocalContext.current
    val scheme = if (settings.accent == Accent.DINAMICO && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
        if (dark) dynamicDarkColorScheme(ctx) else dynamicLightColorScheme(ctx)
    } else schemeFor(Color(settings.accent.argb), dark)

    // Tamaño de letra propio de la app, que se suma al del sistema
    val base = LocalDensity.current
    CompositionLocalProvider(LocalDensity provides Density(base.density, base.fontScale * settings.fontScale)) {
        MaterialTheme(colorScheme = scheme, content = content)
    }
}

/** Colores fijos para el estado de verificación (legibles en claro y oscuro). */
object StatusColors {
    val verified = Color(0xFF2E7D32)
    val single = Color(0xFF1565C0)
    val ai = Color(0xFF8E6A00)
    val pending = Color(0xFFC62828)
    val irregular = Color(0xFFB23C17)
}
