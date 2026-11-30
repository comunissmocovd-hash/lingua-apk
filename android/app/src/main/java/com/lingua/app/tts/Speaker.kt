package com.lingua.app.tts

import android.content.Context
import android.content.Intent
import android.speech.tts.TextToSpeech
import com.lingua.app.data.Lang
import java.util.Locale

/** Voz sintética sin conexión del sistema (las voces el/ru/fr se descargan desde los ajustes de Android). */
class Speaker(context: Context) : TextToSpeech.OnInitListener {
    private val app = context.applicationContext
    private val tts = TextToSpeech(app, this)
    @Volatile private var ready = false

    override fun onInit(status: Int) {
        ready = status == TextToSpeech.SUCCESS
    }

    enum class Availability { READY, MISSING_VOICE, NOT_READY }

    fun availability(lang: Lang): Availability {
        if (!ready) return Availability.NOT_READY
        return when (tts.isLanguageAvailable(Locale.forLanguageTag(lang.ttsTag))) {
            TextToSpeech.LANG_AVAILABLE, TextToSpeech.LANG_COUNTRY_AVAILABLE, TextToSpeech.LANG_COUNTRY_VAR_AVAILABLE -> Availability.READY
            else -> Availability.MISSING_VOICE
        }
    }

    fun speak(text: String, lang: Lang, rate: Float = 0.9f): Availability {
        val a = availability(lang)
        if (a != Availability.READY) return a
        tts.language = Locale.forLanguageTag(lang.ttsTag)
        tts.setSpeechRate(rate)
        // La tilde de acento ruso (U+0301) confunde a algunos motores de voz
        tts.speak(text.replace("́", ""), TextToSpeech.QUEUE_FLUSH, null, "lingua-${System.nanoTime()}")
        return a
    }

    fun installVoicesIntent(): Intent =
        Intent(TextToSpeech.Engine.ACTION_INSTALL_TTS_DATA).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)

    fun shutdown() = tts.shutdown()
}
