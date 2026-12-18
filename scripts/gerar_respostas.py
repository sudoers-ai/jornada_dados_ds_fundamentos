# -*- coding: utf-8 -*-
"""
Gera as folhas de resposta em branco (respostas/etapaN.txt) a partir do
contrato (liga/contrato.py). So para quem MANTEM o repositorio.

    python3 scripts/gerar_respostas.py
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import contrato

PASTA = os.path.join(RAIZ, "respostas")


def main():
    os.makedirs(PASTA, exist_ok=True)
    for e in contrato.ETAPAS:
        caminho = os.path.join(PASTA, "etapa%d.txt" % e["num"])
        with open(caminho, "w", encoding="utf-8") as fh:
            fh.write(contrato.modelo_texto(e["num"]))
        print("  escrito:", os.path.relpath(caminho, RAIZ))


if __name__ == "__main__":
    main()
