# Lingua — griego moderno, ruso y francés (APK Android, sin conexión)

App de aprendizaje para hispanohablantes, hasta C1. Contenido verificable con fuentes abiertas, sin bloqueos de progreso.

## Estructura
- `content/` — esquemas y fuentes editables del contenido (léxico, irregulares, correcciones revisadas).
- `tools/` — pipeline en Python que genera, contrasta y empaqueta el contenido (`tools/run_all.sh`).
- `build/` — paquetes validados (`el.json`, `ru.json`, `fr.json`) y `content.db`.
- `android/` — app Kotlin + Jetpack Compose (minSdk 26).
- `docs/` — informes de cada fase.

## Compilación
Cada push a `main` compila el APK en GitHub Actions y lo publica en **Releases** (`build-N`).

## Licencias de los datos
Wiktionary no se usa directamente. Datos de OpenRussian, OpenCorpora, Lexique, UniMorph y wordfreq: CC BY-SA. Ver la pantalla «Fuentes y licencias» de la app.
