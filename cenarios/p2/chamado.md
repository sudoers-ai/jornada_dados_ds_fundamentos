# No teste o modelo é ótimo, na vida real decepciona

**De:** Bianca, de Dados & BI

> Nosso modelo deu um resultado lindo no teste, mas em produção ele erra muito
> mais. Puxei os pedidos em `chamados/p2_pedidos.csv` com duas formas de separar
> treino e teste: uma **por sorteio** (`particao_aleatoria`) e outra **por tempo**
> (`particao_temporal`). Qual devíamos usar, e por que o teste engana?

**Está resolvido quando:** você escolhe a divisão certa e diz quantos clientes acabam nos dois lados quando a divisão é por sorteio.

## O que você recebeu

* `chamados/p2_pedidos.csv`: uma linha por pedido, com `id_cliente`, `data_pedido` e as duas partições;
* a folha **`chamados/p2.txt`**.

## Como resolver

1. Em produção só se conhece o passado: treina-se com os pedidos antigos e testa-se nos recentes.
2. Na divisão por sorteio, o **mesmo cliente** pode ter um pedido no treino e outro no teste. Conte quantos clientes caem nos dois lados:
   `import pandas as pd; d = pd.read_csv("chamados/p2_pedidos.csv")`
   `g = d.groupby("id_cliente").particao_aleatoria.nunique(); (g > 1).sum()`
3. Decida a divisão, escreva o motivo e grave em `chamados/p2.txt`. Confira: `make conferir c=p2`
