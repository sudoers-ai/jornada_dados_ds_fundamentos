# A recompra caiu nas últimas semanas, está ruim?

**De:** Teresa, diretora de Operações

> A taxa de recompra em 30 dias vinha em 40% e, nas últimas semanas, despencou
> para 16%. Puxei os números por semana em `chamados/j2_semanas.csv`. O modelo
> piorou? Precisamos agir?

**Está resolvido quando:** você aponta a causa certa da queda e diz quantas semanas recentes não dá para usar ainda.

## O que você recebeu

* `chamados/j2_semanas.csv`: uma linha por semana, com `taxa_recompra_pct` e `madura`;
* a folha **`chamados/j2.txt`**.

## Como resolver

1. Olhe a coluna `madura`: as semanas que começaram há menos de 30 dias ainda não
   fecharam a janela de recompra — a recompra delas ainda vai acontecer.
2. Decida a causa: o modelo piorou, os dados estão imaturos, ou é sazonalidade?
3. Conte quantas semanas recentes são imaturas (não dá para usar ainda).
4. Grave em `chamados/j2.txt` e confira: `make conferir c=j2`