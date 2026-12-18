# Ele funciona para todos os clientes?

**De:** Teresa, diretora de Operações

> O modelo foi aprovado! Antes de anunciar para a imprensa que ele **funciona para
> todos os clientes do Brasil**, puxei a base usada no treino em
> `chamados/s1_clientes.csv`. Dá para afirmar isso?

**Está resolvido quando:** você diz se a conclusão vale para todos os clientes, quantos estados a base cobre e qual viés isso cria.

## O que você recebeu

* `chamados/s1_clientes.csv`: a base de clientes usada, com a coluna `uf`;
* a folha **`chamados/s1.txt`**.

## Como resolver

1. Veja de quantos estados diferentes são os clientes:
   `import pandas as pd; pd.read_csv("chamados/s1_clientes.csv").uf.nunique()`
2. O Brasil tem 27 UFs. Se a base cobre só algumas, sobre o resto do país não dá para concluir nada.
3. Decida o viés e grave em `chamados/s1.txt`. Confira: `make conferir c=s1`

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk) — corte rápido
<!-- videos:fim -->
