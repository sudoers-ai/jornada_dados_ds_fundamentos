# -*- coding: utf-8 -*-
"""Chamado s3: a retencao esta otima! (vies de sobrevivencia)"""
import csv
import os
import random

ARQUIVOS = ["s3_clientes.csv"]

MODELO = ("# Chamado s3 - A retencao esta em 95%, podemos comemorar?\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "quem_entra", "rotulo": "quem entra na conta da retencao", "kind": "escolha",
     "opcoes": ["so_os_ativos", "todos_os_clientes"], "correta": "todos_os_clientes",
     "porque": "a retencao honesta olha todos os clientes do periodo; contar so quem ficou (os ativos) "
               "esconde quem cancelou e infla o numero."},
    {"chave": "retencao_honesta_pct", "rotulo": "a retencao real, contando todos os clientes (%)",
     "kind": "numero", "ref": "retencao_honesta_pct", "tol": 0.5,
     "porque": "e a fracao de clientes ainda ativos sobre o total (ativos + cancelados), nao so sobre "
               "os que ficaram."},
    {"chave": "pode_comemorar", "rotulo": "da para comemorar a retencao de 95%?", "kind": "escolha",
     "opcoes": ["sim", "nao"], "correta": "nao",
     "porque": "o relatório deixou clientes de fora da conta; incluindo todos, também quem cancelou, "
               "a retenção é bem menor."},
]


def criar_dados(trab):
    rng = random.Random(606)
    linhas = [("id_cliente", "status")]
    for i in range(1, 801):
        linhas.append((i, "cancelado" if rng.random() < 0.35 else "ativo"))
    with open(os.path.join(trab, "s3_clientes.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "s3_clientes.csv"), encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    n = len(r)
    ativos = sum(1 for x in r if x["status"] == "ativo")
    return {"retencao_honesta_pct": round(100 * ativos / n, 1)}
