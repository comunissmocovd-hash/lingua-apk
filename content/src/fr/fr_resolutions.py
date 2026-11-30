"""Discrepancias revisadas (francés)."""
RESOLUTIONS = {
    "payer": {"_merge": "Dos conjugaciones admitidas (Académie): je paie / je paye, je paierai / je payerai. Se muestran ambas."},
    "asseoir": {"_merge": "Dos conjugaciones admitidas: je m'assieds / je m'assois. Se muestran ambas (la primera, más formal)."},
    "nouveau": {"_add": [(["ADJ", "FEM", "SG"], "nouvelle", "nuvɛl"), (["ADJ", "FEM", "PL"], "nouvelles", "nuvɛl")],
                "_add_why": "Lexique asigna «nouvelle» a un lema propio; se añaden las formas femeninas (cotejadas con UniMorph)."},
    "hier": {"_ipa": "/jɛʁ/ ~ /ijɛʁ/", "_ipa_why": "Ambas pronunciaciones son correctas (sinéresis/diéresis); Lexique /jɛʁ/, ipa-dict /ijɛʁ/."},
    "aller": {"Verbiste «allions»": "Subjuntivo correcto: que nous allions / que vous alliez (raíz all-). UniMorph «aillions» es un error.",
              "Verbiste «alliez»": "Ídem: que vous alliez."},
    "vouloir": {"Verbiste «veuille»": "Imperativo de cortesía normativo: veuille, veuillons, veuillez (veuillez patienter). Veux/voulez existen pero son raros.",
                "Verbiste «veuillons»": "Ídem.", "Verbiste «veuillez»": "Ídem."},
}
