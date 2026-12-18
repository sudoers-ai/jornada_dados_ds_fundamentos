#!/usr/bin/env bash
# Gera os dados da Liga (dados/*.csv) se ainda nao existirem. Roda dentro do
# container, no make subir. args=--limpar refaz do zero.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
if [ "${1:-}" = "--limpar" ]; then
  rm -f dados/*.csv
fi
if no_jupyter python -c "from liga import dados; import sys; sys.exit(0 if dados.existe() else 1)" 2>/dev/null; then
  echo -e "  ${V}✅${F} dados da Liga já gerados (make carregar args=--limpar refaz do zero)"
else
  no_jupyter python -m gerador.gerar_dados
fi
