# -*- coding: utf-8 -*-
"""Chamado s1: ele funciona para todos os clientes? (vies de selecao)"""
import csv
import os
import random

ARQUIVOS = ["s1_clientes.csv"]
UFS = ["SP", "MG", "RJ"]

MODELO = ("# Chamado s1 - Ele funciona para todos os clientes?\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "vale_para_todos", "rotulo": "da para afirmar que vale para todos os clientes do Brasil?",
     "kind": "escolha", "opcoes": ["sim", "nao"], "correta": "nao",
     "porque": "a base so tem clientes de alguns estados; sobre quem nao esta nos dados nao da para "
               "concluir nada."},
    {"chave": "ufs_na_base", "rotulo": "quantos estados (UF) diferentes aparecem na base", "kind": "numero",
     "ref": "ufs_na_base", "tol": 0,
     "porque": "o Brasil tem 27 UFs; a base cobre so as que aparecem aqui."},
    {"chave": "vies", "rotulo": "o vies que isso cria", "kind": "escolha",
     "opcoes": ["selecao", "sobrevivencia", "medicao"], "correta": "selecao",
     "porque": "faltam estados inteiros na amostra: e vies de selecao, porque parte do publico nunca "
               "entra nos dados."},
]


def criar_dados(trab):
    rng = random.Random(404)
    linhas = [("id_cliente", "uf", "comprou_de_novo_30d")]
    for i in range(1, 501):
        linhas.append((i, rng.choice(UFS), 1 if rng.random() < 0.3 else 0))
    with open(os.path.join(trab, "s1_clientes.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "s1_clientes.csv"), encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    return {"ufs_na_base": len({x["uf"] for x in r})}
