# Fase 3 · Bloque 2 (palabras ≈1001–2000 por idioma)

## el
- Lexemas totales: 1991 · estados: {'single_source': 834, 'verified': 1152, 'ai_draft': 5}
- MCER (heurístico): {'A1': 865, 'A2': 615, 'B1': 309, 'B2': 154, 'C1': 48}
- Expresiones totales: {'idiom': 30, 'proverb': 8, 'collocation': 10, 'slang': 4}

## ru
- Lexemas totales: 1990 · estados: {'verified': 1637, 'single_source': 331, 'ai_draft': 22}
- MCER (heurístico): {'A1': 1048, 'A2': 481, 'B1': 324, 'B2': 122, 'C1': 15}
- Expresiones totales: {'idiom': 25, 'proverb': 11, 'collocation': 8, 'slang': 4}

## fr
- Lexemas totales: 1981 · estados: {'verified': 1945, 'single_source': 7, 'ai_draft': 29}
- MCER (heurístico): {'A1': 848, 'A2': 617, 'B1': 362, 'B2': 130, 'C1': 24}
- Expresiones totales: {'idiom': 25, 'proverb': 10, 'collocation': 8, 'slang': 5}

## Cambios técnicos de este bloque
- Griego: nuevas clases de deponentes `DEP-oume` (ασχολούμαι, αρνούμαι, κινούμαι) y `DEP-ieme` (αναρωτιέμαι, βαριέμαι, γεννιέμαι); el aumento interno se aplica también a la 1.ª y 2.ª del plural del aoristo (ανέφερα → αναφέραμε), lo que redujo las discrepancias con UniMorph; imperfectos con aumento interno o sinicesis fijados a mano (περιείχα, συμμετείχα, βελτίωνα, άδειαζα) y paradigmas completos para κλαίω y συμβαίνω (solo 3.ª persona).
- Ruso: cuando OpenRussian marca dos acentos admitidos en una forma (кру́пны́) se muestran como dos variantes (кру́пны, крупны́); nuevas correcciones justificadas en `ru_overrides.py` (уча́сток/те́ни inanimados, жа́рьте, дви́гайся, гру́ши, тамо́жен, серёг, пруд/в пруду́).
- Francés: resoluciones documentadas para fier, mou/molle, fiancé, plurales de uso (ciseaux, échecs, félicitations…) y locuciones adverbiales.
- Retiradas por no poder verificarse: σπάω, εξαρτώμαι, συλλαμβάνω, μωβ, спеть (OpenRussian lo confunde con «madurar»), скачать (dato corrupto), refaire (ausente en Verbiste), entre otras.
