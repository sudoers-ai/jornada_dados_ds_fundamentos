#!/usr/bin/env bash
# make status - "onde eu parei?". So LE o ambiente.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo; exit 1
fi
case "$(saude jupyter)" in
  healthy) ;;
  ausente) echo; echo -e "  ${N}serviços${F}  ${C}nenhum no ar${F}"; echo;
           echo -e "  Suba o ambiente com ${N}make subir${F}."; echo; exit 0 ;;
  *) echo; echo -e "  ${N}serviços${F}  0 de 1 pronto   ${A}● jupyter (iniciando/parado)${F}"; echo;
     echo -e "  ${A}Espere alguns segundos e rode de novo, ou make subir.${F}"; echo; exit 0 ;;
esac
bash scripts/esperar.sh || exit 1
no_jupyter python -m liga.trilha status
