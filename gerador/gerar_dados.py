# -*- coding: utf-8 -*-
"""
Gerador dos dados da Liga Sudoers para a disciplina de Fundamentos de Data
Science.

A disciplina passou a usar o MOMENTO canonico da Liga (universo v1, momento
v1-padrao-2026-09): semente 42, 500 pessoas, 200 produtos, 5.000 pedidos, hoje
fixo 01/09/2026. O momento vem do gerador canonico (gerador/liga_sudoers_gen.py,
copia fiel, md5 c3dfeabc...) e e o mesmo em todos os cursos: a pessoa 1 e a
mesma pessoa aqui, no jornada_dados e no NoSQL.

O que e SO desta disciplina (o alvo comprou_de_novo_30d e as colunas do futuro,
a tabela plana de antifraude que vaza) vive na EXTENSAO
(gerador/extensao_ds_fundamentos.py): ela LE o momento e ACRESCENTA colunas e
tabelas, com semente propria derivada de 42, sem alterar nenhuma linha do
momento.

    python -m gerador.gerar_dados            escreve dados/*.csv
    python -m gerador.gerar_dados --resumo   so mostra as contagens

Os dados saem IGUAIS em qualquer maquina: semente fixa e data de referencia
fixa, sem leitura de relogio. Rode duas vezes e os arquivos sao identicos.

As tabelas de trabalho:

  dados/pedidos.csv       um pedido por linha (a trilha das etapas 1 a 4)
  dados/clientes.csv      um cliente por linha
  dados/antifraude_legado.csv   a tabela plana que o colega deixou (etapa 5)
"""
import argparse
import os

from gerador.liga_sudoers_gen import gerar_universo
from gerador.extensao_ds_fundamentos import estender

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")


def gerar():
    u = gerar_universo()                 # momento canonico: semente 42, 500/200/5000
    return estender(u)                   # le o momento e acrescenta as colunas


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
    print("  momento             : v1-padrao-2026-09 (universo v1, semente 42)")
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
