# Lingua — griego moderno, ruso y francés (APK Android, sin conexión)

App de aprendizaje para hispanohablantes, hasta C1. Contenido verificable con fuentes abiertas, sin bloqueos de progreso.

## Qué incluye (versión 1.0.0)
- ≈ 4900 palabras por idioma con formas completas, ejemplos, AFI/transliteración y nivel orientativo.
- Gramática A1–C1 (48–52 temas por idioma), dificultades prevalentes, preposiciones y casos, expresiones y refranes.
- Repaso espaciado FSRS, examencillos y simulacros, progreso con copia de seguridad JSON y recordatorio diario.
- Formato de DELF/DALF, TORFL (ТРКИ) y Certificado de Griego por nivel, con fuentes.

## Estructura
- `content/` — esquemas y fuentes editables del contenido (léxico, irregulares, correcciones revisadas).
- `tools/` — pipeline en Python que genera, contrasta y empaqueta el contenido (`tools/run_all.sh`).
- `build/` — paquetes validados (`el.json`, `ru.json`, `fr.json`) y `content.db`.
- `android/` — app Kotlin + Jetpack Compose (minSdk 26).
- `docs/` — informes de cada fase.

## Compilación
Cada push a `main` compila el APK en GitHub Actions, pasa las pruebas unitarias y lo publica en **Releases** (`build-N`). La rama `dev` compila y ejecuta las pruebas en emulador (API 26 y 34) sin publicar.

## Licencias de los datos
Wiktionary no se usa directamente. Datos de OpenRussian, OpenCorpora, Lexique, UniMorph y wordfreq: CC BY-SA. Ver la pantalla «Fuentes y licencias» de la app.
