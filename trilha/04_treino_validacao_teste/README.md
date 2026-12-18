# 4️⃣ Treino, validação e teste

> ⬅️ [etapa 3](../03_a_regua/README.md) · Etapa 4 de 6

| | |
|---|---|
| **Notebook** | `notebooks/04_treino_validacao_teste.ipynb` |
| **A sua resposta** | `respostas/etapa4.txt` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Para saber se o modelo acerta o **futuro**, você o testa em dados que ele não viu. Sortear linhas (divisão aleatória) deixa o mesmo cliente no treino e no teste: o modelo decora em vez de prever. Em produção só se conhece o **passado**, então a divisão honesta é **temporal** — treina com os meses antigos, testa nos recentes.

> 📺 **Para assistir** (opcional). Vídeos do canal da Sudoers que explicam a base
> desta etapa, no [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg):
>
> - [Aula 02 - Modelagem Supervisionada - Classificação](https://www.youtube.com/watch?v=iOxAR-nNzsw&list=PLG3GQy8QFLFg) (6 min) — o tipo de problema da recompra  
> - [Aula 13 - Validação Cruzada](https://www.youtube.com/watch?v=_0CxkzVyFBM&list=PLG3GQy8QFLFg) (6 min) — como se valida um modelo sem se enganar

## ▶️ Passo a passo

### 1. Veja onde você está

No terminal (no Windows, o do **Ubuntu**), na pasta do repositório:

```bash
make status
```

A linha com ➡️ aponta para esta etapa.

### 2. Abra o notebook

No navegador, abra **http://localhost:9141** e, no painel da esquerda, dê dois cliques em
**`04_treino_validacao_teste.ipynb`** (pasta `notebooks`). Rode as células em ordem (`Shift + Enter`),
**lendo o texto entre elas** — é ali que está o conteúdo.

### 3. Preencha a sua resposta

Esta etapa é de **leitura e decisão**: você não programa. Abra o arquivo
**`respostas/etapa4.txt`** (na pasta `respostas`) e troque cada "Sua vez" pela
sua resposta:

- **divisao**: como dividir treino e teste (aleatória ou temporal)
- **clientes_vazados_aleatoria**: o número que o notebook mostra para a divisão aleatória
- **vaza_no_teste_temporal**: na divisão temporal, entra data do futuro no treino?

Salve o arquivo (`Ctrl + S`).

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Por que o sorteio de linhas vaza o mesmo cliente para os dois lados?
* O que a divisão temporal garante?
* Por que nenhuma data nem cliente pode vazar entre treino e teste?

## ✔️ Confira a etapa 4

```bash
make conferir e=4
```

A conferência lê a sua folha `respostas/etapa4.txt` e diz, campo a campo, o que
já está certo e o que falta. Enquanto houver "Sua vez", ela **reprova**: é assim que
sabemos que a etapa pede uma decisão sua, e não só o ambiente no ar.

> Travou num campo? `make gabarito e=4` escreve uma resposta que passa, para você
> comparar com a sua.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `make conferir` diz "ainda não respondido" | Você deixou um "Sua vez" na folha. Abra `respostas/etapa4.txt`, responda e salve |
| A folha não existe | `make refazer e=4` devolve a folha em branco |
| O JupyterLab não abre | `make status`; se precisar, `make subir` |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook `04_treino_validacao_teste.ipynb` até o fim
* [ ] Preenchi `respostas/etapa4.txt` (nenhum "Sua vez" sobrou)
* [ ] `make conferir e=4` termina com **✅ Etapa 4 conferida**

---

# ➡️ Continue em [etapa 5 — O modelo bom demais](../05_o_modelo_bom_demais/README.md)
