# Quanto acerta quem não usa modelo nenhum?

**De:** Marina, do Marketing

> Oi! Mandei uma campanha para 500 clientes e anotei quem respondeu em
> `chamados/j1_campanha.csv`. O pessoal de dados quer treinar um modelo para
> prever quem responde. Antes de gastar com isso: **quanto acertaria quem não usa
> modelo nenhum e simplesmente chuta sempre a resposta mais comum?** Se o modelo
> não bater isso, não vale a pena.

**Está resolvido quando:** você diz qual é a classe mais comum e qual seria a acurácia de quem chuta sempre ela.

## O que você recebeu

* `chamados/j1_campanha.csv`: uma linha por cliente, com a coluna `respondeu` (1 ou 0);
* a folha **`chamados/j1.txt`**, onde você grava a resposta.

## Como resolver

1. Veja a proporção de quem respondeu. Numa célula de notebook:
   `import pandas as pd; pd.read_csv("chamados/j1_campanha.csv").respondeu.mean()`
2. A acurácia do "chute" é a fração da **classe mais comum** (em %).
3. Grave as duas respostas em `chamados/j1.txt` e confira: `make conferir c=j1`

Não precisa treinar nada: a régua é só uma conta.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Matriz de Confusão: o que a Precisão e o Recall NÃO te contam](https://www.youtube.com/shorts/BJUpDDMw948) — corte rápido
<!-- videos:fim -->
