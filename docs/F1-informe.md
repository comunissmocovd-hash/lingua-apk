# Fase 1 — Pipeline de contenido y piloto · Informe

## Entregables
| Entregable | Ruta |
|---|---|
| Esquema del contenido (JSON Schema) | `content/schema/content.schema.json` |
| Esquema de la copia de seguridad del progreso | `content/schema/progress-export.schema.json` |
| Fuentes del piloto (150 lemas/idioma, editables) | `content/src/{el,ru,fr}/lexicon_pilot.txt` |
| Irregulares y correcciones revisadas | `content/src/el/el_irregular.py`, `*_resolutions.py`, `ru_overrides.py` |
| Generador morfológico del griego | `tools/morph_el.py` |
| Pipeline completo (reproducible) | `tools/run_all.sh` |
| Paquetes validados | `build/{el,ru,fr}.json` |
| Base de datos para la app (SQLite, Room/FTS4) | `build/content.db` (1,8 MB) |

## Fuentes realmente usadas (todas abiertas)
- **Frecuencia:** wordfreq (CC BY-SA 4.0).
- **Griego:** formas generadas por reglas a partir de clase flexiva + partes principales, y confirmadas contra **Hunspell el_GR** (828 000 formas) y **UniMorph-ell**.
- **Ruso:** **OpenRussian** (formas + acento), contrastado con **OpenCorpora/pymorphy3**.
- **Francés:** **Verbiste** (conjugación), **Lexique 3.83** (género, plural, femenino, pronunciación por forma), **ipa-dict** e **UniMorph-fra**.
- **Glosas, notas y ejemplos:** redacción propia (marcada como IA); cada ejemplo pasa controles automáticos.

## Resultados de verificación
| | Griego | Ruso | Francés |
|---|---|---|---|
| Lemas | 150 | 150 | 150 |
| Formas flexionadas | 2 912 | 1 918 | 2 518 |
| Formas confirmadas por fuente externa | 2 912 (100 %) | 1 918 (100 %) | 2 463 (97,8 %)¹ |
| Celdas cotejadas a nivel de etiqueta | 1 388 (UniMorph) | 1 918 (OpenCorpora) | 1 592 (UniMorph) |
| Lemas «verificados» (≥ 2 fuentes) | 86 | 132 | 149 |
| Lemas de fuente única² | 64 | 18 | 1 |
| Lemas pendientes | 0 | 0 | 0 |
| Ejemplos sin avisos | 150/150 | 150/150 | 150/150 |

¹ Las 55 restantes son formas regulares de tiempos literarios (pretérito simple 2.ª pl., imperfecto de subjuntivo) que no aparecen en los corpus; quedan como «solo Verbiste».
² Griego: adverbios y palabras que UniMorph no recoge (solo Hunspell). Ruso: adverbios y «кофе»; el **acento** ruso es siempre de fuente única (OpenRussian).

### Discrepancias encontradas y resueltas (16)
- Ruso **год**: OpenRussian daba el plural arcaico *лета́*; corregido a *го́ды/года́*, gen. *лет*, prep. *о го́де*, locativo *в году́*. **OpenCorpora no lo detectó** (también asocia *лета* a *год*): demuestra que dos fuentes no bastan cuando comparten origen.
- Ruso: limpieza de artefactos (*церковь*, *больной*), *мясо* sin plural, *быть* (presente *есть* y futuro *бу́ду*).
- Francés: UniMorph erróneo en *que nous allions*; *payer* y *asseoir* con doble conjugación (se muestran ambas); IPA con *e* caduca → `/aʃ(ə)te/`; *hier* `/jɛʁ/ ~ /ijɛʁ/`.
- Griego: UniMorph escribe *ζούν* (contra la norma monotónica) → *ζουν*.

## Gramática del piloto (3 temas por idioma, con tablas generadas desde formas validadas)
- **Griego:** masculinos en -ος/-ας/-ης y desplazamiento del acento · aoristo activo/pasivo y cambios consonánticos (+ tabla de partes principales de los 49 verbos) · preposiciones y caso.
- **Ruso:** parentesco irregular (мать, дочь, отец, брат, сын, сестра) · aspecto verbal · preposiciones y caso (18 entradas).
- **Francés:** liaison · irregulares de alta frecuencia (8 tablas) · partitivos y negación.

## Limitaciones conocidas (para F3–F4)
1. El **nivel MCER** es orientativo por frecuencia agregada del lema; no es oficial.
2. La **irregularidad por celda** solo está marcada en griego; en ruso y francés se marca por lema.
3. Los textos gramaticales y los ejemplos son redacción propia (IA) con controles automáticos. Ninguna persona los ha revisado.
4. No hay acceso a Wiktionary, Tatoeba ni Google Maven desde este entorno. El APK se compilará en GitHub Actions.
