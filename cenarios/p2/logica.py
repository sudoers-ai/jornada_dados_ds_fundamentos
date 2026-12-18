# -*- coding: utf-8 -*-
"""Chamado p2: no teste e otimo, na vida real decepciona (divisao aleatoria vaza cliente)"""
import csv
import os
import random
from collections import defaultdict
from datetime import date, timedelta

ARQUIVOS = ["p2_pedidos.csv"]
INICIO = date(2026, 3, 1)

MODELO = ("# Chamado p2 - No teste e otimo, na vida real decepciona\n"
          '# Troque "Sua vez" pela sua resposta.')

CAMPOS = [
    {"chave": "tipo_divisao", "rotulo": "como dividir treino e teste", "kind": "escolha",
     "opcoes": ["aleatoria", "temporal"], "correta": "temporal",
     "porque": "a divisao aleatoria sorteia pedidos e deixa o mesmo cliente no treino e no teste; "
               "em producao so se conhece o passado, entao a divisao certa e por tempo."},
    {"chave": "clientes_vazados_aleatoria", "rotulo": "quantos clientes caem nos dois lados na divisao aleatoria",
     "kind": "numero", "ref": "clientes_vazados_aleatoria", "tol": 0,
     "porque": "sao os clientes com pedido no treino E no teste quando a divisao e por sorteio: o "
               "modelo ja viu esse cliente e acerta facil no teste."},
    {"chave": "motivo", "rotulo": "por que o teste fica otimista", "kind": "preenchido"},
]


def criar_dados(trab):
    rng = random.Random(303)
    linhas = [("id_pedido", "id_cliente", "data_pedido", "particao_aleatoria", "particao_temporal")]
    pid = 1000
    for cli in range(1, 121):
        for _ in range(rng.randint(1, 5)):
            dia = rng.randint(0, 179)
            d = INICIO + timedelta(days=dia)
            aleat = "teste" if rng.random() < 0.25 else "treino"
            temp = "teste" if dia >= 135 else "treino"
            linhas.append((pid, cli, d.isoformat(), aleat, temp))
            pid += 1
    with open(os.path.join(trab, "p2_pedidos.csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(linhas)


def refs(trab):
    with open(os.path.join(trab, "p2_pedidos.csv"), encoding="utf-8") as f:
        r = list(csv.DictReader(f))
    lados = defaultdict(set)
    for x in r:
        lados[x["id_cliente"]].add(x["particao_aleatoria"])
    vaz = sum(1 for s in lados.values() if "treino" in s and "teste" in s)
    return {"clientes_vazados_aleatoria": vaz}
