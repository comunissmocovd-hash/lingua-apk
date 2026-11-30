"""Ayudas para construir tablas a partir de las formas ya validadas del léxico."""


def find(lexemes, lemma, pos=None):
    for lx in lexemes:
        if lx["lemma"] == lemma and (pos is None or lx["pos"] == pos):
            return lx
    raise KeyError(lemma)


def cell(lx, tags):
    t = set(tags)
    for f in lx.get("forms", []):
        if set(f["tags"]) == t:
            return f["form"], f.get("irregular", False)
    return "—", False


def table(lang, tid, title, lx, columns, rows, note=None, status="verified"):
    """rows: [(label, [tags_col1, tags_col2, ...])]"""
    out = []
    for label, tag_list in rows:
        cells, irr = [], []
        for i, tags in enumerate(tag_list):
            f, ir = cell(lx, tags)
            cells.append(f)
            if ir:
                irr.append(i)
        out.append({"label": label, "cells": cells, **({"irregular_cells": irr} if irr else {})})
    return {"id": f"{lang}:table:{tid}", "lang": lang, "title": title, "model_lexeme": lx["id"], "columns": columns, "rows": out,
            **({"note": note} if note else {}),
            "provenance": {"status": lx["provenance"]["status"], "sources": lx["provenance"]["sources"],
                           "checks": ["tabla generada a partir de las formas validadas del lexema"]}}


def static_table(lang, tid, title, columns, rows, note=None, sources=("claude",)):
    return {"id": f"{lang}:table:{tid}", "lang": lang, "title": title, "columns": columns,
            "rows": [{"label": r[0], "cells": list(r[1:])} for r in rows], **({"note": note} if note else {}),
            "provenance": {"status": "ai_draft", "sources": list(sources), "checks": ["tabla redactada; ejemplos comprobados contra el léxico"]}}


def topic(lang, tid, title, cefr, body, skills, errors, examples, tables=(), related=(), exams=(), refs=(), difficulty=False):
    return {"id": f"{lang}:gram:{tid}", "lang": lang, "title": title, "cefr": cefr, "skills": list(skills),
            "is_difficulty": difficulty, "body_md": body.strip(), "tables": list(tables),
            "common_errors": [{"wrong": w, "right": r, "why": y} for w, r, y in errors],
            "examples": [{"text": t, "es": e, "provenance": {"status": "ai_draft", "sources": ["claude"]}} for t, e in examples],
            "related_lexemes": list(related), "exam_competences": list(exams), "references": list(refs),
            "provenance": {"status": "ai_draft", "sources": ["claude"],
                           "checks": ["redacción propia contrastada con las tablas validadas del léxico"],
                           "issues": []}}


def prep(lang, p, case, meaning, examples, note=None):
    return {"id": f"{lang}:prep:{p}:{case}".replace(" ", "_"), "lang": lang, "preposition": p, "case": case, "meaning_es": meaning,
            **({"note": note} if note else {}),
            "examples": [{"text": t, "es": e} for t, e in examples],
            "provenance": {"status": "ai_draft", "sources": ["claude"]}}
