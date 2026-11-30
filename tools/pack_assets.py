"""Copia build/content.db a los assets de la app, comprimida con gzip (≈11 MB en vez de ≈50 MB).
Se llama content.pack y no .gz porque las herramientas de Android tratan aparte los assets *.gz."""
import gzip, os, shutil, sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "build", "content.db")
ASSETS = os.path.join(ROOT, "android", "app", "src", "main", "assets")

with open(SRC, "rb") as f, gzip.GzipFile(os.path.join(ASSETS, "content.pack"), "wb", compresslevel=9, mtime=0) as g:
    shutil.copyfileobj(f, g)
ver = sqlite3.connect(SRC).execute("SELECT value FROM meta WHERE key='content_version'").fetchone()[0]
with open(os.path.join(ASSETS, "content.version"), "w") as f:
    f.write(ver + "\n")
old = os.path.join(ASSETS, "content.db")
if os.path.exists(old):
    os.remove(old)
print(f"assets: content.pack {os.path.getsize(os.path.join(ASSETS, 'content.pack')) // 1024} KB · versión {ver}")
