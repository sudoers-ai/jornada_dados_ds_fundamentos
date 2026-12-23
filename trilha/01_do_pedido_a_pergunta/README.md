# 1️⃣ Do pedido à pergunta

> ⬅️ [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Notebook** | `notebooks/01_do_pedido_a_pergunta.ipynb` |
| **A sua resposta** | `respostas/etapa1.txt` |
| **Tempo** | 25 minutos |

## 🎯 Por que esta etapa existe

A diretoria pede "uma IA para vender mais". Isso é um desejo, não uma pergunta. O trabalho do cientista de dados começa aqui: transformar o desejo numa **pergunta respondível**, com uma **decisão**, um **indicador mensurável** e um **prazo**. Sem isso, não há como saber se o projeto deu certo.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [O que é Data Science, afinal?](https://www.youtube.com/shorts/bCnhEoy9ZgM) — corte rápido
- [Aula 01 - O que é Data Science](https://www.youtube.com/watch?v=OXYIyYiO1Dw)
- [Aula 03 - Diferenças entre BI e Data Science](https://www.youtube.com/watch?v=hjhMhx9cqEM)
- [Aula 07 - Metodologia CRISP-DM](https://www.youtube.com/watch?v=lYmb30gK3DU)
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
**`01_do_pedido_a_pergunta.ipynb`** (pasta `notebooks`). Rode as células em ordem (`Shift + Enter`),
**lendo o texto entre elas** — é ali que está o conteúdo.

### 3. Preencha a sua resposta

Esta etapa é de **leitura e decisão**: você não programa. Abra o arquivo
**`respostas/etapa1.txt`** (na pasta `respostas`) e troque cada "Sua vez" pela
sua resposta:

- `pergunta`: das três opções, qual os dados conseguem responder?
- `indicador`: o número que mede o sucesso (mensurável)
- `prazo_dias`: a janela da previsão, em dias
- `decisao` e `publico`: escreva, em uma linha cada, a decisão que a previsão apoia e quem a usa

Salve o arquivo (`Ctrl + S`).

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Qual a diferença entre um desejo ("vender mais") e uma pergunta respondível?
* Por que um indicador precisa ser mensurável?
* Que decisão a sua previsão vai apoiar?

## ✔️ Confira a etapa 1

```bash
make conferir e=1
```

A conferência lê a sua folha `respostas/etapa1.txt` e diz, campo a campo, o que
já está certo e o que falta. Enquanto houver "Sua vez", ela **reprova**: é assim que
sabemos que a etapa pede uma decisão sua, e não só o ambiente no ar.

> 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `make conferir` diz "ainda não respondido" | Você deixou um "Sua vez" na folha. Abra `respostas/etapa1.txt`, responda e salve |
| A folha não existe | `make refazer e=1` devolve a folha em branco |
| O JupyterLab não abre | `make status`; se precisar, `make subir` |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook `01_do_pedido_a_pergunta.ipynb` até o fim
* [ ] Preenchi `respostas/etapa1.txt` (nenhum "Sua vez" sobrou)
* [ ] `make conferir e=1` termina com **✅ Etapa 1 conferida**

---

# ➡️ Continue em [etapa 2 — Os dados e as variáveis](../02_dados_e_variaveis/README.md)
