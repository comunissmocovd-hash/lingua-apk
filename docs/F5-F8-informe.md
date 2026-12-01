# Fases 5–8 · Práctica, progreso, exámenes y revisión final

Versión de la app: **1.0.0** · contenido `1.0.0+<hash>` (ver `android/app/src/main/assets/content.version`).

## F5 · Repaso espaciado y examencillos

- **Planificador FSRS-4.5** (`srs/Fsrs.kt`) con pasos de aprendizaje de 1 y 10 min, reaprendizaje de 10 min, retención objetivo configurable (80–95 %) y garantía de orden Difícil ≤ Bien < Fácil. Cubierto por pruebas unitarias (`src/test/.../SrsUnitTest.kt`).
- **Tipos de tarjeta**: reconocer, producir (escribir), formas, género, aspecto (ruso), errores de gramática y expresiones. Las palabras nuevas entran por orden de frecuencia (15 al día por defecto, filtrables por nivel); al consolidarse el reconocimiento se añaden las de producción y formas.
- **Examencillos**: significado, palabra, escribir, formas, género, aspecto, gramática («¿correcto o incorrecto?»), expresiones, «escucha y elige» y **simulacro mixto**; filtros por nivel y categoría; los fallos pasan al repaso si se desea.
- Botón **«Practicar este tema»** en cada tema de gramática y **«Añadir al repaso»** en palabras, temas y expresiones; **guardados** (corazón).
- **Recordatorio diario** opcional (WorkManager, permiso de notificaciones en Android 13+).

## F6 · Progreso y copia de seguridad

- Pantalla **Progreso**: resumen, racha, cobertura por nivel (palabras en estudio y consolidadas, temas leídos y practicados), repasos de 30 días, previsión de 14 días, últimos examencillos.
- **Exportar / importar JSON** (formato `lingua-progress` v1) con combinación (gana el repaso más reciente) o sustitución, restauración opcional de ajustes y borrado por idioma. La copia automática de Android incluye el progreso y los ajustes, nunca el contenido.
- El progreso no bloquea nada: todo el contenido sigue accesible en cualquier orden.

## F7 · Alineación con los exámenes oficiales

Pantalla **Exámenes oficiales** (desde Inicio o Practicar): formato por nivel A1–C1, duración, puntuación, regla de aprobado, léxico mínimo (ruso), qué entrena la app en cada prueba, temas de gramática relacionados con su estado, barra de preparación y acceso a simulacro / gramática / léxico del nivel. Datos en `tools/exams.py` con fuentes.

| Examen | Verificado | [PENDIENTE DE VERIFICACIÓN] |
|---|---|---|
| DELF A1–B2, DALF C1 | Duraciones, /25 por prueba, 50/100 con mínimo 5/25, extensión de textos | — |
| Certificado de Griego A1–Γ1 | Tareas, minutos y puntos por destreza, duración total, 60 % por destreza, calificaciones | — |
| ТРКИ-1 (B1), ТРКИ-2 (B2) | Tiempos y puntos de los cinco subtests, 66 % (60 % en uno), léxico mínimo | — |
| ТЭУ (A1), ТБУ (A2), ТРКИ-3 (C1) | Léxico mínimo, 66 % por subtest | Tiempos y puntos por subtest |

**Gramática añadida (sin quitar nada)**: 13 temas nuevos.

- Francés (+6): números, fechas y hora (A1); pronombres tónicos (A1); preposiciones con lugares (A2); perífrasis *venir de / être en train de / être sur le point de* (A2); indefinidos y negación (B1); subjuntivo pasado (B2).
- Ruso (+4): alternancias del presente y verbos en -овать/-авать (A2); учить / изучать / учиться / заниматься, знать / уметь / мочь (A2); себя, сам, друг друга (B1); verbos de posición стоять/ставить… (B1).
- Griego (+3): hora, días y fechas con ordinales (A1); usos del genitivo (A2); reflexivo y recíproco (B1).

Totales: francés 52 temas, ruso 49, griego 48 (90 de ellos marcados como dificultades prevalentes).

## F8 · Revisión

- **Acentos rusos**: se revisaron las 188 desambiguaciones automáticas de homógrafos; 68 frases se corrigieron con `content/src/ru/stress_context.tsv` (p. ej. *Как дела́*, *мои́ слова́*, *Я плачу́ за обе́д*, imperativos *Проходи́те*, *Входи́те*). Una auditoría de los acentos escritos a mano en la gramática corrigió *словаре́й, наме́рен, коро́че, Доро́гу, Скажи́, на столе́*.
- **Expresiones duplicadas** entre ficheros (14) eliminadas; identificadores estables por hash.
- **Interfaz**: botones de valoración que no cabían en pantallas de 320 dp, AFI con barras dobles, pantalla de progreso que no mostraba la copia de seguridad mientras cargaba, categorías «Ciencia» e «Historia» sin etiqueta.
- **Pruebas**: unitarias JVM (FSRS y corrección de respuestas) y en emulador Android 8 (API 26) y 14 (API 34): navegación, búsqueda, repaso, examencillo completo, progreso, exámenes y simulacro, con capturas.

## Limitaciones conocidas

- Los niveles MCER del léxico son orientativos (por frecuencia), no listas oficiales.
- La app no evalúa expresión oral ni escrita; la voz es la síntesis del sistema (hay que tener instalada la voz de cada idioma).
- Contenido redactado por IA (temas, ejemplos de gramática, expresiones) aparece como «Borrador IA»; el léxico y las formas proceden de fuentes externas validadas.
