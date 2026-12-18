# -*- coding: utf-8 -*-
"""
Escreve, numa folha de resposta, uma resposta que passa:  make gabarito e=N

É a saída de quem travou. Escreve respostas/etapaN.txt com os valores certos
(as escolhas certas, os números calculados dos dados e um texto de exemplo nos
campos de decisão) e confere.
"""
import sys

from liga import contrato
from liga.dados import C, F, R, V
from liga.conferir import conferir
from liga import worksheet


def aplicar(etapa):
    if etapa not in contrato.POR_NUM:
        print("%s❌ Não conheço a etapa %s.%s As da trilha vão de 1 a %d."
              % (R, etapa, F, contrato.ULTIMA))
        return False
    e = contrato.POR_NUM[etapa]
    valores = [(c["chave"], contrato.gabarito_valor(c)) for c in e["campos"]]
    cabecalho = ("# Etapa %d - %s  (resposta do make gabarito)\n"
                 "# Esta folha foi preenchida pelo gabarito." % (e["num"], e["nome"]))
    worksheet.escrever(etapa, valores, cabecalho)
    print("%s✅ respostas/etapa%d.txt preenchida pelo gabarito.%s" % (V, etapa, F))
    return conferir(etapa, silencioso=True)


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
    if args[:1] == ["--refazer"] and len(args) > 1 and args[1].isdigit():
        return 0 if restaurar(int(args[1])) else 1
    if len(args) >= 1 and args[0].isdigit():
        return 0 if aplicar(int(args[0])) else 1
    print("uso: python -m liga.gabarito N   (N de 1 a %d)" % contrato.ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
