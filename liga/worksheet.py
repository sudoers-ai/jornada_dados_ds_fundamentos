# -*- coding: utf-8 -*-
"""
As folhas de resposta da trilha: respostas/etapaN.txt.

O aluno NAO programa aqui: abre o arquivo no JupyterLab (ou em qualquer editor)
e troca "Sua vez" pela sua resposta, depois dos dois-pontos. As linhas que
comecam com # sao comentario.

Formato:

    # etapa 1 - do pedido a pergunta
    pergunta: Sua vez
    prazo_dias: Sua vez

Este modulo le e escreve essas folhas. "Sua vez" (em qualquer caixa) ou vazio
quer dizer "ainda nao respondido".
"""
import os

from liga.dados import RAIZ

PASTA = os.path.join(RAIZ, "respostas")
SENTINELA = "sua vez"


def caminho(etapa):
    return os.path.join(PASTA, "etapa%d.txt" % etapa)


def ler(etapa):
    """Devolve {chave: valor_em_texto} do que o aluno escreveu (so as chaves
    preenchidas, ou seja, diferentes de 'Sua vez' e nao vazias)."""
    arq = caminho(etapa)
    if not os.path.isfile(arq):
        return None
    preenchidas = {}
    with open(arq, encoding="utf-8") as fh:
        for linha in fh:
            linha = linha.rstrip("\n")
            if not linha.strip() or linha.lstrip().startswith("#"):
                continue
            if ":" not in linha:
                continue
            chave, valor = linha.split(":", 1)
            chave, valor = chave.strip(), valor.strip()
            if not chave:
                continue
            if valor.lower() == SENTINELA or valor == "":
                continue
            preenchidas[chave] = valor
    return preenchidas


def escrever(etapa, valores, cabecalho):
    """Reescreve a folha com os valores dados (usado pelo make gabarito)."""
    os.makedirs(PASTA, exist_ok=True)
    linhas = [cabecalho.rstrip("\n"), ""]
    for chave, valor in valores:
        linhas.append("%s: %s" % (chave, valor))
    with open(caminho(etapa), "w", encoding="utf-8") as fh:
        fh.write("\n".join(linhas) + "\n")
