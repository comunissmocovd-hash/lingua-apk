# Fase 4 · Bloque 1: gramática A1–A2

| Idioma | Temas (total) | Nuevos | Dificultades prevalentes | Tablas |
|---|---|---|---|---|
| Griego | 19 | 16 | 7 | 30 |
| Ruso | 18 | 15 | 9 | 43 |
| Francés | 19 | 16 | 10 | 29 |

Contenido 0.7.0-g1 · app 0.8.0-f4b1.

## Método
- Cada tema: explicación, objetivos, errores frecuentes (forma errónea → correcta → por qué), ejemplos con traducción, tablas, palabras del léxico relacionadas, competencia de examen (Ellinomatheia, TORFL, DELF) y referencias bibliográficas.
- Las tablas de paradigmas se **generan a partir de las formas ya validadas** del léxico (Hunspell/UniMorph, OpenRussian/OpenCorpora, Lexique/Verbiste); las tablas de resumen redactadas llevan estado `ai_draft`.
- Ejemplos comprobados con el diccionario de control de cada idioma; en ruso se acentúan automáticamente con el índice validado (ambigüedades resueltas a mano).
- Los textos explicativos son redacción propia (`ai_draft`), contrastada con: Holton–Mackridge–Philippaki-Warburton y Triantafyllidis (griego); Wade y la Русская грамматика de 1980 (ruso); Grevisse–Goosse, Riegel et al. y Bescherelle (francés).

## Infraestructura
- La base de datos viaja comprimida (`assets/content.db.gz`, ≈11 MB) y se descomprime en el primer arranque: el APK baja de ≈64 MB a ≈23 MB y el repositorio deja de acercarse al límite de GitHub.
- `tools/pack_assets.py` sustituye la copia manual.

## Limitaciones
- Los pronombres рус. наш y ваш y los numerales e interrogativos griegos (ένας, ποιος, εγώ) carecen de paradigma en el léxico: sus tablas son redactadas.
- Las referencias son a obras estándar; no se citan páginas concretas.
