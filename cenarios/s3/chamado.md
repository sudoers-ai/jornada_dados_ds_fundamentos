# A retenção está em 95%, podemos comemorar?

**De:** Juliana, do Marketing

> O relatório diz que **95% dos nossos clientes continuam ativos** — retenção de
> sonho! Mas quando fui conferir a base em `chamados/s3_clientes.csv`, achei
> estranho. Dá para comemorar?

**Está resolvido quando:** você diz quem deve entrar na conta da retenção, calcula a retenção honesta e decide se dá para comemorar.

## O que você recebeu

* `chamados/s3_clientes.csv`: todos os clientes do período, com a coluna `status` (`ativo` ou `cancelado`);
* a folha **`chamados/s3.txt`**.

## Como resolver

1. Os 95% saíram de contar **só os clientes que ficaram**. Mas quem cancelou também era cliente: tirá-los antes infla o número.
2. Calcule a retenção sobre **todos** os clientes:
   `import pandas as pd; d = pd.read_csv("chamados/s3_clientes.csv"); 100 * (d.status == "ativo").mean()`
3. Decida e grave em `chamados/s3.txt`. Confira: `make conferir c=s3`
