# Treinamos igual e deu diferente

**De:** Bianca, de Dados & BI

> Rodei o treino duas vezes, com o mesmo código e os mesmos dados, e os resultados
> saíram **diferentes**. Guardei as duas execuções em `chamados/s2_execucoes.csv`.
> O que está acontecendo, e como garanto que amanhã dá o mesmo número?

**Está resolvido quando:** você aponta a causa, conta em quantos pedidos as execuções discordam e diz se fixar a semente resolve.

## O que você recebeu

* `chamados/s2_execucoes.csv`: uma linha por pedido, com `previsao_execucao1` e `previsao_execucao2`;
* a folha **`chamados/s2.txt`**.

## Como resolver

1. Mesmo código e mesmos dados, resultado diferente: algo está sendo sorteado **sem semente fixa** (a divisão treino/teste, por exemplo).
2. Conte em quantos pedidos as duas execuções discordam:
   `import pandas as pd; d = pd.read_csv("chamados/s2_execucoes.csv"); (d.previsao_execucao1 != d.previsao_execucao2).sum()`
3. Decida e grave em `chamados/s2.txt`. Confira: `make conferir c=s2`
