# -*- coding: utf-8 -*-
"""Chamado j2: a taxa de recompra caiu na ultima semana - esta ruim?"""
import csv
import os
from datetime import date, timedelta

ARQUIVOS = ["j2_semanas.csv"]
HOJE = date(2026, 9, 1)

MODELO = ("# Chamado j2 - A recompra caiu nas ultimas semanas?\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "causa", "rotulo": "a causa da queda", "kind": "escolha",
     "opcoes": ["modelo_piorou", "dados_imaturos", "sazonalidade"], "correta": "dados_imaturos",
     "porque": "as ultimas semanas ainda nao fecharam a janela de 30 dias: a recompra delas "
               "ainda nao da para observar, e parece baixa de mentira."},
    {"chave": "semanas_a_ignorar", "rotulo": "quantas semanas recentes ignorar (as imaturas)",
     "kind": "numero", "ref": "semanas_a_ignorar", "tol": 0,
     "porque": "sao imaturas as semanas que comecaram ha menos de 30 dias do 'hoje' dos dados."},
]


def _semanas():
    # 12 semanas, a mais recente terminando em HOJE
    linhas = []
    for k in range(11, -1, -1):
        inicio = HOJE - timedelta(days=7 * (k + 1) - 1)
        dias = (HOJE - inicio).days
        madura = dias >= 30
        taxa = 40.0 if madura else max(6.0, 40.0 - (30 - dias))
        linhas.append((inicio.isoformat(), round(taxa, 1), "sim" if madura else "nao"))
    return linhas


def criar_dados(trab):
    linhas = [("semana_inicio", "taxa_recompra_pct", "madura")] + _semanas()
    with open(os.path.join(trab, "j2_semanas.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "j2_semanas.csv"), encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    imaturas = sum(1 for x in r if x["madura"] == "nao")
    return {"semanas_a_ignorar": imaturas}
