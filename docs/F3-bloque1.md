# Fase 3 · Bloque 1 (≈1000 palabras por idioma)

## el
- Lexemas: 999 · estados: {'single_source': 431, 'verified': 564, 'ai_draft': 4}
- Categorías gramaticales: {'noun': 499, 'verb': 185, 'adj': 139, 'adv': 94, 'det': 4, 'num': 15, 'pron': 19, 'conj': 14, 'part': 6, 'prep': 13, 'interj': 11}
- MCER (heurístico por frecuencia): {'A1': 632, 'A2': 246, 'B1': 89, 'B2': 26, 'C1': 6}
- Expresiones: {'idiom': 16, 'proverb': 5, 'collocation': 5, 'slang': 2}

## ru
- Lexemas: 1012 · estados: {'single_source': 215, 'verified': 787, 'ai_draft': 10}
- Categorías gramaticales: {'prep': 29, 'conj': 12, 'part': 16, 'pron': 31, 'adv': 126, 'num': 17, 'adj': 122, 'noun': 433, 'verb': 222, 'interj': 4}
- MCER (heurístico por frecuencia): {'A1': 689, 'A2': 230, 'B1': 76, 'B2': 15, 'C1': 2}
- Expresiones: {'idiom': 13, 'proverb': 7, 'collocation': 4, 'slang': 2}

## fr
- Lexemas: 1000 · estados: {'verified': 985, 'ai_draft': 13, 'single_source': 2}
- Categorías gramaticales: {'prep': 26, 'det': 15, 'pron': 32, 'adj': 119, 'adv': 72, 'conj': 12, 'num': 12, 'interj': 4, 'verb': 227, 'noun': 481}
- MCER (heurístico por frecuencia): {'A1': 629, 'A2': 278, 'B1': 85, 'B2': 7, 'C1': 1}
- Expresiones: {'idiom': 13, 'proverb': 6, 'collocation': 4, 'slang': 2}

## Limitaciones conocidas
- Glosas, ejemplos y notas de uso son redacción de Claude (estado `ai_draft` en la ficha de procedencia de cada ejemplo); se comprueba que todas las palabras del ejemplo existen en el diccionario de control y, en ruso, el acento se resuelve con fuentes (OpenRussian/OpenCorpora) o se marca.
- Griego: los paradigmas se generan por reglas y se contrastan con Hunspell el_GR y UniMorph; `single_source` = confirmado por una sola fuente.
- El nivel MCER es una estimación por frecuencia (wordfreq), no una lista oficial.
- Expresiones y refranes: redacción de Claude, sin fuente fraseológica abierta descargable en este entorno; marcadas `ai_draft`.
