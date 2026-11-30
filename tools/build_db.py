"""Empaqueta build/{el,ru,fr}.json en build/content.db (SQLite, solo lectura en la app).
El esquema está pensado para Room (FTS4, tipos simples, JSON en columnas TEXT)."""
import sqlite3, json, os, sys, datetime, hashlib, unicodedata as ud
sys.path.insert(0, os.path.dirname(__file__))
from common import BUILD
from lib import ACUTE
import exams as EX

DDL = """
PRAGMA user_version = 1;
CREATE TABLE meta (key TEXT NOT NULL PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE source (id TEXT NOT NULL PRIMARY KEY, name TEXT NOT NULL, url TEXT, license TEXT NOT NULL, note TEXT);
CREATE TABLE lexeme (
  id TEXT NOT NULL PRIMARY KEY, lang TEXT NOT NULL, lemma TEXT NOT NULL, lemma_accented TEXT, translit TEXT, ipa TEXT,
  pos TEXT NOT NULL, gender TEXT, animate INTEGER, aspect TEXT, aspect_partner TEXT, inflection_class TEXT,
  irregular INTEGER NOT NULL, irregularity_note TEXT, glosses_es TEXT NOT NULL, categories TEXT NOT NULL,
  cefr TEXT, freq_rank INTEGER NOT NULL, zipf REAL, principal_parts TEXT, table_ref TEXT, governs TEXT,
  false_friend_es TEXT, usage_notes TEXT, status TEXT NOT NULL, provenance TEXT NOT NULL);
CREATE INDEX idx_lexeme_lang_rank ON lexeme(lang, freq_rank);
CREATE INDEX idx_lexeme_lang_pos ON lexeme(lang, pos);
CREATE TABLE lexeme_category (lexeme_id TEXT NOT NULL, category TEXT NOT NULL, PRIMARY KEY(lexeme_id, category));
CREATE INDEX idx_cat ON lexeme_category(category);
CREATE TABLE form (
  id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, lexeme_id TEXT NOT NULL, form TEXT NOT NULL, form_plain TEXT NOT NULL,
  tags TEXT NOT NULL, irregular INTEGER NOT NULL, translit TEXT, ipa TEXT, confirmed INTEGER NOT NULL);
CREATE INDEX idx_form_lexeme ON form(lexeme_id);
CREATE INDEX idx_form_plain ON form(form_plain);
CREATE TABLE example (
  id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT, owner_id TEXT NOT NULL, lang TEXT NOT NULL, text TEXT NOT NULL, es TEXT NOT NULL,
  translit TEXT, ipa TEXT, highlight TEXT, status TEXT NOT NULL, provenance TEXT);
CREATE INDEX idx_example_owner ON example(owner_id);
CREATE TABLE grammar_topic (
  id TEXT NOT NULL PRIMARY KEY, lang TEXT NOT NULL, title TEXT NOT NULL, cefr TEXT NOT NULL, ord INTEGER NOT NULL,
  skills TEXT NOT NULL, is_difficulty INTEGER NOT NULL, body_md TEXT NOT NULL, common_errors TEXT NOT NULL,
  related_lexemes TEXT NOT NULL, exam_competences TEXT NOT NULL, refs TEXT NOT NULL, status TEXT NOT NULL, provenance TEXT NOT NULL);
CREATE TABLE grammar_table (
  id TEXT NOT NULL PRIMARY KEY, lang TEXT NOT NULL, title TEXT NOT NULL, model_lexeme TEXT, columns TEXT NOT NULL,
  rows TEXT NOT NULL, note TEXT, status TEXT NOT NULL);
CREATE TABLE topic_table (topic_id TEXT NOT NULL, table_id TEXT NOT NULL, ord INTEGER NOT NULL, PRIMARY KEY(topic_id, table_id));
CREATE TABLE prep_gov (
  id TEXT NOT NULL PRIMARY KEY, lang TEXT NOT NULL, preposition TEXT NOT NULL, gov_case TEXT NOT NULL, meaning_es TEXT NOT NULL,
  note TEXT, examples TEXT NOT NULL, status TEXT NOT NULL);
CREATE TABLE expression (
  id TEXT NOT NULL PRIMARY KEY, lang TEXT NOT NULL, kind TEXT NOT NULL, text TEXT NOT NULL, translit TEXT, ipa TEXT,
  literal_es TEXT NOT NULL, meaning_es TEXT NOT NULL, register TEXT, cefr TEXT, status TEXT NOT NULL, provenance TEXT NOT NULL);
CREATE TABLE exam (id TEXT NOT NULL PRIMARY KEY, lang TEXT NOT NULL, cefr TEXT NOT NULL, ord INTEGER NOT NULL, data TEXT NOT NULL, status TEXT NOT NULL);
CREATE VIRTUAL TABLE search_fts USING fts4(lexeme_id, lang, terms, glosses, notindexed=lexeme_id, notindexed=lang, tokenize=simple);
"""


def plain(s):
    """Minúsculas y sin acentos de ningún tipo (para buscar sin teclear tildes)."""
    s = ud.normalize("NFD", s.lower())
    s = "".join(c for c in s if ud.category(c) != "Mn")
    return ud.normalize("NFC", s).replace("ё", "е").replace("ς", "σ")


def J(x):
    return json.dumps(x, ensure_ascii=False, separators=(",", ":"))


def main():
    path = os.path.join(BUILD, "content.db")
    if os.path.exists(path):
        os.remove(path)
    db = sqlite3.connect(path)
    db.executescript(DDL)
    digest = hashlib.sha256()
    counts = {}
    srcs = {}
    for lang in ("el", "ru", "fr"):
        pack = json.load(open(os.path.join(BUILD, f"{lang}.json"), encoding="utf-8"))
        digest.update(open(os.path.join(BUILD, f"{lang}.json"), "rb").read())
        for s in pack["sources"]:
            srcs[s["id"]] = s
        for lx in pack["lexemes"]:
            pv = lx["provenance"]
            db.execute("INSERT INTO lexeme VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                lx["id"], lang, lx["lemma"], lx.get("lemma_accented"), lx.get("translit"), lx.get("ipa"), lx["pos"], lx.get("gender"),
                None if lx.get("animate") is None else int(lx["animate"]), lx.get("aspect"), lx.get("aspect_partner"),
                lx.get("inflection_class"), int(bool(lx.get("irregular"))), lx.get("irregularity_note"), J(lx["glosses_es"]),
                J(lx["categories"]), lx.get("cefr"), lx["freq_rank"], lx.get("zipf"), J(lx["principal_parts"]) if lx.get("principal_parts") else None,
                lx.get("table_ref"), lx.get("governs"), lx.get("false_friend_es"), lx.get("usage_notes"), pv["status"], J(pv)))
            for c in lx["categories"]:
                db.execute("INSERT OR IGNORE INTO lexeme_category VALUES (?,?)", (lx["id"], c))
            terms = {plain(lx["lemma"])}
            for f in lx.get("forms", []):
                db.execute("INSERT INTO form (lexeme_id, form, form_plain, tags, irregular, translit, ipa, confirmed) VALUES (?,?,?,?,?,?,?,?)",
                           (lx["id"], f["form"], plain(f["form"]), ";".join(f["tags"]), int(bool(f.get("irregular"))), f.get("translit"), f.get("ipa"), int(bool(f.get("ok")))))
                for v in f["form"].split(","):
                    for w in v.split():
                        terms.add(plain(w))
            for ex in lx["examples"]:
                db.execute("INSERT INTO example (owner_id, lang, text, es, translit, ipa, highlight, status, provenance) VALUES (?,?,?,?,?,?,?,?,?)",
                           (lx["id"], lang, ex["text"], ex["es"], ex.get("translit"), ex.get("ipa"), ex.get("highlight"), ex["provenance"]["status"], J(ex["provenance"])))
            if lx.get("translit"):
                terms.add(plain(lx["translit"]))
            db.execute("INSERT INTO search_fts (lexeme_id, lang, terms, glosses) VALUES (?,?,?,?)",
                       (lx["id"], lang, " ".join(sorted(terms)), plain(" ; ".join(lx["glosses_es"]))))
        for i, g in enumerate(pack["grammar_topics"]):
            db.execute("INSERT INTO grammar_topic VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                g["id"], lang, g["title"], g["cefr"], i, J(g.get("skills", [])), int(bool(g.get("is_difficulty"))), g["body_md"],
                J(g.get("common_errors", [])), J(g.get("related_lexemes", [])), J(g.get("exam_competences", [])), J(g.get("references", [])),
                g["provenance"]["status"], J(g["provenance"])))
            for j, t in enumerate(g.get("tables", [])):
                db.execute("INSERT INTO topic_table VALUES (?,?,?)", (g["id"], t, j))
            for ex in g.get("examples", []):
                db.execute("INSERT INTO example (owner_id, lang, text, es, status, provenance) VALUES (?,?,?,?,?,?)",
                           (g["id"], lang, ex["text"], ex["es"], ex.get("provenance", {}).get("status", "ai_draft"), J(ex.get("provenance", {}))))
        for t in pack["tables"]:
            db.execute("INSERT INTO grammar_table VALUES (?,?,?,?,?,?,?,?)", (
                t["id"], lang, t["title"], t.get("model_lexeme"), J(t["columns"]), J(t["rows"]), t.get("note"), t["provenance"]["status"]))
        for p in pack["preposition_governance"]:
            db.execute("INSERT INTO prep_gov VALUES (?,?,?,?,?,?,?,?)", (
                p["id"], lang, p["preposition"], p["case"], p["meaning_es"], p.get("note"), J(p["examples"]), p["provenance"]["status"]))
        for e in pack.get("expressions", []):
            db.execute("INSERT INTO expression VALUES (?,?,?,?,?,?,?,?,?,?,?,?)", (
                e["id"], lang, e["kind"], e["text"], e.get("translit"), e.get("ipa"), e["literal_es"], e["meaning_es"],
                e.get("register"), e.get("cefr"), e["provenance"]["status"], J({**e["provenance"], "example": e.get("example")})))
        counts[lang] = len(pack["lexemes"])
    for i, e in enumerate(EX.EXAMS):
        db.execute("INSERT INTO exam VALUES (?,?,?,?,?,?)", (e["id"], e["lang"], e["cefr"], i, J({**e, "skill_help": EX.SKILL_HELP}), EX.status(e)))
    digest.update(open(EX.__file__, "rb").read())
    for s in srcs.values():
        db.execute("INSERT INTO source VALUES (?,?,?,?,?)", (s["id"], s["name"], s.get("url"), s["license"], s.get("note")))
    version = "1.0.0+" + digest.hexdigest()[:10]
    for k, v in (("schema_version", "1"), ("content_version", version), ("generated_at", datetime.datetime.now(datetime.timezone.utc).isoformat()),
                 ("counts", J(counts))):
        db.execute("INSERT INTO meta VALUES (?,?)", (k, v))
    db.commit()
    # comprobaciones de integridad
    assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
    orphan = db.execute("SELECT COUNT(*) FROM form WHERE lexeme_id NOT IN (SELECT id FROM lexeme)").fetchone()[0]
    missing_tables = db.execute("SELECT COUNT(*) FROM topic_table WHERE table_id NOT IN (SELECT id FROM grammar_table)").fetchone()[0]
    assert orphan == 0 and missing_tables == 0, (orphan, missing_tables)
    db.execute("VACUUM")
    db.close()
    print(f"content.db {os.path.getsize(path) // 1024} KB · versión {version} · {counts}")


if __name__ == "__main__":
    main()
