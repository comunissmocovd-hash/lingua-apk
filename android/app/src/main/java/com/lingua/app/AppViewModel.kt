package com.lingua.app

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.lingua.app.data.ContentRepository
import com.lingua.app.data.Settings
import com.lingua.app.data.SettingsRepository
import com.lingua.app.tts.Speaker
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

class AppViewModel(app: Application) : AndroidViewModel(app) {
    val content = ContentRepository(app)
    val settingsRepo = SettingsRepository(app)
    val speaker = Speaker(app)

    val settings: StateFlow<Settings?> = settingsRepo.settings
        .stateIn(viewModelScope, SharingStarted.Eagerly, null)

    fun update(block: suspend SettingsRepository.() -> Unit) {
        viewModelScope.launch { settingsRepo.block() }
    }

    override fun onCleared() {
        speaker.shutdown()
    }
}
