# Fase 2 — Esqueleto de la app · Informe

## Entregado
- App nativa Kotlin + Jetpack Compose (Material 3), minSdk 26 (Android 8), sin conexión.
- Contenido leído desde `assets/content.db` con SQLite directo (sin red). Búsqueda FTS4 compatible con el SQLite de Android 8.
- Pantallas: Inicio (secciones reordenables), Léxico (filtros por categoría gramatical, nivel, categoría temática, irregulares y orden), ficha de palabra (pronunciación, transliteración/IPA, notas, ejemplos con audio, paradigmas completos, procedencia), Gramática (temas, tablas, errores frecuentes), Dificultades, Preposiciones, Buscar (formas flexionadas, sin tildes, también en español), Ajustes, Fuentes y licencias.
- Personalización: tema claro/oscuro/sistema, 7 colores de acento (incluido el dinámico de Android 12+), tamaño de letra 85–160 %, margen superior extra 0–48 dp (además de la zona segura de cámara/notch), orden de secciones, transliteración, acento ruso, IPA, estados de verificación, velocidad de voz.
- Voz: síntesis del sistema (el-GR, ru-RU, fr-FR); si falta la voz, la app ofrece instalarla.

## Compilación y pruebas
- `Compilar APK` (GitHub Actions): cada push publica el APK en *Releases* (`build-N`), firmado siempre con la misma clave para poder actualizar encima.
- `Pruebas en emulador`: 4 pruebas (3 de datos + 1 de navegación completa con capturas) en Android 8.0 (API 26) y Android 14 (API 34). Ambas pasan.

## Decisiones
- Pulsar una pestaña inferior lleva siempre a su pantalla raíz (comportamiento predecible).
- Los datos del usuario (guardadas, progreso) llegarán con Room en F5–F6; el contenido se mantiene en una base de datos separada de solo lectura.
