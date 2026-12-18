# -*- coding: utf-8 -*-
"""Chamado s2: treinamos igual e deu diferente (reprodutibilidade / semente nao fixa)"""
import csv
import os
import random

ARQUIVOS = ["s2_execucoes.csv"]

MODELO = ("# Chamado s2 - Treinamos igual e deu diferente\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "causa", "rotulo": "a causa de duas execucoes darem resultados diferentes", "kind": "escolha",
     "opcoes": ["semente_nao_fixa", "dados_mudaram", "hardware_diferente"], "correta": "semente_nao_fixa",
     "porque": "sem semente fixa, a divisao treino/teste e o sorteio mudam a cada execucao; os dados "
               "e o codigo sao os mesmos."},
    {"chave": "previsoes_diferentes", "rotulo": "em quantos pedidos as duas execucoes discordam",
     "kind": "numero", "ref": "previsoes_diferentes", "tol": 0,
     "porque": "e so contar as linhas em que a previsao da execucao 1 difere da execucao 2."},
    {"chave": "fixar_semente_resolve", "rotulo": "fixar a semente faz as duas execucoes baterem?",
     "kind": "escolha", "opcoes": ["sim", "nao"], "correta": "sim",
     "porque": "com a mesma semente e a mesma divisao, duas execucoes dao exatamente o mesmo resultado."},
]


def criar_dados(trab):
    rng = random.Random(505)
    linhas = [("id_pedido", "previsao_execucao1", "previsao_execucao2")]
    for i in range(1, 201):
        p1 = 1 if rng.random() < 0.3 else 0
        p2 = (1 - p1) if rng.random() < 0.15 else p1
        linhas.append((i, p1, p2))
    with open(os.path.join(trab, "s2_execucoes.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "s2_execucoes.csv"), encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    dif = sum(1 for x in r if x["previsao_execucao1"] != x["previsao_execucao2"])
    return {"previsoes_diferentes": dif}
