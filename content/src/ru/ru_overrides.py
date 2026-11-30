"""Correcciones manuales a OpenRussian, cada una justificada.
SET: (tags) -> forma (con acento). DROP: prefijos de etiquetas que se eliminan. ADD: formas nuevas."""
OVERRIDES = {
    "год": {
        "why": "OpenRussian da el plural arcaico лета́ (solo vivo en gen. pl. лет tras numerales). Plural estándar: го́ды (coloquial года́). Prep. о го́де; locativo в году́.",
        "SET": {("N", "NOM", "PL"): "го́ды, года́", ("N", "DAT", "PL"): "года́м", ("N", "ACC", "PL"): "го́ды, года́",
                ("N", "INS", "PL"): "года́ми", ("N", "ESS", "PL"): "года́х", ("N", "GEN", "PL"): "лет, годо́в",
                ("N", "ESS", "SG"): "го́де"},
        "ADD": [(("N", "LOC", "SG"), "году́")],
    },
    "мясо": {"why": "Sustantivo no contable: el plural (мяса́ 'tipos de carne') es técnico; se omite en la ficha.", "DROP": [("N", "NOM", "PL"), ("N", "GEN", "PL"), ("N", "DAT", "PL"), ("N", "ACC", "PL"), ("N", "INS", "PL"), ("N", "ESS", "PL")]},
    "церковь": {"why": "Limpieza de un artefacto («о церквя́х») en OpenRussian.", "SET": {("N", "ESS", "PL"): "церква́х, церквя́х"}},
    "больной": {"why": "OpenRussian da un comparativo truncado («больн»); больной carece de comparativo sintético de uso.", "DROP": [("ADJ", "CMPR")]},
}
LEMMA_ALIASES = {"деньги": "деньга"}  # OpenCorpora lematiza el pluralia tantum como «деньга»
