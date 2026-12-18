# -*- coding: utf-8 -*-
"""Chamado j1: quanto acerta quem nao usa modelo nenhum? (baseline)"""
import csv
import os
import random

ARQUIVOS = ["j1_campanha.csv"]

MODELO = ("# Chamado j1 - Quanto acerta quem nao usa modelo nenhum?\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "classe_majoritaria", "rotulo": "a classe mais comum (o 'chute')", "kind": "escolha",
     "opcoes": ["respondeu", "nao_respondeu"], "correta": "nao_respondeu",
     "porque": "a maioria dos clientes NAO respondeu a campanha; chutar 'nao_respondeu' "
               "acerta a maioria."},
    {"chave": "acuracia_chute", "rotulo": "a acuracia de quem chuta sempre a classe mais comum (%)",
     "kind": "numero", "ref": "acuracia_chute", "tol": 0.5,
     "porque": "e a fracao da classe mais comum: acertos sem usar modelo nenhum."},
]


def criar_dados(trab):
    rng = random.Random(101)
    linhas = [("id_cliente", "respondeu")]
    for i in range(1, 501):
        linhas.append((i, 1 if rng.random() < 0.18 else 0))
    with open(os.path.join(trab, "j1_campanha.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "j1_campanha.csv"), encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    n = len(r)
    s = sum(int(x["respondeu"]) for x in r)
    p = s / n
    return {"acuracia_chute": round(100 * max(p, 1 - p), 1)}
