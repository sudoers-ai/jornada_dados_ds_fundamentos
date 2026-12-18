# -*- coding: utf-8 -*-
"""Chamado p3: 'uma IA para vender mais', o que da para prometer? (formular a pergunta)"""
import csv
import os
import re

ARQUIVOS = ["p3_amostra.csv"]

MODELO = ("# Chamado p3 - 'Uma IA para vender mais': o que da para prometer?\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "pergunta", "rotulo": "a pergunta respondivel com estes dados", "kind": "escolha",
     "opcoes": ["ia_para_vender_mais", "recompra_30d", "satisfacao_geral"], "correta": "recompra_30d",
     "porque": "'ia_para_vender_mais' nao e pergunta que os dados respondem, e 'satisfacao_geral' nao "
               "tem alvo na base. A respondivel e prever a recompra em 30 dias."},
    {"chave": "indicador", "rotulo": "o indicador mensuravel", "kind": "escolha",
     "opcoes": ["mais_vendas", "taxa_recompra_30d", "uma_ia_boa"], "correta": "taxa_recompra_30d",
     "porque": "indicador mensuravel e um numero que da para medir na base: a taxa de recompra em 30 dias."},
    {"chave": "prazo_dias", "rotulo": "o prazo da previsao, em dias", "kind": "numero",
     "ref": "prazo_dias", "tol": 0,
     "porque": "a janela do alvo comprou_de_novo_30d e de 30 dias: esse e o prazo da previsao."},
]


def criar_dados(trab):
    linhas = [
        ("id_pedido", "data_pedido", "valor", "comprou_de_novo_30d", "avaliacao"),
        (1, "2026-03-05", 196.88, 1, 2),
        (2, "2026-03-07", 150.64, 0, ""),
        (3, "2026-03-09", 89.90, 1, 5),
        (4, "2026-03-11", 312.00, 0, 4),
    ]
    with open(os.path.join(trab, "p3_amostra.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "p3_amostra.csv"), encoding="utf-8") as f:
        cabecalho = f.readline()
    achados = [int(x) for x in re.findall(r"_(\d+)d", cabecalho)]
    return {"prazo_dias": achados[0] if achados else 30}
