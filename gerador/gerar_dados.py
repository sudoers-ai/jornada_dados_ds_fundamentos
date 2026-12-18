# -*- coding: utf-8 -*-
"""
Gerador dos dados da Liga Sudoers para a disciplina de Fundamentos de Data
Science. Repositorio AUTOCONTIDO: este gerador vive aqui dentro e nao depende
de nenhum outro repo.

    python -m gerador.gerar_dados            escreve dados/*.csv
    python -m gerador.gerar_dados --resumo   so mostra as contagens

Os dados saem IGUAIS em qualquer maquina: semente fixa (42), data de
referencia fixa (2026-09-01) e nenhuma leitura de relogio. Rode duas vezes e
os arquivos sao byte a byte identicos.

Universo: o e-commerce da Liga, que entrega em SP, MG e RJ. Cada pedido vira
dado. Duas tabelas de trabalho:

  dados/pedidos.csv       um pedido por linha (a trilha das etapas 1 a 4)
  dados/clientes.csv      um cliente por linha
  dados/antifraude_legado.csv   a tabela plana que o colega deixou (etapa 5)

As colunas que SO existem depois (devolvido, avaliacao, recompra...) ficam no
arquivo de proposito: a disciplina e justamente aprender a nao usa-las cedo.
"""
import argparse
import os
import random
from datetime import date, timedelta

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")

SEMENTE = 42
HOJE = date(2026, 9, 1)          # o "hoje" da foto dos dados; constante fixa, sem relogio
DIAS_HISTORICO = 180
INICIO = HOJE - timedelta(days=DIAS_HISTORICO)
N_CLIENTES = 400
N_PEDIDOS = 4000

UFS = ["SP", "MG", "RJ"]
UF_PESO = [0.55, 0.28, 0.17]
SEGMENTOS = ["novo", "recorrente", "premium"]
SEG_PESO = [0.50, 0.35, 0.15]
CANAIS = ["app", "site", "telefone"]
CANAL_PESO = [0.55, 0.35, 0.10]
PAGAMENTOS = ["pix", "cartao", "boleto"]
PAG_PESO = [0.45, 0.42, 0.13]

# chance de o cliente comprar de novo em 30 dias, por segmento (a "verdade"
# que o baseline nunca alcanca sozinho)
RECOMPRA_BASE = {"novo": 0.18, "recorrente": 0.42, "premium": 0.66}


def _escolher(rng, opcoes, pesos):
    return rng.choices(opcoes, weights=pesos, k=1)[0]


def gerar_clientes(rng):
    linhas = []
    for cid in range(1, N_CLIENTES + 1):
        uf = _escolher(rng, UFS, UF_PESO)
        seg = _escolher(rng, SEGMENTOS, SEG_PESO)
        # cadastro entre 1 ano antes do inicio e 30 dias antes de hoje
        dmin = (INICIO - timedelta(days=365)).toordinal()
        dmax = (HOJE - timedelta(days=30)).toordinal()
        cadastro = date.fromordinal(rng.randint(dmin, dmax))
        linhas.append({"id_cliente": cid, "uf": uf, "segmento": seg,
                       "cadastro_em": cadastro.isoformat()})
    return pd.DataFrame(linhas)


def gerar_pedidos(rng, clientes):
    seg_por_cliente = dict(zip(clientes.id_cliente, clientes.segmento))
    uf_por_cliente = dict(zip(clientes.id_cliente, clientes.uf))
    # premium e recorrente compram mais vezes
    peso_cliente = [ {"novo": 1.0, "recorrente": 2.2, "premium": 3.5}[seg_por_cliente[c]]
                     for c in clientes.id_cliente ]
    brutos = []
    for pid in range(1, N_PEDIDOS + 1):
        cid = rng.choices(list(clientes.id_cliente), weights=peso_cliente, k=1)[0]
        dia = date.fromordinal(rng.randint(INICIO.toordinal(), HOJE.toordinal()))
        seg = seg_por_cliente[cid]
        valor = round(abs(rng.gauss(180, 90)) + 20, 2)
        qtd = rng.randint(1, 8)
        canal = _escolher(rng, CANAIS, CANAL_PESO)
        pagto = _escolher(rng, PAGAMENTOS, PAG_PESO)
        # entrega quase sempre na UF do cliente
        uf_entrega = uf_por_cliente[cid] if rng.random() < 0.92 else _escolher(rng, UFS, UF_PESO)
        brutos.append({"id_pedido": pid, "id_cliente": cid, "data_pedido": dia,
                       "segmento": seg, "uf_entrega": uf_entrega, "canal": canal,
                       "forma_pagamento": pagto, "valor": valor, "qtd_itens": qtd})
    df = pd.DataFrame(brutos).sort_values(["data_pedido", "id_pedido"]).reset_index(drop=True)

    # colunas do FUTURO (so existem depois da compra) ------------------------
    # recompra: o cliente fez OUTRO pedido nos 30 dias seguintes a este?
    por_cliente = {}
    for cid, dia in zip(df.id_cliente, df.data_pedido):
        por_cliente.setdefault(cid, []).append(dia)
    for cid in por_cliente:
        por_cliente[cid].sort()

    recompra, devolvido, avaliacao = [], [], []
    for cid, dia, seg in zip(df.id_cliente, df.data_pedido, df.segmento):
        datas = por_cliente[cid]
        tem_proximo = any(dia < d <= dia + timedelta(days=30) for d in datas)
        # a verdade tem ruido: mesmo sem proximo pedido observado, a propensao existe
        propensao = RECOMPRA_BASE[seg]
        alvo = tem_proximo or (rng.random() < propensao * 0.25)
        recompra.append(1 if alvo else 0)
        devolvido.append(1 if rng.random() < 0.08 else 0)
        # avaliacao so existe para parte dos pedidos ja entregues
        avaliacao.append(rng.randint(1, 5) if rng.random() < 0.45 else "")
    df["comprou_de_novo_30d"] = recompra          # o ALVO (futuro)
    df["devolvido"] = devolvido                    # futuro
    df["avaliacao"] = avaliacao                    # futuro
    df["data_pedido"] = df.data_pedido.map(lambda d: d.isoformat())
    return df


def gerar_antifraude(rng, pedidos):
    """A tabela plana que o colega deixou: parece pronta, mas vaza o futuro.

    is_fraude e o rotulo. taxa_fraude_cliente foi calculada com TODOS os
    pedidos do cliente, inclusive este e os seguintes: carrega o rotulo dentro
    (vazamento de alvo). status so fica 'cancelado' DEPOIS que a fraude e
    descoberta. As duas delatam a resposta.
    """
    base = pedidos.copy()
    n = len(base)
    # fraude de verdade: rara, ligada a pedido de alto valor fora da UF do cliente
    fraude = []
    for valor, uf, seg in zip(base.valor, base.uf_entrega, base.segmento):
        p = 0.02
        if valor > 300:
            p += 0.05
        fraude.append(1 if rng.random() < p else 0)
    base["is_fraude"] = fraude
    # taxa_fraude_cliente: media do rotulo POR CLIENTE (vaza o alvo)
    taxa = base.groupby("id_cliente").is_fraude.transform("mean")
    base["taxa_fraude_cliente"] = taxa.round(3)
    # status atual: fraude confirmada vira cancelado (so existe depois)
    base["status"] = ["cancelado" if f else "entregue" for f in base.is_fraude]
    base["hora_compra"] = [rng.randint(0, 23) for _ in range(n)]
    cols = ["id_pedido", "data_pedido", "valor", "qtd_itens", "hora_compra",
            "forma_pagamento", "uf_entrega", "status", "taxa_fraude_cliente", "is_fraude"]
    return base[cols]


def gerar():
    rng = random.Random(SEMENTE)
    clientes = gerar_clientes(rng)
    pedidos = gerar_pedidos(rng, clientes)
    antifraude = gerar_antifraude(rng, pedidos)
    return clientes, pedidos, antifraude


def escrever():
    os.makedirs(DADOS, exist_ok=True)
    clientes, pedidos, antifraude = gerar()
    clientes.to_csv(os.path.join(DADOS, "clientes.csv"), index=False)
    pedidos.to_csv(os.path.join(DADOS, "pedidos.csv"), index=False)
    antifraude.to_csv(os.path.join(DADOS, "antifraude_legado.csv"), index=False)
    return clientes, pedidos, antifraude


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--resumo", action="store_true")
    args = ap.parse_args()
    clientes, pedidos, antifraude = escrever()
    print("  clientes            : %d" % len(clientes))
    print("  pedidos             : %d  (de %s a %s)"
          % (len(pedidos), pedidos.data_pedido.min(), pedidos.data_pedido.max()))
    print("  taxa de recompra    : %.1f%%" % (100 * pedidos.comprou_de_novo_30d.mean()))
    print("  antifraude_legado   : %d linhas, %d fraudes"
          % (len(antifraude), int(antifraude.is_fraude.sum())))
    if not args.resumo:
        print("  escrito em dados/: clientes.csv, pedidos.csv, antifraude_legado.csv")


if __name__ == "__main__":
    main()
