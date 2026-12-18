# -*- coding: utf-8 -*-
"""Chamado j3: posso usar estas colunas novas no modelo? (vazamento)"""
import csv
import os

ARQUIVOS = ["j3_base.csv"]

MODELO = ("# Chamado j3 - Posso usar estas colunas novas no modelo?\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "colunas_que_posso_usar", "rotulo": "as colunas novas que PODEM entrar no modelo",
     "kind": "lista", "ref": "ok",
     "porque": "so pode entrar o que ja se sabe na hora da compra: dias_desde_cadastro e passado. "
               "valor_vida_total e total_devolucoes usam o futuro (somam compras e devolucoes que "
               "ainda nem aconteceram)."},
    {"chave": "motivo", "rotulo": "por que as outras nao podem", "kind": "preenchido"},
]


def criar_dados(trab):
    linhas = [
        ("id_cliente", "dias_desde_cadastro", "valor_vida_total", "total_devolucoes"),
        (1, 320, 1830.50, 2),
        (2, 45, 290.00, 0),
        (3, 610, 4120.75, 5),
        (4, 12, 150.00, 0),
    ]
    with open(os.path.join(trab, "j3_base.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    return {"ok": ["dias_desde_cadastro"]}
