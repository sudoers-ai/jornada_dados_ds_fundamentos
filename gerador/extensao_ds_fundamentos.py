# -*- coding: utf-8 -*-
"""
Extensao do universo Liga Sudoers para a disciplina de Fundamentos de Data
Science.

O gerador canonico (liga_sudoers_gen.py, universo v1) conhece pessoas,
produtos e pedidos. Esta disciplina precisa de colunas que SO existem depois
da compra (o alvo comprou_de_novo_30d, devolvido, avaliacao) e de uma tabela
plana de antifraude que vaza o futuro de proposito. Nada disso existe no
momento canonico.

Este modulo LE o universo canonico (semente 42, 500 pessoas, 200 produtos,
5.000 pedidos, hoje fixo 01/09/2026) e ACRESCENTA essas colunas e tabelas,
sem alterar nenhuma linha do momento. A semente propria e derivada de 42 e do
nome da disciplina, entao os dados saem iguais em qualquer maquina.

As colunas do FUTURO (devolvido, avaliacao, comprou_de_novo_30d) e as colunas
que vazam (taxa_fraude_cliente, status) ficam aqui de proposito: a disciplina
e justamente aprender a reconhece-las e a nao usa-las cedo.
"""
from __future__ import annotations

import random
from datetime import date, datetime, timedelta

import pandas as pd

# semente propria, derivada de 42 e do nome "ds_fundamentos" (soma dos
# codigos das letras). Deterministica e independente da do universo.
SEMENTE_UNIVERSO = 42
SEMENTE_EXT = SEMENTE_UNIVERSO * 1000 + (sum(ord(c) for c in "ds_fundamentos") % 1000)

HOJE = date(2026, 9, 1)            # o "hoje" fixo do universo canonico

SEGMENTOS = ["novo", "recorrente", "premium"]
SEG_PESO = [0.50, 0.35, 0.15]
CANAIS = ["app", "site", "telefone"]
CANAL_PESO = [0.55, 0.35, 0.10]
PAGAMENTOS = ["pix", "cartao", "boleto"]
PAG_PESO = [0.45, 0.42, 0.13]

# chance de o cliente comprar de novo em 30 dias, por segmento (a "verdade"
# que o baseline nunca alcanca sozinho). O premium volta mais que o novo.
RECOMPRA_BASE = {"novo": 0.18, "recorrente": 0.42, "premium": 0.66}


def _escolher(rng, opcoes, pesos):
    return rng.choices(opcoes, weights=pesos, k=1)[0]


def estender(u):
    """Recebe o Universo canonico e devolve (clientes, pedidos, antifraude)
    como DataFrames do pandas, ja com as colunas da disciplina."""
    rng = random.Random(SEMENTE_EXT)

    # ---------------- clientes ----------------
    # id/uf/cadastro vem do momento; segmento e a coluna acrescentada.
    seg_por_cliente, uf_por_cliente = {}, {}
    clientes_linhas = []
    for p in sorted(u.pessoas, key=lambda x: x["id"]):
        seg = _escolher(rng, SEGMENTOS, SEG_PESO)
        seg_por_cliente[p["id"]] = seg
        uf_por_cliente[p["id"]] = p["uf"]
        cadastro = datetime.fromisoformat(p["created_at"]).date()
        clientes_linhas.append({"id_cliente": p["id"], "uf": p["uf"],
                                "segmento": seg, "cadastro_em": cadastro.isoformat()})
    clientes = pd.DataFrame(clientes_linhas)

    # ---------------- pedidos ----------------
    brutos = []
    for ped in u.pedidos:
        cid = ped["id_pessoa"]
        dt = datetime.fromisoformat(ped["dt_venda"])
        dia = dt.date()
        qtd = sum(it["qtde"] for it in ped["itens"])
        canal = _escolher(rng, CANAIS, CANAL_PESO)
        pagto = _escolher(rng, PAGAMENTOS, PAG_PESO)
        brutos.append({
            "id_pedido": ped["id"], "id_cliente": cid, "data_pedido": dia,
            "segmento": seg_por_cliente[cid], "uf_entrega": ped["auditoria"]["uf"],
            "canal": canal, "forma_pagamento": pagto,
            "valor": round(ped["valor_total"], 2), "qtd_itens": qtd,
            "_hora": dt.hour, "_fraude": 1 if ped["fraude"] else 0,
        })
    df = pd.DataFrame(brutos).sort_values(["data_pedido", "id_pedido"]).reset_index(drop=True)

    # colunas do FUTURO -----------------------------------------------------
    por_cliente = {}
    for cid, dia in zip(df.id_cliente, df.data_pedido):
        por_cliente.setdefault(cid, []).append(dia)
    for cid in por_cliente:
        por_cliente[cid].sort()

    recompra, devolvido, avaliacao = [], [], []
    for cid, dia, seg in zip(df.id_cliente, df.data_pedido, df.segmento):
        datas = por_cliente[cid]
        tem_proximo = any(dia < d <= dia + timedelta(days=30) for d in datas)
        # a verdade tem ruido: mesmo sem proximo pedido observado, a propensao
        # existe. Nos pedidos dos ultimos 30 dias a janela ainda nao fechou,
        # entao a recompra deles aparece baixa - e esse o ponto da etapa 3.
        propensao = RECOMPRA_BASE[seg]
        alvo = tem_proximo or (rng.random() < propensao * 0.25)
        recompra.append(1 if alvo else 0)
        devolvido.append(1 if rng.random() < 0.08 else 0)
        avaliacao.append(rng.randint(1, 5) if rng.random() < 0.45 else "")

    pedidos = pd.DataFrame({
        "id_pedido": df.id_pedido, "id_cliente": df.id_cliente,
        "data_pedido": df.data_pedido.map(lambda d: d.isoformat()),
        "segmento": df.segmento, "uf_entrega": df.uf_entrega,
        "canal": df.canal, "forma_pagamento": df.forma_pagamento,
        "valor": df.valor, "qtd_itens": df.qtd_itens,
        "comprou_de_novo_30d": recompra, "devolvido": devolvido, "avaliacao": avaliacao,
    })

    # ---------------- antifraude (tabela plana que vaza) ----------------
    base = df.copy()
    base["is_fraude"] = base["_fraude"]
    base["status"] = ["cancelado" if f else "entregue" for f in base.is_fraude]
    base["hora_compra"] = base["_hora"]
    taxa = base.groupby("id_cliente").is_fraude.transform("mean")
    base["taxa_fraude_cliente"] = taxa.round(3)
    antifraude = base[["id_pedido", "data_pedido", "valor", "qtd_itens", "hora_compra",
                       "forma_pagamento", "uf_entrega", "status",
                       "taxa_fraude_cliente", "is_fraude"]].copy()
    antifraude["data_pedido"] = antifraude["data_pedido"].map(lambda d: d.isoformat())

    return clientes, pedidos, antifraude
