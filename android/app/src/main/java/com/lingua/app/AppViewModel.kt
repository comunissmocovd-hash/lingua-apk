package com.lingua.app

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Settings
import com.lingua.app.data.SettingsRepository
import com.lingua.app.srs.ExerciseFactory
import com.lingua.app.srs.ProgressStore
import com.lingua.app.srs.Reminder
import kotlinx.coroutines.flow.first
import com.lingua.app.tts.Speaker
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

class AppViewModel(app: Application) : AndroidViewModel(app) {
    val content = ContentRepository(app)
    val settingsRepo = SettingsRepository(app)
    val speaker = Speaker(app)
    val progress = ProgressStore(app)
    val exercises = ExerciseFactory(content)

    val settings: StateFlow<Settings?> = settingsRepo.settings
        .stateIn(viewModelScope, SharingStarted.Eagerly, null)

    init {
        // vuelve a programar el recordatorio (p. ej. tras actualizar la app)
        viewModelScope.launch {
            val s = settingsRepo.settings.first()
            if (s.reminderEnabled) Reminder.schedule(getApplication(), true, s.reminderHour)
        }
    }

    fun setReminder(enabled: Boolean, hour: Int) {
        update { setReminder(enabled, hour) }
        Reminder.schedule(getApplication(), enabled, hour)
    }

    fun update(block: suspend SettingsRepository.() -> Unit) {
        viewModelScope.launch { settingsRepo.block() }
    }

    override fun onCleared() {
        speaker.shutdown()
    }
}
