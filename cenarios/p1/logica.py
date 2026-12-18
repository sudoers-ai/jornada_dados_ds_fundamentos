# -*- coding: utf-8 -*-
"""Chamado p1: o modelo acerta 99%, podemos lancar? (acuracia engana em evento raro)"""
import csv
import os
import random

ARQUIVOS = ["p1_resultado.csv"]

MODELO = ("# Chamado p1 - O modelo acerta 99%, podemos lancar?\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "pode_lancar", "rotulo": "da para lancar so com a acuracia de 99%?", "kind": "escolha",
     "opcoes": ["sim", "nao"], "correta": "nao",
     "porque": "99% de acerto e a mesma coisa que chutar sempre 'nao e fraude'; o modelo quase "
               "nao pega fraude, entao a acuracia nao prova que ele e bom."},
    {"chave": "acuracia_chute_pct", "rotulo": "a acuracia de quem chuta sempre a classe mais comum (%)",
     "kind": "numero", "ref": "acuracia_chute_pct", "tol": 0.5,
     "porque": "a fraude e rara: chutar sempre 'nao e fraude' ja acerta quase tudo. E essa a regua, "
               "e o modelo tem que bater isso para valer a pena."},
    {"chave": "fraudes_pegas", "rotulo": "quantas fraudes de verdade o modelo marcou", "kind": "numero",
     "ref": "fraudes_pegas", "tol": 0,
     "porque": "das fraudes reais, o modelo marcou pouquissimas: a acuracia alta vem de acertar os "
               "'nao fraude', nao as fraudes."},
]


def criar_dados(trab):
    rng = random.Random(202)
    linhas = [("id_pedido", "verdade", "previsao_modelo")]
    for i in range(1, 1001):
        fraude = 1 if rng.random() < 0.01 else 0
        if fraude:
            prev = 1 if rng.random() < 0.2 else 0
        else:
            prev = 1 if rng.random() < 0.005 else 0
        linhas.append((i, fraude, prev))
    with open(os.path.join(trab, "p1_resultado.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "p1_resultado.csv"), encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    n = len(r)
    pos = sum(int(x["verdade"]) for x in r)
    p = pos / n
    pegas = sum(1 for x in r if x["verdade"] == "1" and x["previsao_modelo"] == "1")
    return {"acuracia_chute_pct": round(100 * max(p, 1 - p), 1), "fraudes_pegas": pegas}
