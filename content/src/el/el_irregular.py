"""Formas irregulares del griego moderno introducidas a mano.
Se validan igual que las generadas (Hunspell el_GR + UniMorph-ell)."""

P = ["1;SG", "2;SG", "3;SG", "1;PL", "2;PL", "3;PL"]


def six(prefix, forms):
    return {prefix + p: f for p, f in zip(P, forms.split())}


def merge(*ds):
    out = {}
    for d in ds:
        out.update(d)
    return out


PRS, IMPF, AOR, DEP = "V;IND;PRS;IPFV;ACT;", "V;IND;PST;IPFV;ACT;", "V;IND;PST;PFV;ACT;", "V;SBJV;NPST;PFV;ACT;"
PPRS, PIMPF = "V;IND;PRS;IPFV;PASS;", "V;IND;PST;IPFV;PASS;"

NOUNS = {
    # NOM GEN ACC VOC (SG) | NOM GEN ACC VOC (PL)
    "γιος": ("m", "γιος γιου γιο γιε", "γιοι γιων γιους γιοι"),
    "κρέας": ("n", "κρέας κρέατος κρέας κρέας", "κρέατα κρεάτων κρέατα κρέατα"),
    "γάλα": ("n", "γάλα γάλακτος γάλα γάλα", "γάλατα γαλάτων γάλατα γάλατα"),
    "φως": ("n", "φως φωτός φως φως", "φώτα φώτων φώτα φώτα"),
}

ADJ = {
    "πολύς": {
        "MASC": ("πολύς πολλού πολύ πολύ", "πολλοί πολλών πολλούς πολλοί"),
        "FEM": ("πολλή πολλής πολλή πολλή", "πολλές πολλών πολλές πολλές"),
        "NEUT": ("πολύ πολλού πολύ πολύ", "πολλά πολλών πολλά πολλά"),
    }
}

VERBS = {
    "είμαι": merge(six(PRS, "είμαι είσαι είναι είμαστε είστε είναι"),
                   six(IMPF, "ήμουν ήσουν ήταν ήμαστε ήσαστε ήταν"),
                   {"V.CVB;PRS;ACT": "όντας"}),
    "έχω": merge(six(IMPF, "είχα είχες είχε είχαμε είχατε είχαν"),
                 {"V;IMP;IPFV;ACT;2;SG": "έχε", "V;IMP;IPFV;ACT;2;PL": "έχετε"}),
    "κάνω": {"V;IMP;PFV;ACT;2;PL": "κάντε"},
    "λέω": merge(six(PRS, "λέω λες λέει λέμε λέτε λένε"),
                 six(IMPF, "έλεγα έλεγες έλεγε λέγαμε λέγατε έλεγαν"),
                 six(AOR, "είπα είπες είπε είπαμε είπατε είπαν"),
                 six(DEP, "πω πεις πει πούμε πείτε πουν"),
                 six(PPRS, "λέγομαι λέγεσαι λέγεται λεγόμαστε λέγεστε λέγονται"),
                 {"V.INF;PFV;ACT": "πει", "V;IMP;IPFV;ACT;2;SG": "λέγε", "V;IMP;IPFV;ACT;2;PL": "λέτε",
                  "V;IMP;PFV;ACT;2;SG": "πες", "V;IMP;PFV;ACT;2;PL": "πείτε", "V.CVB;PRS;ACT": "λέγοντας"}),
    "θέλω": six(IMPF, "ήθελα ήθελες ήθελε θέλαμε θέλατε ήθελαν"),
    "ξέρω": merge(six(IMPF, "ήξερα ήξερες ήξερε ξέραμε ξέρατε ήξεραν"),
                  {"V;IMP;IPFV;ACT;2;SG": "ξέρε"}),
    "πηγαίνω": merge(six(AOR, "πήγα πήγες πήγε πήγαμε πήγατε πήγαν"),
                     six(DEP, "πάω πας πάει πάμε πάτε πάνε"),
                     {"V.INF;PFV;ACT": "πάει", "V;IMP;PFV;ACT;2;SG": "πήγαινε", "V;IMP;PFV;ACT;2;PL": "πηγαίνετε"}),
    "έρχομαι": merge(six(AOR, "ήρθα ήρθες ήρθε ήρθαμε ήρθατε ήρθαν"),
                     {"V;IMP;PFV;ACT;2;SG": "έλα", "V;IMP;PFV;ACT;2;PL": "ελάτε"}),
    "βλέπω": merge(six(AOR, "είδα είδες είδε είδαμε είδατε είδαν"),
                   six(DEP, "δω δεις δει δούμε δείτε δουν"),
                   {"V.INF;PFV;ACT": "δει", "V;IMP;PFV;ACT;2;SG": "δες", "V;IMP;PFV;ACT;2;PL": "δείτε"}),
    "τρώω": merge(six(PRS, "τρώω τρως τρώει τρώμε τρώτε τρώνε"),
                  six(IMPF, "έτρωγα έτρωγες έτρωγε τρώγαμε τρώγατε έτρωγαν"),
                  six(AOR, "έφαγα έφαγες έφαγε φάγαμε φάγατε έφαγαν"),
                  six(DEP, "φάω φας φάει φάμε φάτε φάνε"),
                  {"V.INF;PFV;ACT": "φάει", "V;IMP;IPFV;ACT;2;SG": "τρώγε", "V;IMP;IPFV;ACT;2;PL": "τρώτε",
                   "V;IMP;PFV;ACT;2;SG": "φάε", "V;IMP;PFV;ACT;2;PL": "φάτε", "V.CVB;PRS;ACT": "τρώγοντας",
                   "V.PTCP;PASS;PRF": "φαγωμένος"}),
    "πίνω": merge(six(AOR, "ήπια ήπιες ήπιε ήπιαμε ήπιατε ήπιαν"),
                  six(DEP, "πιω πιεις πιει πιούμε πιείτε πιουν"),
                  {"V.INF;PFV;ACT": "πιει", "V;IMP;PFV;ACT;2;SG": "πιες", "V;IMP;PFV;ACT;2;PL": "πιείτε",
                   "V.PTCP;PASS;PRF": "πιωμένος"}),
    "παίρνω": {"V;IMP;PFV;ACT;2;PL": "πάρτε"},
    "βάζω": {"V;IMP;PFV;ACT;2;PL": "βάλτε"},
    "βρίσκω": merge(six(DEP, "βρω βρεις βρει βρούμε βρείτε βρουν"),
                    {"V.INF;PFV;ACT": "βρει", "V;IMP;PFV;ACT;2;SG": "βρες", "V;IMP;PFV;ACT;2;PL": "βρείτε"}),
    "ακούω": merge(six(PRS, "ακούω ακούς ακούει ακούμε ακούτε ακούν"),
                   six(IMPF, "άκουγα άκουγες άκουγε ακούγαμε ακούγατε άκουγαν"),
                   six(PPRS, "ακούγομαι ακούγεσαι ακούγεται ακουγόμαστε ακούγεστε ακούγονται"),
                   {"V;IMP;IPFV;ACT;2;SG": "άκου", "V;IMP;IPFV;ACT;2;PL": "ακούτε", "V.CVB;PRS;ACT": "ακούγοντας"}),
    "ζω": merge(six(PRS, "ζω ζεις ζει ζούμε ζείτε ζουν"),
                six(IMPF, "ζούσα ζούσες ζούσε ζούσαμε ζούσατε ζούσαν"),
                {"V.CVB;PRS;ACT": "ζώντας"}),
    "κάθομαι": merge(six(AOR, "κάθισα κάθισες κάθισε καθίσαμε καθίσατε κάθισαν"),
                     six(DEP, "καθίσω καθίσεις καθίσει καθίσουμε καθίσετε καθίσουν"),
                     {"V.INF;PFV;ACT": "καθίσει", "V;IMP;PFV;ACT;2;SG": "κάθισε, κάτσε", "V;IMP;PFV;ACT;2;PL": "καθίστε, κάτσετε"}),
}

VERBS["κοιτάζω"] = {"V;IMP;IPFV;ACT;2;SG": "κοίταζε, κοίτα"}

# Rasgos que marcan irregularidad pedagógica (se muestran en la ficha)
IRREGULAR = set(VERBS) | set(NOUNS) | set(ADJ)
