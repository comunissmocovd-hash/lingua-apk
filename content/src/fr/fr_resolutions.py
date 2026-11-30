"""Discrepancias revisadas (francés)."""
RESOLUTIONS = {
    "pomme de terre": {"_accept": "Locución; Lexique la registra como formas separadas."},
    "toilettes": {"_accept": "Plural de uso (les toilettes); Lexique lo lematiza en singular."},
    "lunettes": {"_accept": "Plural de uso (les lunettes); Lexique lo lematiza en singular."},
    "portable": {"_accept": "Sustantivo de uso reciente (teléfono móvil); Lexique lo etiqueta como adjetivo."},
    "internet": {"_accept": "Préstamo reciente; solo Lexique da la pronunciación."},
    "nouvelle": {"_accept": "Lexique la agrupa bajo el lema nouveau."},
    "carte postale": {"_accept": "Locución."},
    "Espagne": {"_accept": "Nombre propio (fuera de Lexique)."},
    "France": {"_accept": "Nombre propio (fuera de Lexique)."},
    "Paris": {"_accept": "Nombre propio (fuera de Lexique)."},
    "battre": {"_add": [(["V", "IND", "PRS", "3", "SG"], "bat", "ba")],
               "_add_why": "Verbiste omite la 3.ª persona del presente (il bat); añadida y cotejada con Lexique."},
    "après-midi": {"_accept": "Compuesto invariable; Lexique no lo etiqueta como NOM. IPA /apʁɛmidi/ de ipa-dict."},
    "au revoir": {"_accept": "Locución; ninguna de las dos fuentes la lista como unidad."},
    "vacances": {"_accept": "Lexique registra el lema en singular (vacance); el uso es siempre plural. IPA /vakɑ̃s/."},
    "leur": {"_accept": "Determinante posesivo (leur/leurs); Lexique lo registra solo con otra etiqueta. IPA /lœʁ/ de ipa-dict."},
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
RESOLUTIONS.update({
    "fier": {"_ipa": "/fjɛʁ/", "_ipa_why": "Adjetivo fier /fjɛʁ/ (Lexique); la entrada /fje/ de ipa-dict corresponde al verbo se fier."},
    "mou": {"_add": [(["ADJ", "FEM", "SG"], "molle", "mɔl"), (["ADJ", "FEM", "PL"], "molles", "mɔl")],
            "_add_why": "Lexique asigna «molle» a un lema propio; femenino de mou (forma mol ante vocal)."},
    "beige": {"_accept": "Adjetivo de color con una sola forma para ambos géneros (beige/beiges)."},
    "enceinte": {"_accept": "Adjetivo que solo se usa en femenino."},
    "celui-là": {"_accept": "Pronombre compuesto; solo Lexique da la pronunciación /səlɥila/."},
    "ouais": {"_accept": "Interjección coloquial; IPA /wɛ/ de ipa-dict."},
    "sandale": {"_accept": "IPA /sɑ̃dal/ de ipa-dict; Lexique sin entrada fonética para el lema."},
    "mathématiques": {"_accept": "Plural de uso (les mathématiques); Lexique lo lematiza en singular."},
    "fiancé": {"_ipa": "/fjɑ̃se/ ~ /fijɑ̃se/", "_ipa_why": "Ambas pronunciaciones son correctas (sinéresis/diéresis)."},
    "belle-mère": {"_accept": "Compuesto; Lexique no lo etiqueta como unidad. IPA de ipa-dict."},
    "veuve": {"_accept": "Lexique lo agrupa bajo el lema veuf."},
    "échecs": {"_accept": "Plural de uso (les échecs = el ajedrez)."},
    "félicitations": {"_accept": "Plural de uso; Lexique lo lematiza en singular."},
})
RESOLUTIONS.update({
    "mademoiselle": {"_accept": "Solo Lexique da la pronunciación /madəmwazɛl/."},
    "ciseaux": {"_accept": "Plural de uso (les ciseaux); Lexique lo lematiza en singular."},
    "Noël": {"_accept": "Nombre propio de fiesta; IPA /nɔɛl/ de ipa-dict."},
    "Pâques": {"_accept": "Nombre propio de fiesta; IPA /pɑk/ de ipa-dict."},
    **{k: {"_accept": "Locución adverbial; ninguna fuente la registra como unidad."} for k in
       ("quand même", "tout à fait", "tout de suite", "plus tard", "au moins", "nulle part", "quelque part")},
})
RESOLUTIONS.update({
    "égoïsme": {"_ipa": "/egɔism/ ~ /egoizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]; ambas fuentes recogen una variante."},
    "optimisme": {"_ipa": "/ɔptimism/ ~ /ɔptimizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]."},
    "pessimisme": {"_ipa": "/pesimism/ ~ /pesimizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]."},
    "aller-retour": {"_accept": "Compuesto; solo Lexique da la pronunciación."},
    "augmentation": {"_accept": "Solo Lexique da la pronunciación /ogmɑ̃tasjɔ̃/."},
    "master": {"_accept": "Préstamo; Lexique da /mastœʁ/ (también se oye /mastɛʁ/)."},
    **{k: {"_accept": "Plural de uso; Lexique lo lematiza en singular."} for k in ("écouteurs", "données", "frites", "pâtes", "urgences")},
    "maternelle": {"_accept": "Sustantivo (école maternelle); Lexique lo registra como adjetivo."},
})
RESOLUTIONS.update({
    "racisme": {"_ipa": "/ʁasism/ ~ /ʁasizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]."},
    "terrorisme": {"_ipa": "/tɛʁɔʁism/ ~ /tɛʁoʁizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]."},
    "sans-abri": {"_accept": "Compuesto invariable; IPA /sɑ̃zabʁi/ de ipa-dict."},
})
RESOLUTIONS.update({"jumelles": {"_accept": "Plural de uso (prismáticos); Lexique lo lematiza en singular."}})
RESOLUTIONS.update({
    "prévisions": {"_accept": "Plural de uso (prévisions météo); Lexique lo lematiza en singular."},
    "noces": {"_accept": "Plural de uso; Lexique lo lematiza en singular."},
    "belle-sœur": {"_accept": "Compuesto; IPA de ipa-dict."},
})
RESOLUTIONS.update({
    **{k: {"_accept": "Solo Lexique da la pronunciación."} for k in ("autonomie", "doléance", "gouvernance", "mot-clé")},
    "nationalisme": {"_ipa": "/nasjɔnalism/ ~ /nasjonalizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]."},
    "protectionnisme": {"_ipa": "/pʁɔtɛksjɔnism/ ~ /pʁotɛksjonizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]."},
    "référendum": {"_ipa": "/ʁefeʁɛ̃dɔm/", "_ipa_why": "Pronunciación de Lexique; la de ipa-dict omite la nasal."},
    "effrayer": {"Verbiste «effrayassent»": "Forma correcta del imperfecto de subjuntivo; la de UniMorph («effrayassen») es una errata."},
    "balayer": {"Verbiste «balayassent»": "Forma correcta del imperfecto de subjuntivo; la de UniMorph («balayassen») es una errata."},
    "distraire": {"Verbiste «distrais»": "Imperativo normativo: distrais; la forma de UniMorph («distraie») es errónea."},
    "marin": {"_ipa": "/maʁɛ̃/", "_ipa_why": "Lexique trae un dato corrupto; pronunciación de ipa-dict."},
    "évanouir": {"_ipa": "/evanwiʁ/", "_ipa_why": "Pronunciación habitual con semivocal [w]; Lexique da la variante con hiato."},
    "villa": {"_ipa": "/vila/ ~ /villa/", "_ipa_why": "Ambas pronunciaciones están documentadas."},
    "demi-heure": {"_ipa": "/dəmijœʁ/ ~ /dəmiœʁ/", "_ipa_why": "Con o sin yod de transición; ambas fuentes recogen una variante."},
})
RESOLUTIONS.update({k: {"_accept": "Solo Lexique da la pronunciación."} for k in ("ardent", "bienvenue")})
RESOLUTIONS.update({"urbanisme": {"_ipa": "/yʁbanism/ ~ /yʁbanizm/", "_ipa_why": "El sufijo -isme admite [ism] y [izm]."}})
RESOLUTIONS.update({
    **{k: {"_ipa": v, "_ipa_why": "El sufijo -isme admite [ism] y [izm]."} for k, v in (
        ("antagonisme", "/ɑ̃tagɔnism/ ~ /ɑ̃tagonizm/"), ("cynisme", "/sinism/ ~ /sinizm/"),
        ("laxisme", "/laksism/ ~ /laksizm/"), ("mutisme", "/mytism/ ~ /mytizm/"))},
    "étayer": {"Verbiste «étayassent»": "Forma correcta del imperfecto de subjuntivo; la de UniMorph («étayassen») es una errata."},
    "consterner": {"_accept": "Solo ipa-dict da la pronunciación del infinitivo; las formas conjugadas proceden de Lexique."},
})
