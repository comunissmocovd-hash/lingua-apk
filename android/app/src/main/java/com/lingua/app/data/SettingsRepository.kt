package com.lingua.app.data

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.floatPreferencesKey
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

private val Context.dataStore: DataStore<Preferences> by preferencesDataStore(name = "settings")

enum class ThemeMode(val label: String) { SYSTEM("Sistema"), LIGHT("Claro"), DARK("Oscuro") }

enum class Accent(val label: String, val argb: Long) {
    AZUL("Azul Egeo", 0xFF1F5F99),
    VERDE("Verde oliva", 0xFF4C6B1F),
    GRANATE("Granate", 0xFF9A2A3A),
    AMBAR("Ámbar", 0xFF9A6200),
    VIOLETA("Violeta", 0xFF5E4BA8),
    PIZARRA("Pizarra", 0xFF41525F),
    DINAMICO("Del fondo de pantalla (Android 12+)", 0xFF1F5F99),
}

/** Secciones de la pantalla de inicio cuyo orden se puede personalizar. */
enum class Section(val label: String) {
    LEXICON("Léxico"),
    GRAMMAR("Gramática"),
    DIFFICULTIES("Dificultades prevalentes"),
    PREPOSITIONS("Preposiciones y casos"),
    EXPRESSIONS("Expresiones y refranes"),
    QUIZZES("Examencillos"),
}

data class Settings(
    val theme: ThemeMode = ThemeMode.SYSTEM,
    val accent: Accent = Accent.AZUL,
    val fontScale: Float = 1f,
    val extraTopMargin: Int = 0,
    val sectionOrder: List<Section> = Section.entries.toList(),
    val showTranslit: Boolean = true,
    val showStress: Boolean = true,
    val showIpa: Boolean = true,
    val showStatus: Boolean = true,
    val lang: Lang = Lang.EL,
    val ttsRate: Float = 0.9f,
)

class SettingsRepository(private val context: Context) {
    private object K {
        val theme = stringPreferencesKey("theme")
        val accent = stringPreferencesKey("accent")
        val font = floatPreferencesKey("font_scale")
        val top = intPreferencesKey("extra_top_margin")
        val order = stringPreferencesKey("section_order")
        val translit = booleanPreferencesKey("show_translit")
        val stress = booleanPreferencesKey("show_stress")
        val ipa = booleanPreferencesKey("show_ipa")
        val status = booleanPreferencesKey("show_status")
        val lang = stringPreferencesKey("lang")
        val rate = floatPreferencesKey("tts_rate")
    }

    val settings: Flow<Settings> = context.dataStore.data.map { p ->
        val d = Settings()
        val order = p[K.order]?.split(",")?.mapNotNull { n -> Section.entries.firstOrNull { it.name == n } } ?: emptyList()
        Settings(
            theme = p[K.theme]?.let { runCatching { ThemeMode.valueOf(it) }.getOrNull() } ?: d.theme,
            accent = p[K.accent]?.let { runCatching { Accent.valueOf(it) }.getOrNull() } ?: d.accent,
            fontScale = p[K.font] ?: d.fontScale,
            extraTopMargin = p[K.top] ?: d.extraTopMargin,
            // secciones nuevas que no estuvieran en el orden guardado se añaden al final
            sectionOrder = order + Section.entries.filter { it !in order },
            showTranslit = p[K.translit] ?: d.showTranslit,
            showStress = p[K.stress] ?: d.showStress,
            showIpa = p[K.ipa] ?: d.showIpa,
            showStatus = p[K.status] ?: d.showStatus,
            lang = p[K.lang]?.let { Lang.of(it) } ?: d.lang,
            ttsRate = p[K.rate] ?: d.ttsRate,
        )
    }

    suspend fun setTheme(v: ThemeMode) = context.dataStore.edit { it[K.theme] = v.name }
    suspend fun setAccent(v: Accent) = context.dataStore.edit { it[K.accent] = v.name }
    suspend fun setFontScale(v: Float) = context.dataStore.edit { it[K.font] = v }
    suspend fun setExtraTopMargin(v: Int) = context.dataStore.edit { it[K.top] = v }
    suspend fun setSectionOrder(v: List<Section>) = context.dataStore.edit { it[K.order] = v.joinToString(",") { s -> s.name } }
    suspend fun setShowTranslit(v: Boolean) = context.dataStore.edit { it[K.translit] = v }
    suspend fun setShowStress(v: Boolean) = context.dataStore.edit { it[K.stress] = v }
    suspend fun setShowIpa(v: Boolean) = context.dataStore.edit { it[K.ipa] = v }
    suspend fun setShowStatus(v: Boolean) = context.dataStore.edit { it[K.status] = v }
    suspend fun setLang(v: Lang) = context.dataStore.edit { it[K.lang] = v.code }
    suspend fun setTtsRate(v: Float) = context.dataStore.edit { it[K.rate] = v }
    suspend fun resetAppearance() = context.dataStore.edit {
        it.remove(K.theme); it.remove(K.accent); it.remove(K.font); it.remove(K.top); it.remove(K.order)
    }
}
