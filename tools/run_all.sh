#!/usr/bin/env bash
# Reconstruye todo el contenido: etapa 1 por idioma, etapa 2 (validación + gramática) y base de datos.
set -euo pipefail
cd "$(dirname "$0")"
for l in el ru fr; do python3 build_$l.py; done
python3 finalize.py
python3 build_db.py
