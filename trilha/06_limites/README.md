# 6️⃣ Limites

> ⬅️ [etapa 5](../05_o_modelo_bom_demais/README.md) · Etapa 6 de 6

| | |
|---|---|
| **Notebook** | `notebooks/06_limites.ipynb` |
| **A sua resposta** | `respostas/etapa6.txt` |
| **Tempo** | 25 minutos |

## 🎯 Por que esta etapa existe

Todo projeto honesto termina dizendo o que **não** vale. Os dados da Liga só cobrem SP, MG e RJ (**viés de seleção**): conclusões sobre "o Brasil" não se sustentam. E a análise precisa ser **reprodutível**: semente fixa, data de referência fixa, nada de relógio. Por fim, a **IA** ajuda, mas o analista responde pelo resultado. Você monta o documento de limites.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ) — corte rápido
- [Aula 11 - Ética de um Data Science](https://www.youtube.com/watch?v=V9pl4i03O5w)
- [Aula 12 - Viés e Responsabilidade do Data Science](https://www.youtube.com/watch?v=kmfpmDpcOuY)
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
**`06_limites.ipynb`** (pasta `notebooks`). Rode as células em ordem (`Shift + Enter`),
**lendo o texto entre elas** — é ali que está o conteúdo.

### 3. Preencha a sua resposta

Esta etapa é de **leitura e decisão**: você não programa. Abra o arquivo
**`respostas/etapa6.txt`** (na pasta `respostas`) e troque cada "Sua vez" pela
sua resposta:

- **vies_presente**: o viés que estes dados têm
- **semente_fixa** e **reproduz_igual**: sobre a reprodutibilidade dos dados
- **verificar_na_ia**: o que conferir numa análise que a IA gerou (uma frase sua)

Salve o arquivo (`Ctrl + S`).

## ✅ Como saber que deu certo

Você terminou quando consegue responder, sem olhar:

* Por que estes dados sofrem viés de seleção?
* O que torna os dados reprodutíveis em qualquer máquina?
* O que você sempre confere numa análise gerada por IA?

## ✔️ Confira a etapa 6

```bash
make conferir e=6
```

A conferência lê a sua folha `respostas/etapa6.txt` e diz, campo a campo, o que
já está certo e o que falta. Enquanto houver "Sua vez", ela **reprova**: é assim que
sabemos que a etapa pede uma decisão sua, e não só o ambiente no ar.

> 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `make conferir` diz "ainda não respondido" | Você deixou um "Sua vez" na folha. Abra `respostas/etapa6.txt`, responda e salve |
| A folha não existe | `make refazer e=6` devolve a folha em branco |
| O JupyterLab não abre | `make status`; se precisar, `make subir` |

Mais casos no [FAQ](../../docs/faq.md).

## ✅ Antes de seguir

* [ ] Rodei o notebook `06_limites.ipynb` até o fim
* [ ] Preenchi `respostas/etapa6.txt` (nenhum "Sua vez" sobrou)
* [ ] `make conferir e=6` termina com **✅ Etapa 6 conferida**

---

# ➡️ Continue em [os chamados do dia a dia](../../cenarios/README.md)
