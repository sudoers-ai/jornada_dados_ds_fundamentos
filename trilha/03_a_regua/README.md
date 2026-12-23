# 3️⃣ A régua: baseline e critério

> ⬅️ [etapa 2](../02_dados_e_variaveis/README.md) · Etapa 3 de 6

| | |
|---|---|
| **Notebook** | `notebooks/03_a_regua.ipynb` |
| **A sua resposta** | `respostas/etapa3.txt` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Antes de treinar qualquer modelo, meça a **régua**: quanto acerta quem não usa modelo nenhum e sempre chuta a classe mais comum? É o **baseline**. E meça-o **no período certo**: os pedidos dos últimos 30 dias ainda não têm como saber se houve recompra, e contá-los como "não" entorta a régua. O **critério de sucesso** se define **antes** da modelagem, e tem que ser maior que o baseline.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Matriz de Confusão: o que a Precisão e o Recall NÃO te contam](https://www.youtube.com/shorts/BJUpDDMw948) — corte rápido
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw)
- [Aula 03 - Matrix de Confusão para Classificaçãoconfusao](https://www.youtube.com/watch?v=3Ssae0I67YA)
- [Aula 05 - Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88)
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
**`03_a_regua.ipynb`** (pasta `notebooks`). Rode as células em ordem (`Shift + Enter`),
**lendo o texto entre elas** — é ali que está o conteúdo.

### 3. Preencha a sua resposta

Esta etapa é de **leitura e decisão**: você não programa. Abra o arquivo
**`respostas/etapa3.txt`** (na pasta `respostas`) e troque cada "Sua vez" pela
sua resposta:

- **periodo_baseline**: em que período medir o baseline (todos os pedidos ou só os maduros)
- **baseline_pct**: a acurácia do baseline, no período certo (o número do notebook)
- **criterio_sucesso_pct**: o critério de sucesso — um número **maior** que o baseline

Salve o arquivo (`Ctrl + S`).

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* O que faz um baseline "sempre a classe mais comum"?
* Por que medir no período errado infla a régua?
* Por que o critério de sucesso tem que ser maior que o baseline?

## ✔️ Confira a etapa 3

```bash
make conferir e=3
```

A conferência lê a sua folha `respostas/etapa3.txt` e diz, campo a campo, o que
já está certo e o que falta. Enquanto houver "Sua vez", ela **reprova**: é assim que
sabemos que a etapa pede uma decisão sua, e não só o ambiente no ar.

> 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `make conferir` diz "ainda não respondido" | Você deixou um "Sua vez" na folha. Abra `respostas/etapa3.txt`, responda e salve |
| A folha não existe | `make refazer e=3` devolve a folha em branco |
| O JupyterLab não abre | `make status`; se precisar, `make subir` |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook `03_a_regua.ipynb` até o fim
* [ ] Preenchi `respostas/etapa3.txt` (nenhum "Sua vez" sobrou)
* [ ] `make conferir e=3` termina com **✅ Etapa 3 conferida**

---

# ➡️ Continue em [etapa 4 — Treino, validação e teste](../04_treino_validacao_teste/README.md)
