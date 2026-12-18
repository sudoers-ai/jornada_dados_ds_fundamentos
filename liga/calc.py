# -*- coding: utf-8 -*-
"""
As contas de referencia da trilha: os numeros que o aluno le nos notebooks e
anota nas folhas de resposta. O mesmo codigo que o notebook usa para IMPRIMIR
um numero e o que a conferencia usa para CONFERIR: assim nunca divergem.

Tudo e deterministico (dados com semente fixa), entao as contas sao estaveis.
"""
from datetime import timedelta

import pandas as pd

from liga import dados

LEAK_ANTIFRAUDE = ["taxa_fraude_cliente", "status"]
FEATURES_HONESTAS = ["valor", "qtd_itens", "hora_compra", "forma_pagamento", "uf_entrega"]

# colunas candidatas da etapa 2, e as que vem do FUTURO
CANDIDATAS = ["valor", "qtd_itens", "canal", "forma_pagamento", "uf_entrega",
              "segmento", "comprou_de_novo_30d", "devolvido", "avaliacao"]
DO_FUTURO = ["avaliacao", "comprou_de_novo_30d", "devolvido"]

_CACHE = {}


def _corte_maduro():
    """So os pedidos cujo alvo de 30 dias ja da para observar (data <= hoje-30)."""
    return pd.Timestamp(dados.HOJE - timedelta(days=30))


def baseline_pct():
    """A acuracia de quem 'chuta sempre a classe mais comum', no periodo certo."""
    ped = dados.pedidos()
    maduro = ped[ped.data_pedido <= _corte_maduro()]
    p = maduro.comprou_de_novo_30d.mean()
    return round(100 * max(p, 1 - p), 1)


def taxa_recompra_tudo_pct():
    ped = dados.pedidos()
    return round(100 * ped.comprou_de_novo_30d.mean(), 1)


def taxa_recompra_maduro_pct():
    ped = dados.pedidos()
    maduro = ped[ped.data_pedido <= _corte_maduro()]
    return round(100 * maduro.comprou_de_novo_30d.mean(), 1)


def clientes_vazados_aleatoria():
    """Quantos clientes aparecem ao MESMO tempo no treino e no teste quando a
    divisao e por sorteio de linhas (o erro classico)."""
    from sklearn.model_selection import train_test_split
    ped = dados.pedidos()
    treino, teste = train_test_split(ped, test_size=0.25, random_state=42)
    comuns = set(treino.id_cliente) & set(teste.id_cliente)
    return len(comuns)


def _auc(features):
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.metrics import roc_auc_score
    df = dados.antifraude().sort_values("data_pedido").reset_index(drop=True)
    corte = int(len(df) * 0.75)
    treino, teste = df.iloc[:corte], df.iloc[corte:]
    X = pd.get_dummies(df[features], dtype=float)
    Xtr, Xte = X.iloc[:corte], X.iloc[corte:]
    modelo = HistGradientBoostingClassifier(random_state=0).fit(Xtr, treino.is_fraude)
    return roc_auc_score(teste.is_fraude, modelo.predict_proba(Xte)[:, 1])


def auc_vazado():
    """O AUC bonito que o notebook herdado anunciava (com as colunas que vazam)."""
    return round(_auc(FEATURES_HONESTAS + LEAK_ANTIFRAUDE), 2)


def auc_honesto():
    """O AUC quando tiramos as colunas que so existem depois da compra."""
    return round(_auc(FEATURES_HONESTAS), 2)


def referencias():
    """Todos os numeros de referencia, em cache (as contas rodam uma vez)."""
    if not _CACHE:
        _CACHE.update({
            "baseline_pct": baseline_pct(),
            "clientes_vazados_aleatoria": clientes_vazados_aleatoria(),
            "auc_vazado": auc_vazado(),
            "auc_honesto": auc_honesto(),
            "do_futuro": sorted(DO_FUTURO),
        })
    return _CACHE
