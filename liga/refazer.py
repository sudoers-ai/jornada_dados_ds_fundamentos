# -*- coding: utf-8 -*-
"""
make refazer e=N: devolve a folha de uma etapa em branco (com 'Sua vez').
"""
import sys

from liga import contrato
from liga.dados import C, F
from liga import worksheet


def restaurar(etapa):
    """make refazer e=N: devolve a folha em branco (com 'Sua vez')."""
    import os
    os.makedirs(worksheet.PASTA, exist_ok=True)
    with open(worksheet.caminho(etapa), "w", encoding="utf-8") as fh:
        fh.write(contrato.modelo_texto(etapa))
    print("%srespostas/etapa%d.txt voltou ao modelo em branco.%s" % (C, etapa, F))
    return True


def main():
    args = sys.argv[1:]
    if args and args[0].isdigit():
        return 0 if restaurar(int(args[0])) else 1
    print("uso: python -m liga.refazer N   (N de 1 a %d)" % contrato.ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
