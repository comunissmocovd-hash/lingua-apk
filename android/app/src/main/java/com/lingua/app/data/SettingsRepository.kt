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
    PRACTICE("Practicar y repasar"),
    EXAMS("Exámenes oficiales"),
    PROGRESS("Progreso"),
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
    // --- estudio (fase 5)
    val newPerDay: Int = 15,
    val maxReviews: Int = 200,
    val retention: Float = 0.9f,
    val acceptNoAccents: Boolean = true,
    val autoAddErrors: Boolean = true,
    val studyKinds: Set<String> = setOf("rec", "prod", "form", "gender", "aspect", "gram", "expr"),
    val newLevel: String = "ALL",
    val speakOnReveal: Boolean = false,
    val reminderEnabled: Boolean = false,
    val reminderHour: Int = 19,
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
        val newPerDay = intPreferencesKey("new_per_day")
        val maxReviews = intPreferencesKey("max_reviews")
        val retention = floatPreferencesKey("retention")
        val noAccents = booleanPreferencesKey("accept_no_accents")
        val autoAdd = booleanPreferencesKey("auto_add_errors")
        val kinds = stringPreferencesKey("study_kinds")
        val newLevel = stringPreferencesKey("new_level")
        val speakReveal = booleanPreferencesKey("speak_on_reveal")
        val reminder = booleanPreferencesKey("reminder_enabled")
        val reminderHour = intPreferencesKey("reminder_hour")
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
            newPerDay = p[K.newPerDay] ?: d.newPerDay,
            maxReviews = p[K.maxReviews] ?: d.maxReviews,
            retention = p[K.retention] ?: d.retention,
            acceptNoAccents = p[K.noAccents] ?: d.acceptNoAccents,
            autoAddErrors = p[K.autoAdd] ?: d.autoAddErrors,
            studyKinds = p[K.kinds]?.split(",")?.filter { it.isNotBlank() }?.toSet() ?: d.studyKinds,
            newLevel = p[K.newLevel] ?: d.newLevel,
            speakOnReveal = p[K.speakReveal] ?: d.speakOnReveal,
            reminderEnabled = p[K.reminder] ?: d.reminderEnabled,
            reminderHour = p[K.reminderHour] ?: d.reminderHour,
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
    suspend fun setNewPerDay(v: Int) = context.dataStore.edit { it[K.newPerDay] = v }
    suspend fun setMaxReviews(v: Int) = context.dataStore.edit { it[K.maxReviews] = v }
    suspend fun setRetention(v: Float) = context.dataStore.edit { it[K.retention] = v }
    suspend fun setAcceptNoAccents(v: Boolean) = context.dataStore.edit { it[K.noAccents] = v }
    suspend fun setAutoAddErrors(v: Boolean) = context.dataStore.edit { it[K.autoAdd] = v }
    suspend fun setStudyKinds(v: Set<String>) = context.dataStore.edit { it[K.kinds] = v.joinToString(",") }
    suspend fun setNewLevel(v: String) = context.dataStore.edit { it[K.newLevel] = v }
    suspend fun setSpeakOnReveal(v: Boolean) = context.dataStore.edit { it[K.speakReveal] = v }
    suspend fun setReminder(enabled: Boolean, hour: Int) = context.dataStore.edit { it[K.reminder] = enabled; it[K.reminderHour] = hour }

    /** Ajustes en JSON para la copia de seguridad. */
    fun toJson(s: Settings): org.json.JSONObject = org.json.JSONObject().apply {
        put("theme", s.theme.name); put("accent", s.accent.name); put("font_scale", s.fontScale.toDouble()); put("extra_top_margin", s.extraTopMargin)
        put("section_order", s.sectionOrder.joinToString(",") { it.name }); put("show_translit", s.showTranslit); put("show_stress", s.showStress)
        put("show_ipa", s.showIpa); put("show_status", s.showStatus); put("lang", s.lang.code); put("tts_rate", s.ttsRate.toDouble())
        put("new_per_day", s.newPerDay); put("max_reviews", s.maxReviews); put("retention", s.retention.toDouble())
        put("accept_no_accents", s.acceptNoAccents); put("auto_add_errors", s.autoAddErrors); put("study_kinds", s.studyKinds.joinToString(","))
        put("new_level", s.newLevel); put("speak_on_reveal", s.speakOnReveal); put("reminder_enabled", s.reminderEnabled); put("reminder_hour", s.reminderHour)
    }

    suspend fun fromJson(o: org.json.JSONObject) = context.dataStore.edit { p ->
        o.optString("theme").takeIf { it.isNotBlank() }?.let { p[K.theme] = it }
        o.optString("accent").takeIf { it.isNotBlank() }?.let { p[K.accent] = it }
        if (o.has("font_scale")) p[K.font] = o.getDouble("font_scale").toFloat()
        if (o.has("extra_top_margin")) p[K.top] = o.getInt("extra_top_margin")
        o.optString("section_order").takeIf { it.isNotBlank() }?.let { p[K.order] = it }
        if (o.has("show_translit")) p[K.translit] = o.getBoolean("show_translit")
        if (o.has("show_stress")) p[K.stress] = o.getBoolean("show_stress")
        if (o.has("show_ipa")) p[K.ipa] = o.getBoolean("show_ipa")
        if (o.has("show_status")) p[K.status] = o.getBoolean("show_status")
        o.optString("lang").takeIf { it.isNotBlank() }?.let { p[K.lang] = it }
        if (o.has("tts_rate")) p[K.rate] = o.getDouble("tts_rate").toFloat()
        if (o.has("new_per_day")) p[K.newPerDay] = o.getInt("new_per_day")
        if (o.has("max_reviews")) p[K.maxReviews] = o.getInt("max_reviews")
        if (o.has("retention")) p[K.retention] = o.getDouble("retention").toFloat()
        if (o.has("accept_no_accents")) p[K.noAccents] = o.getBoolean("accept_no_accents")
        if (o.has("auto_add_errors")) p[K.autoAdd] = o.getBoolean("auto_add_errors")
        o.optString("study_kinds").takeIf { it.isNotBlank() }?.let { p[K.kinds] = it }
        o.optString("new_level").takeIf { it.isNotBlank() }?.let { p[K.newLevel] = it }
        if (o.has("speak_on_reveal")) p[K.speakReveal] = o.getBoolean("speak_on_reveal")
        if (o.has("reminder_enabled")) p[K.reminder] = o.getBoolean("reminder_enabled")
        if (o.has("reminder_hour")) p[K.reminderHour] = o.getInt("reminder_hour")
    }

    suspend fun resetAppearance() = context.dataStore.edit {
        it.remove(K.theme); it.remove(K.accent); it.remove(K.font); it.remove(K.top); it.remove(K.order)
    }
}
