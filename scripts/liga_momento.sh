#!/usr/bin/env bash
# Momento da Liga para esta disciplina (curso baseado em arquivos, sem banco).
#
# Os dados (dados/*.csv) sao gerados do MOMENTO canonico (universo v1) pela
# extensao do curso. Este script cuida da versao instalada (.liga.lock), de
# restaurar o momento e de conferir que os dados batem com o momento declarado.
# So LE e (re)gera arquivos: nao cria, para nem apaga container de ninguem.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
. ./liga.versao            # define FAMILIA e MOMENTO

LOCK=.liga.lock
# md5 do gerador canonico de cada momento conhecido (vem do MOMENTO.json)
MD5_v1_padrao_2026_09=c3dfeabc068088781c6dcab709f8831b

ler_lock() { L_FAMILIA=; L_MOMENTO=; [ -f "$LOCK" ] && . "$LOCK" 2>/dev/null || true; }

case "${1:-}" in
  lock)
    [ -f "$LOCK" ] || printf 'FAMILIA=%s\nMOMENTO=%s\n' "$FAMILIA" "$MOMENTO" > "$LOCK"
    ;;

  aviso)
    ler_lock
    if [ -n "${L_MOMENTO:-}" ] && { [ "$L_FAMILIA" != "$FAMILIA" ] || [ "$L_MOMENTO" != "$MOMENTO" ]; }; then
      echo -e "  ${A}!${F}  ha versao nova (familia $FAMILIA, momento $MOMENTO); voce esta na familia ${L_FAMILIA:-?}, momento ${L_MOMENTO:-?}."
      echo -e "     ${N}make atualizar${F} troca (so com os chamados fechados)."
    fi
    ;;

  instalado)
    ler_lock
    echo "${L_MOMENTO:-$MOMENTO}"
    ;;

  restaurar)
    if [ "${SIM:-}" != 1 ]; then
      read -r -p "Isto apaga dados/*.csv e gera o momento $MOMENTO de novo. Confirma? [s/N] " r
      case "$r" in s|S) ;; *) echo "  cancelado."; exit 0;; esac
    fi
    rm -f dados/*.csv
    bash scripts/esperar.sh || exit 1
    no_jupyter python -m gerador.gerar_dados
    ;;

  conferir)
    bash scripts/esperar.sh || exit 1
    ler_lock
    inst="${L_MOMENTO:-$MOMENTO}"
    if [ "$inst" != "$MOMENTO" ]; then
      echo -e "  ${A}!${F}  os seus dados sao do momento $inst, e o curso agora esta no $MOMENTO."
      echo -e "     Rode ${N}make atualizar${F} (ou ${N}make restaurar-momento${F}) para trocar. Nada foi reprovado."
      exit 0
    fi
    esperado_md5_var="MD5_$(echo "$MOMENTO" | tr '.-' '__')"
    esperado="${!esperado_md5_var:-}"
    no_jupyter env MOMENTO="$MOMENTO" ESPERADO_MD5="$esperado" python scripts/conferir_momento.py
    ;;

  atualizar)
    abertos=$(python3 - <<'PY'
import json
try:
    e = json.load(open(".cenarios.json", encoding="utf-8"))
    print(len(e.get("abertos", {})))
except Exception:
    print(0)
PY
)
    if [ "${abertos:-0}" != 0 ]; then
      echo -e "  ${R}X${F} Feche ou desfaca os chamados abertos antes de atualizar."
      exit 1
    fi
    printf 'FAMILIA=%s\nMOMENTO=%s\n' "$FAMILIA" "$MOMENTO" > "$LOCK"
    SIM=1 bash scripts/liga_momento.sh restaurar
    echo -e "  ${V}OK${F} atualizado para a familia $FAMILIA, momento $MOMENTO."
    ;;

  *)
    echo "uso: liga_momento.sh {lock|aviso|instalado|restaurar|conferir|atualizar}"; exit 2;;
esac
