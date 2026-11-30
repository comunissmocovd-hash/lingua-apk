"""Elimina de los ficheros del bloque indicado los lemas ya presentes en bloques anteriores (o repetidos)."""
import glob, sys
lang, blk = sys.argv[1], sys.argv[2]
have = set()
files = sorted(glob.glob(f"content/src/{lang}/lexicon_*.txt"))
for f in files:
    if blk in f: continue
    for line in open(f):
        if line.strip() and not line.startswith("#"): have.add(line.split("|")[0].replace("'", "").lower())
tot = 0
for f in files:
    if blk not in f: continue
    out = []
    for line in open(f):
        if line.strip() and not line.startswith("#"):
            k = line.split("|")[0].replace("'", "").lower()
            if k in have: print("  -", k); continue
            have.add(k); tot += 1
        out.append(line)
    open(f, "w").write("".join(out))
print(lang, blk, "nuevos:", tot)
