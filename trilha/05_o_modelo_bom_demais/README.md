# 5️⃣ O modelo bom demais

> ⬅️ [etapa 4](../04_treino_validacao_teste/README.md) · Etapa 5 de 6

| | |
|---|---|
| **Notebook** | `notebooks/05_o_modelo_bom_demais.ipynb` |
| **A sua resposta** | `respostas/etapa5.txt` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

Um colega deixou um notebook de antifraude com **AUC de 0,99**. Foi para produção e não pegava nem metade das fraudes. O algoritmo estava certo; a **tabela** estava errada. Esta etapa é a investigação: achar as colunas que vazam o futuro, tirá-las, e ver o AUC honesto. Um resultado perfeito é quase sempre um erro de modelagem, não um talento do modelo.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o)
<!-- videos:fim -->

## ▶️ Passo a passo

### 1. Veja onde você está

No terminal (no Windows, o do **Ubuntu**), na pasta do repositório:

```bash
make status
```

A linha com ➡️ aponta para esta etapa.

### 2. Abra o notebook

No navegador, abra **http://localhost:9141** e, no painel da esquerda, dê dois cliques em
**`05_o_modelo_bom_demais.ipynb`** (pasta `notebooks`). Rode as células em ordem (`Shift + Enter`),
**lendo o texto entre elas** — é ali que está o conteúdo.

### 3. Preencha a sua resposta

Esta etapa é de **leitura e decisão**: você não programa. Abra o arquivo
**`respostas/etapa5.txt`** (na pasta `respostas`) e troque cada "Sua vez" pela
sua resposta:

- **colunas_que_vazam**: a lista das colunas que vazam o futuro
- **auc_honesto**: o AUC sem essas colunas (Parte B do notebook)
- **explicacao**: por que o AUC era alto demais (uma frase sua)

Salve o arquivo (`Ctrl + S`).

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Quais duas colunas carregam informação do futuro, e por quê?
* Para quanto cai o AUC quando você as tira?
* Por que nenhum "modelo melhor" conserta um vazamento?

## ✔️ Confira a etapa 5

```bash
make conferir e=5
```

A conferência lê a sua folha `respostas/etapa5.txt` e diz, campo a campo, o que
já está certo e o que falta. Enquanto houver "Sua vez", ela **reprova**: é assim que
sabemos que a etapa pede uma decisão sua, e não só o ambiente no ar.

> 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `make conferir` diz "ainda não respondido" | Você deixou um "Sua vez" na folha. Abra `respostas/etapa5.txt`, responda e salve |
| A folha não existe | `make refazer e=5` devolve a folha em branco |
| O JupyterLab não abre | `make status`; se precisar, `make subir` |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook `05_o_modelo_bom_demais.ipynb` até o fim
* [ ] Preenchi `respostas/etapa5.txt` (nenhum "Sua vez" sobrou)
* [ ] `make conferir e=5` termina com **✅ Etapa 5 conferida**

---

# ➡️ Continue em [etapa 6 — Limites](../06_limites/README.md)
