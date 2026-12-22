# 2️⃣ Os dados e as variáveis

> ⬅️ [etapa 1](../01_do_pedido_a_pergunta/README.md) · Etapa 2 de 6

| | |
|---|---|
| **Notebook** | `notebooks/02_dados_e_variaveis.ipynb` |
| **A sua resposta** | `respostas/etapa2.txt` |
| **Tempo** | 25 minutos |

## 🎯 Por que esta etapa existe

Para prever se um cliente volta a comprar, você só pode usar o que já se sabe **na hora da compra**. Usar uma coluna que só existe **depois** (a devolução, a avaliação, o próprio alvo) é **vazamento de dados**: o modelo parece ótimo no teste e falha na vida real. Nesta etapa você separa o que é conhecido do que vem do futuro.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Desvendando os Tipos de Dados  Guia Completo para Iniciantes](https://www.youtube.com/shorts/fAVSGd-krfk) — corte rápido
- [Aula 02 - Tipos de Dados](https://www.youtube.com/watch?v=vr0Ku2Bzgqg)
- [Aula 03 - A importância de saber usar os tipos de dados](https://www.youtube.com/watch?v=TOvULYGOGes)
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
**`02_dados_e_variaveis.ipynb`** (pasta `notebooks`). Rode as células em ordem (`Shift + Enter`),
**lendo o texto entre elas** — é ali que está o conteúdo.

### 3. Preencha a sua resposta

Esta etapa é de **leitura e decisão**: você não programa. Abra o arquivo
**`respostas/etapa2.txt`** (na pasta `respostas`) e troque cada "Sua vez" pela
sua resposta:

- **do_futuro**: a lista (separada por vírgula) das colunas que só existem depois da compra
- **alvo**: qual coluna é o alvo, o que a previsão tenta acertar

Salve o arquivo (`Ctrl + S`).

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Quais colunas já se conhecem no momento da compra?
* Por que usar o alvo (ou algo derivado dele) como variável é trapaça?
* O que é vazamento de dados?

## ✔️ Confira a etapa 2

```bash
make conferir e=2
```

A conferência lê a sua folha `respostas/etapa2.txt` e diz, campo a campo, o que
já está certo e o que falta. Enquanto houver "Sua vez", ela **reprova**: é assim que
sabemos que a etapa pede uma decisão sua, e não só o ambiente no ar.

> 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `make conferir` diz "ainda não respondido" | Você deixou um "Sua vez" na folha. Abra `respostas/etapa2.txt`, responda e salve |
| A folha não existe | `make refazer e=2` devolve a folha em branco |
| O JupyterLab não abre | `make status`; se precisar, `make subir` |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook `02_dados_e_variaveis.ipynb` até o fim
* [ ] Preenchi `respostas/etapa2.txt` (nenhum "Sua vez" sobrou)
* [ ] `make conferir e=2` termina com **✅ Etapa 2 conferida**

---

# ➡️ Continue em [etapa 3 — A régua: baseline e critério](../03_a_regua/README.md)
