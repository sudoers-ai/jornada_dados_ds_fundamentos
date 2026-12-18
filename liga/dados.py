# -*- coding: utf-8 -*-
"""Carrega os dados da Liga (arquivos CSV em dados/) e guarda as cores."""
import os

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")

# data de referencia dos dados (o "hoje" da foto). Fixa, nunca date.today().
from datetime import date
HOJE = date(2026, 9, 1)

V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"


def existe():
    return all(os.path.isfile(os.path.join(DADOS, nome)) for nome in
               ("clientes.csv", "pedidos.csv", "antifraude_legado.csv"))


def pedidos():
    df = pd.read_csv(os.path.join(DADOS, "pedidos.csv"), parse_dates=["data_pedido"])
    return df


def clientes():
    return pd.read_csv(os.path.join(DADOS, "clientes.csv"), parse_dates=["cadastro_em"])


def antifraude():
    return pd.read_csv(os.path.join(DADOS, "antifraude_legado.csv"), parse_dates=["data_pedido"])


def milhar(n):
    return "{:,}".format(int(n)).replace(",", ".")
