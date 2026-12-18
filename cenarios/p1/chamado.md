# O modelo acerta 99%, podemos lançar?

**De:** Teresa, diretora de Operações

> O time treinou um detector de fraude e ele **acerta 99%** dos pedidos! Anotei o
> resultado em `chamados/p1_resultado.csv`: para cada pedido, o que era de verdade
> (`verdade`) e o que o modelo previu (`previsao_modelo`). Com 99% de acerto,
> **podemos lançar já?**

**Está resolvido quando:** você diz se dá para lançar só com essa acurácia, qual seria a acurácia de quem não usa modelo nenhum e quantas fraudes o modelo de fato pegou.

## O que você recebeu

* `chamados/p1_resultado.csv`: uma linha por pedido, com `verdade` (1 = fraude) e `previsao_modelo` (1 = o modelo marcou);
* a folha **`chamados/p1.txt`**.

## Como resolver

1. A fraude é rara. Veja a proporção de `verdade`:
   `import pandas as pd; d = pd.read_csv("chamados/p1_resultado.csv"); d.verdade.mean()`
2. Quem chuta sempre "não é fraude" já acerta a fração da classe mais comum. Compare com os 99% do modelo.
3. Conte as fraudes que o modelo **realmente pegou**: `len(d[(d.verdade==1) & (d.previsao_modelo==1)])`.
4. Grave em `chamados/p1.txt` e confira: `make conferir c=p1`

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Recall: a métrica que não deixa caso escapar](https://www.youtube.com/shorts/VbYEnyKhR5g) — corte rápido
<!-- videos:fim -->
